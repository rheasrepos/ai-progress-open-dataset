# AI Progress Open Dataset

An open, community-contributed dataset of AI models for estimating software ("algorithmic") progress. The data lives here on GitHub under CC BY 4.0; a [Hugging Face copy](https://huggingface.co/datasets/rheasrepos/ai-progress-open-dataset) is updated on every merge to `main` (see "Publishing" below).

## Related

Part of [Open data for the world's biggest problems](https://rheamad.vercel.app/ai-problems), listed under "AI infrastructure." Companion repo: [ai-fixable-problems-db](https://github.com/rheasrepos/ai-fixable-problems-db).

## Status

v0 (2026-10-23): seeded from Epoch AI and validating cleanly.

- `models.csv`: 3,616 models across domains. 1,410 have a training compute estimate; 213 language models have an ECI score.
- `evals.csv`: 4,203 benchmark scores over ~45 benchmarks, all normalized to fractions (0 to 1).
- Not imported: 737 benchmark rows whose model isn't in Epoch's AI Models database, 500 duplicate runs (the first one is kept), and 57 ECI scores with no matching model.
- 2026-12-18: 18 community rows added by hand for flagship releases from 2026-10-24 to 2026-12-14, each sourced to the lab's own page. No compute yet.
- 2026-12-28: 11 more community rows for releases from 2026-12-01 to 2026-12-26, and the GLM-5.4 row corrected (date, weights, size, architecture). No compute totals disclosed.
- 2026-12-29: merged a duplicate Epoch row (Qwen3.6-27B appeared twice; listed in `data/model_merges.csv`), leaving 3,644 models. Added `data/org_parents.csv`, which maps lab names to a parent company (e.g. Google Brain and DeepMind to Google) without rewriting the names Epoch recorded. Community rows mark facts a developer doesn't publish as `undisclosed` and facts nobody has checked yet as `unchecked`.
- 2026-12-30: added `data/milestones.csv`, 111 advances across 27 branches of AI, each with what it improved on and a source, and 32 model rows for landmark models that were missing. Not every new release belongs there: see the rule in SCHEMA.md. `models.csv` now has 3676 models.
- To refresh: double-click `fetch-epoch-data.command`, then run `python3 scripts/import_epoch_models.py raw/all_ai_models.csv` and `python3 scripts/import_epoch_benchmarks.py raw/benchmark_data.zip`.

```
data/models.csv, data/evals.csv   the dataset (see SCHEMA.md)
data/milestones.csv               what each big advance improved on, by branch of AI
data/branches.csv                 the branches of AI, matched to Epoch's domains
scripts/schema.py                 column definitions (source of truth)
scripts/validate.py               checks every PR (stdlib only)
scripts/import_epoch_models.py    seeds models.csv from Epoch AI
scripts/import_epoch_benchmarks.py  seeds evals.csv + eci from Epoch's benchmark zip
scripts/push_to_hf.py             publishes to Hugging Face (CI, on merge, once set up)
data/model_merges.csv             duplicate Epoch rows that are dropped on import
data/org_parents.csv              lab name -> parent company
hf/README.md                      Hugging Face dataset card
```

Design: language and all other domains; two linked tables; ECI as the LM capability headline, plus raw benchmarks; GitHub PRs → CI validation → Hugging Face.

## Origin

Started from a margin note during the NYU AI Safety Association reading, week of Oct 2026: could this data be an open, community-contributed dataset?

## Publishing

`.github/workflows/publish.yml` uploads `data/` and the dataset card (`hf/README.md`) to Hugging Face when a merge to `main` changes either of them. First published 2026-12-30. It needs two repo settings and skips without them: a secret `HF_TOKEN` (a Hugging Face write token) and a variable `HF_DATASET_REPO` (e.g. `rheasrepos/ai-progress-open-dataset`).

## Passage it responds to

Ho says software-progress estimates are uncertain mainly because there isn't enough high-quality data. Each model in the dataset needs three things (p. 9, highlighted):

1. A training compute estimate.
2. A measure of its "capabilities".
3. A description of when it was released.

He notes that training compute is often unknown and that long-running capability metrics are hard to find, because benchmarks saturate quickly.

`milestones.csv` adds a fourth: what each advance improved on. Its `efficiency` rows (the same result for less compute, data or steps) are direct evidence of algorithmic progress, in every branch and not only language. Where both linked models have a compute estimate, the two tables give the compute ratio.

## Open questions

- [x] Does this already exist (on Hugging Face or elsewhere)? Partly. See "Existing data" below (checked 2026-10-23).
- [ ] Email data@epoch.ai to ask whether an HF mirror or join is welcome, and to report the Qwen3.6-27B duplicate.
- [ ] Decide on a capability measure that doesn't saturate (ECI? a long-running benchmark?).
- [ ] Should the dataset also say whether each model is open and whether anyone uses it? No tracker checked records that. See "Does anyone track whether a model is used?" in RELATED_WORK.md (2026-11-16).

## Existing data (research, 2026-10-23)

- **Epoch AI "AI Models" database.** More than 2,000 models with training compute, as a daily-updated CSV (`epoch.ai/data/all_ai_models.csv`) under CC-BY. You can suggest additions by emailing data@epoch.ai, but there is no open contribution pipeline. https://epoch.ai/data/epochdb/documentation
- **Epoch Benchmarking Hub.** Benchmark results from Epoch and external sources, plus the Epoch Capabilities Index (ECI). Also CC-BY, but external results keep their original licenses. https://epoch.ai/benchmarks/about
- **Hugging Face.** A search of HF datasets for "epoch" and "training-compute" found no mirror of Epoch's model/compute data. The nearest thing is the retired Open LLM Leaderboard's per-model eval dumps (`open-llm-leaderboard-old/*`), which have scores but no compute.

**Gap this project could fill:** an HF dataset joining compute + release date (Epoch AI Models) with a non-saturating capability measure (Benchmarking Hub / ECI), open to community PRs.

## Citation

Ho, Anson. "The Least Understood Driver of AI Progress: An Opinionated Guide to 'Algorithmic Progress' and Why It Matters." *Gradient Updates*, Epoch AI. https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress
