"""Validate data/models.csv, data/evals.csv and data/milestones.csv. Stdlib only, so CI needs no installs.
Usage: python scripts/validate.py [data_dir]   (exit code 1 on any error)"""
import csv, re, sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from schema import MODELS, EVALS, MILESTONES, LIST_SEP, header

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def check_cell(kind, allowed, v):
    if kind == "slug":  return bool(SLUG.match(v)) or "must be lowercase-with-hyphens"
    if kind == "date":
        try: datetime.date.fromisoformat(v); return True
        except ValueError: return "must be YYYY-MM-DD"
    if kind in ("float", "int"):
        try: x = float(v)
        except ValueError: return "must be a number (scientific notation ok, e.g. 3.1e23)"
        return x >= 0 or "must be non-negative"
    if kind == "partialdate":
        try: datetime.date.fromisoformat(v + "-01-01"[len(v) - 4:] if len(v) in (4, 7) else v); return True
        except ValueError: return "must be YYYY, YYYY-MM or YYYY-MM-DD"
    if kind == "signed":
        try: float(v); return True
        except ValueError: return "must be a number"
    if kind == "enum":  return v in allowed or f"must be one of {sorted(allowed)}"
    if kind == "bool":  return v in ("true", "false") or "must be true or false"
    if kind == "url":   return v.startswith(("http://", "https://")) or "must start with http(s)://"
    if kind == "list":  return all(p.strip() for p in v.split(LIST_SEP)) or f"empty item in '{LIST_SEP}'-separated list"
    return True

def load(path, cols, errors):
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        if r.fieldnames != header(cols):
            errors.append(f"{path.name}: header must be exactly {header(cols)}")
            return []
        rows = list(r)
    for i, row in enumerate(rows, start=2):  # line 1 is the header
        for name, kind, required, allowed in cols:
            v = (row.get(name) or "").strip()
            if not v:
                if required: errors.append(f"{path.name}:{i} {name} is required")
                continue
            ok = check_cell(kind, allowed, v)
            if ok is not True: errors.append(f"{path.name}:{i} {name}={v!r} {ok}")
    return rows

def main(data_dir="data"):
    d, errors = Path(data_dir), []
    models = load(d / "models.csv", MODELS, errors)
    evals = load(d / "evals.csv", EVALS, errors)

    ids = {}
    for i, m in enumerate(models, start=2):
        if m["model_id"] in ids: errors.append(f"models.csv:{i} duplicate model_id {m['model_id']} (first on line {ids[m['model_id']]})")
        ids.setdefault(m["model_id"], i)
        try:
            lo, mid, hi = (float(m[k]) if m[k] else None for k in ("compute_lower_flop", "training_compute_flop", "compute_upper_flop"))
            tol = 1.01  # allow 1% for rounding in source data
            if lo is not None and hi is not None and lo > hi * tol: errors.append(f"models.csv:{i} compute_lower_flop > compute_upper_flop")
            if mid is not None and ((lo is not None and mid * tol < lo) or (hi is not None and mid > hi * tol)):
                errors.append(f"models.csv:{i} training_compute_flop outside [lower, upper]")
        except ValueError: pass  # already reported above
        if m["eci"] and "Language" not in m["domain"].split(LIST_SEP):
            errors.append(f"models.csv:{i} eci is only defined for Language models")

    seen = set()
    for i, e in enumerate(evals, start=2):
        if e["model_id"] and e["model_id"] not in ids: errors.append(f"evals.csv:{i} model_id {e['model_id']} not in models.csv")
        key = (e["model_id"], e["benchmark"], e["eval_setting"])
        if key in seen: errors.append(f"evals.csv:{i} duplicate (model_id, benchmark, eval_setting)")
        seen.add(key)
        if e["score_unit"] == "fraction" and e["score"]:
            try:
                if float(e["score"]) > 1: errors.append(f"evals.csv:{i} fraction score > 1 (use percent?)")
            except ValueError: pass

    # lookup tables: merged duplicates must be gone and point at a real row; parents name real organizations
    mp = d / "model_merges.csv"
    if mp.exists():
        for i, r in enumerate(csv.DictReader(open(mp, encoding="utf-8")), start=2):
            if r["duplicate_id"] in ids: errors.append(f"model_merges.csv:{i} {r['duplicate_id']} is still in models.csv")
            if r["keep_id"] not in ids: errors.append(f"model_merges.csv:{i} keep_id {r['keep_id']} not in models.csv")
    op = d / "org_parents.csv"
    if op.exists():
        orgs = {o for m in models for o in m["organization"].split(LIST_SEP)} if 'LIST_SEP' in globals() else {m["organization"] for m in models}
        for i, r in enumerate(csv.DictReader(open(op, encoding="utf-8")), start=2):
            if r["organization"] not in orgs: errors.append(f"org_parents.csv:{i} organization {r['organization']!r} not in models.csv")

    # milestones: what each advance improved on, by branch of AI
    milestones = []
    if (d / "milestones.csv").exists():
        milestones = load(d / "milestones.csv", MILESTONES, errors)
        branches = {r["branch"] for r in csv.DictReader(open(d / "branches.csv", encoding="utf-8"))}
        mseen = set()
        for i, m in enumerate(milestones, start=2):
            where = f"milestones.csv:{i}"
            if m["milestone_id"] in mseen: errors.append(f"{where} duplicate milestone_id {m['milestone_id']}")
            mseen.add(m["milestone_id"])
            if m["branch"] not in branches: errors.append(f"{where} branch {m['branch']!r} not in branches.csv")
            for x in filter(None, m["model_ids"].split(LIST_SEP)):
                if x not in ids: errors.append(f"{where} model_id {x} not in models.csv")
            if (m["before"] or m["after"]) and not (m["metric"] and m["better"]): errors.append(f"{where} before/after needs metric and better")
            try:
                if m["before"] and m["after"] and (float(m["after"]) > float(m["before"])) != (m["better"] == "higher"):
                    errors.append(f"{where} after is not better than before")
            except ValueError: pass  # already reported above
        for b in branches - {m["branch"] for m in milestones}: errors.append(f"branches.csv: {b!r} has no milestone")

    for msg in errors[:200]: print("ERROR", msg)
    if len(errors) > 200: print(f"... and {len(errors) - 200} more")
    print(f"{len(models)} models, {len(evals)} evals, {len(milestones)} milestones, {len(errors)} errors")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
