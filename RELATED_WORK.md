# Related work: a meta-analysis

Surveyed 2026-10-23, 2026-11-13, 2026-12-16, 2026-12-18 and 2026-12-28. The question: does an open, contributable dataset that joins
**training compute**, **release date**, and **capability** already exist? Each source below is scored
on the same dimensions, so the gaps are comparable.

## Sources

| Source | Unit | Compute? | Capability? | Contribution model | Access / license | Status |
|---|---|---|---|---|---|---|
| [Epoch AI, AI Models](https://epoch.ai/data/epochdb/documentation) | model (3,600+) | yes, with method + confidence + bounds | no (separate hub) | email data@epoch.ai | CSV, CC-BY | active, updated daily |
| [Epoch AI, Benchmarking Hub](https://epoch.ai/benchmarks/about) | model × benchmark (~45 benchmarks) + ECI | partial (copied per row) | yes, incl. ECI | none public | zip, CC-BY (external results keep their own license) | active |
| [Papers with Code](https://www.codesota.com/papers-with-code/shutdown) | paper × task × dataset × metric (SOTA tables) | no | yes, very broad (all of ML) | was open editing | — | **shut down by Meta, July 2025** |
| [PwC archive on Hugging Face](https://huggingface.co/pwc-archive) (`evaluation-tables`) | task → dataset → SOTA rows with metrics and code links | no | yes, frozen at 2025 | none (archive) | parquet, CC-BY-SA 4.0 | frozen |
| PwC revival (Niels Rogge, [AI Weekly](https://aiweekly.co/alerts/hugging-face-revives-paperswithcode-benchmark-tracker)) | SOTA tracking + paper-to-code | unknown | yes | unknown | unknown | announced, no release date; personal project |
| Open LLM Leaderboard (Hugging Face) | model × eval run | no | yes, LMs only | submit a model to be evaluated | HF datasets (`open-llm-leaderboard-old/*`) | retired |
| [Arena leaderboard dataset](https://arena.ai/blog/arena-leaderboard-dataset/) ([HF](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset)) | model × arena × publish date; 14 subsets over 10 arenas, "latest" and "full" history splits | no | yes, human-preference ratings from May 2023 | none (votes only) | HF dataset; license not stated in the release post | active, released 2026-04-02 |
| [Artificial Analysis data API](https://artificialanalysis.ai/data-api) | model (+ provider for price and speed) | no | yes: Intelligence, Openness and Multilingual indexes plus ~11 benchmarks; release dates and parameter counts | none | free tier of 100 requests/day, "internal use only with attribution", **no redistribution** | active |
| [METR time horizons](https://metr.org/time-horizons/) ([runs on GitHub](https://github.com/METR/eval-analysis-public)) | model × task run (`runs.jsonl`); fitted p50/p80 horizons | no | yes, non-saturating by design (task length in human minutes) | PRs possible, no contribution guide | GitHub, license not named on the repo page; chart data downloadable as JSON | active; [2026-11-20 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/): horizons up to 27 h, doubling about every 3.6 months |
| [Stanford HELM raw results](https://crfm-helm.readthedocs.io/en/latest/downloading_raw_results/) | model × scenario run across 13 projects (Capabilities, Lite, Safety, MedHELM, VHELM, …) | no | yes, broad | open framework; models submitted for evaluation | public GCS bucket `crfm-helm-public`, no login; license not stated | active |
| [LifeArchitect Models Table](https://lifearchitect.ai/models-table-methodology/) | model (800 to 1,000+; the page gives both) | partly: parameters and tokens; "full compute" only in the paid Pro tier | partly: GPQA and HLE columns | none; one maintainer, entered by hand | public table plus paid institutional tier; license not stated | active, methodology updated 2026-06-18 |
| [OpenCompass / CompassRank](https://github.com/open-compass/opencompass) | model × 100+ datasets | no | yes | email a model to be evaluated | open-source framework; downloadable leaderboard results not stated | active |
| [Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report) | report figures (countries, compute infrastructure, Arena scores) | not per model on the report page | yes, aggregated | none | public Google Drive folder linked from the report page; format and license not stated | annual |
| [The Durability Curve](https://durabilitycurve.com/chart) | flagship model (main models from ten labs), with what changed and API prices | no | no | none | says CSV and JSON, no download links found; **no license stated**, so link only, don't import | active, data through 2026-12-15 |
| [PromptZone AI model releases](https://promptzone.com/ai-model-releases) | model release (dates are first public API availability, mostly via OpenRouter) | no | no | none | web page; license not checked | active |
| [Distributed Training Tracker](https://distributed-training.accelerate-europe.org) (Accelerate Europe, [launch post](https://acceurope.substack.com/p/introducing-the-distributed-training)) | training run spread across sites (87 runs as of 2026-12-01): who, where, GPU count, interconnect speed, model size | partly: GPU counts, no FLOP total mentioned | not mentioned | none stated | website; CC BY 4.0, quoted source text stays with its rights holders; no download found | active, launched 2026-12-02, weekly updates planned |

## What the comparison shows

1. **Compute and capability live in different places.** Epoch has the best compute data, but its
   capability data is a separate download with no shared model key. That's why 737 benchmark rows
   didn't match a model in our import.
2. **Nothing compute-aware is open to contributions.** Every source with compute data is
   curated by one team. Papers with Code was the one big open-contribution leaderboard, and it had no compute.
3. **Open-contribution leaderboards die when one sponsor leaves.** PwC depended on Meta. This is an argument for
   keeping the source of truth in plain CSVs on GitHub, mirrored to HF, rather than in a hosted app.
4. **Compute uncertainty is underreported.** ~60% of Epoch's models have no estimation method recorded
   (from our import). Only Epoch records bounds at all.
5. **Benchmark saturation is handled by one composite.** ECI is the only non-saturating capability measure
   found, and it's language-only and Epoch-specific.
6. **The 2026-12-16 check didn't change finding 2.** Of the seven trackers added that day, none records training
   compute next to capability. METR time horizons are a second non-saturating measure besides ECI, and the only one
   with raw runs on GitHub.
7. **Not every open-looking source can be imported.** Artificial Analysis forbids redistribution on its free tier,
   so it is linked, not imported. Arena, HELM and METR don't state a license on the pages checked.

## Implications for this repo

- [ ] Import PwC `evaluation-tables` (CC-BY-SA) for pre-2025 benchmark history. Note: CC-BY-SA is share-alike, so
      either keep those rows in a separate file with their own license, or relicense evals as CC-BY-SA.
- [ ] Add a `model_aliases` table (alias → model_id) so Epoch hub names, PwC names, and HF ids all join.
      This targets the 737 unmatched rows.
- [ ] Keep the GitHub-CSV-first design (finding 3).
- [ ] Make "fill in a compute estimation method" a first contribution task (finding 4).
- [ ] Check the METR repo's LICENSE, then import p50 time horizons into `evals.csv` (finding 6).
- [ ] Check the Arena dataset card's license before importing any ratings (finding 7).
- [ ] Re-run the Epoch import: `models.csv` ends at 2026-10-17, and METR's 2026-11-20 update already measures GPT-6 Astra.

## Does anyone track whether a model is used? (surveyed 2026-11-16)

A second question, from a paper on a classifier that was published but never released: how much open AI goes
unused, and does any tracker record it? Full report and per-tool rows live in the companion repo:
[UNUSED_TOOLS_REPORT.md](https://github.com/rheasrepos/ai-fixable-problems-db/blob/main/UNUSED_TOOLS_REPORT.md)
and `data/tools.csv`.

| Tracker | Records | Deployment recorded? | License |
|---|---|---|---|
| [Epoch AI, AI Models](https://epoch.ai/data/ai-models-documentation/records) | 33 fields: bibliographic, compute, hardware, accessibility | no ("significant use" is only an inclusion criterion) | CC-BY |
| Hugging Face Hub API | downloads, likes, dates, tags, license (field list not verified) | no, downloads only | platform terms (not verified) |
| [PeaTMOSS](https://arxiv.org/pdf/2310.03620) | 281,638 model packages; 44,337 links to GitHub repos that use them | partly: public code reuse only | not stated |
| [OpenSSF Criticality Score](https://github.com/ossf/criticality_score) | 10 activity and dependency signals | no | Apache-2.0 |
| [OECD.AI catalogue of tools and metrics](https://oecd.ai/en/tools-faq) | tools by principle and purpose; drops tools stale for 2 years | partly: optional self-reported use cases | not stated |
| [SciCat](https://arxiv.org/pdf/2504.18971) | 18,247 scientific repos labelled active or inactive | no | not checked |

Measured base rates (all Hub repositories, mostly personal fine-tunes, so not a rate for public-interest tools):

- 71% of Hugging Face models and 70% of datasets had zero downloads; under 1% of models took 80% of
  downloads; 65% of models had no license (348,181 models, Oct 2023, [Osborne et al.](https://arxiv.org/html/2405.13058v1)).
- Roughly half of 2M+ models have under 200 lifetime downloads (Mar 2026,
  [Hugging Face](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026)). A different metric from
  the 2023 one, so the two don't form a trend.
- Hub download counts include every GET and HEAD request, with no documented bot filtering
  ([HF docs](https://huggingface.co/docs/hub/models-download-stats)).
- About 64% of scientific repositories had no commit in 6 months by 2023 (derived from counts in
  [SciCat](https://arxiv.org/pdf/2504.18971)).

What it shows: **no tracker checked records deployment as a measured field.** Epoch's 33 fields have none.

- [ ] Decide whether `models.csv` gets openness, lineage (`base_model` exists), maintenance and use-status
      columns. Proposed values are in the companion repo's `SCHEMA.md` (tools table). They are a proposal:
      no source validates downloads or dependents against real deployment.
- [ ] Recompute the zero-download share from a current Hub snapshot (last measured Oct 2023).
- Do not use "87% of ML projects never reach production": no primary source was found.

## Not yet checked

All six earlier items were checked on 2026-12-16 (see the Sources table).
