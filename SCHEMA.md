# Schema

Three linked tables. `scripts/schema.py` is the source of truth; `scripts/validate.py` enforces it.
Multi-valued cells use `;` (e.g. `Language;Vision`). Numbers may use scientific notation (`3.1e23`).

## data/models.csv (one row per model)

| Column | Required | Values | Notes |
|---|---|---|---|
| model_id | yes | lowercase-with-hyphens, unique | Primary key |
| model_name | yes | | |
| organization | | | |
| domain | yes | `;` list | Language, Vision, Games, Biology, … (Epoch's domains) |
| task | | `;` list | |
| release_date | yes | YYYY-MM-DD | Publication or announcement date |
| training_compute_flop | | number | Total training FLOP |
| compute_lower_flop / compute_upper_flop | | number | Uncertainty range; the estimate must sit inside it |
| compute_estimate_method | yes | reported, operation_counting, hardware, benchmark_extrapolation, other, unknown, undisclosed, unchecked | How the FLOP number was estimated |
| compute_confidence | yes | confident, likely, speculative, unknown | Epoch's confidence labels |
| compute_notes | | | Working / reasoning behind the estimate |
| parameters | | number | |
| training_data_size | | number | Tokens for language models; datapoints otherwise (Epoch's convention) |
| architecture | yes | dense, moe, other, unknown, undisclosed, unchecked | Not in Epoch's data, so community-filled |
| weights | yes | open, open_restricted, api, closed, unknown, undisclosed, unchecked | |
| model_stage | yes | base, finetuned, unknown | |
| base_model | | | Set when finetuned |
| frontier | | true, false | Epoch's "frontier model" flag |
| eci | | number | Epoch Capabilities Index. Language models only; other domains use evals.csv |
| source_url | yes | URL | Paper, blog post, or Epoch page |
| notes | | | |
| contributor | yes | | GitHub handle, or `epoch-ai-import` |
| date_added | yes | YYYY-MM-DD | |
| origin | yes | epoch, community | Imported rows are refreshed on re-import; community rows never are |

**undisclosed vs. unchecked (community rows).** Use `undisclosed` when the developer's own pages were checked and they don't publish the fact (for compute: no FLOP figure and no estimate yet). Use `unchecked` when nobody has looked yet. `unknown` is kept for Epoch-imported rows, where it is Epoch's label.

## data/evals.csv (one row per model × benchmark score)

| Column | Required | Values | Notes |
|---|---|---|---|
| model_id | yes | must exist in models.csv | |
| benchmark | yes | | e.g. GPQA Diamond, ImageNet top-1, Atari-57 |
| eval_setting | | | e.g. 5-shot, pass@1. (model_id, benchmark, eval_setting) is unique |
| score | yes | number | |
| score_unit | yes | fraction, percent, elo, other | fraction must be ≤ 1 |
| source_url | yes | URL | |
| notes, contributor, date_added, origin | | | as above (contributor, date_added, origin required) |

## data/milestones.csv (one row per advance: what improved, over what)

`models.csv` lists models. This table says which advances mattered in each branch of AI and what each one improved on.
An advance can be a model, a method or a real-world result, so `model_ids` can be empty or name several models.

| Column | Required | Values | Notes |
|---|---|---|---|
| name | yes | | |
| description | yes | | One plain sentence saying what the thing is, for someone who has never heard of it |
| branch | yes | must exist in branches.csv | |
| date | yes | YYYY, YYYY-MM or YYYY-MM-DD | First public date, as exact as the source gives |
| improvement_type | yes | new_ability, capability, accuracy, efficiency, speed, scale, generality, real_world | `efficiency` rows (same result for less compute, data or steps) are the direct evidence of algorithmic progress |
| what_improved | yes | | One plain sentence |
| compared_with | | | What it beat |
| metric, before, after, better | | number; higher or lower | Leave `before` or `after` empty when the source gives no figure. "(relative)" means only a ratio is known |
| evidence | yes | peer_reviewed, preprint, independent, developer, secondary | Who stands behind the number. `developer` means the maker's own claim |
| source_url | yes | URL | |
| notes | | | |
| milestone_id | yes | lowercase-with-hyphens, unique | Primary key |
| model_ids | | `;` list, must exist in models.csv | The models involved; the later one first |
| contributor, date_added | yes | | |

**What belongs here:** an advance that changed what a branch could do or what it costs. A new release that only moves up a leaderboard stays in `models.csv`.

## Lookup tables

- `data/branches.csv` (`branch, epoch_domain, covers`): the branches of AI used in milestones.csv, with the matching Epoch domain where there is one. Validation checks every branch has at least one milestone.

- `data/model_merges.csv` (`duplicate_id, keep_id, note`): an Epoch row that duplicates another model. The importer drops `duplicate_id` and moves its benchmark scores to `keep_id`. Validation checks the duplicate is gone and the kept row exists.
- `data/org_parents.csv` (`organization, parent`): the parent company for a lab name, so analyses can group Google Brain, DeepMind and Google Research under Google while `organization` keeps the name Epoch recorded. Labs not listed are their own parent. Validation checks every listed name appears in models.csv.

## Why it's shaped this way

- **Two tables:** a new benchmark is new rows, not a new column, so contributions don't change the schema.
- **Compute uncertainty is first-class** (method, confidence, bounds) because Ho names missing and uncertain compute data as the main bottleneck.
- **All domains, with `eci` LM-only:** non-language models get their capability from domain benchmarks in evals.csv.
