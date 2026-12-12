# Replication package

**Paper:** Chekroune, Chen, Kim, Raymundo, and Yoo (2026), "Who Should Get Korea's Guest Workers? Plant Size, Access,
and Output under the Employment Permit System." Final paper for ISA6327 Topics in Macroeconomics, Yonsei University GSIS.

This file explains how to reproduce every number, table, and figure in the paper (`paper/EPS_paper.docx`).

## Data

| Source | Used for | In this repository? |
|---|---|---|
| MDIS business census (전국사업체조사), manufacturing, 2024 | Plant-size targets, the Pareto tail, plant ages | **No.** Licensed microdata. Only the aggregates computed from it are included (`bunching/*.json`, `hopenhayn_project/eps_model/targets_v9.json`). |
| KDI–World Bank EPS employer survey, 2019 (the replication file of Dong, Lee, and Yang 2024) | Cap use, hiring difficulty, the premium slope | **No.** Redistribution is not ours to grant. Only aggregates are included (`bunching/cap_use_hist.json`, `bunching/premium_evidence.json`). |
| Ministry of Employment and Labor, reply to our disclosure request (November 30, 2026) | E-9 workers per workplace, quota and permits, cap schedules, Table 1, Figures 2, 3, and A1 | **Yes**, as data (`data_requests/ministry_response_2026-11-30.json`, `ministry_annex2_regions.json`) and in English translation (`data_requests/ministry_response_2026-11-30_EN.txt`). |
| Statistics Korea, business demography; Lee, Peri, and Yang (2026) | Exit rate and survival of new manufacturing firms; E-9 share and size of EPS firms | Entered by hand in `targets_v9.json` and `bunching/survival_kostat.json`, with sources noted there. |

Because the aggregates are included, **every step after the data step runs without the microdata.**

## Software

Python 3.13 with NumPy 2.3, SciPy 1.16, pandas 2.3, and Matplotlib 3.10. The paper is built with pandoc 3.8.
Runtimes below are for an Apple M2 with 8 cores; the calibration and the robustness checks use all 8.

## Steps

All model commands run from `hopenhayn_project/eps_model/`. `run_v11.sh` runs steps 3–7b in order for the baseline.

**Baseline (v11, December 9, 2026).** Ten free parameters, including the entrants' productivity shift $z_0$, and twelve targets, including the
census share and relative size of plants aged 0–4. `v9_best.json` holds it; it is the settled `Y_z0_age` solution of `young_v11.py`, which
refits from the calibration without the age targets (`v9_best_noage.json`, made by step 2 with $z_0 = 0$). Every output of that earlier
calibration is kept as `*_noage.json` and is used in Section 7.1 and Table 8.

| Step | Command | Output | Time |
|---|---|---|---|
| 1. Data aggregates (needs the microdata) | `bunching/census_targets.py 2024`, `bunching/eps_survey.py`, `bunching/premium_evidence.py`, `bunching/census_hist.py` | `bunching/*.json`, the values in `targets_v9.json` | minutes |
| 2. Calibration | `python3 calibrate_v9.py calib 40 120` (without the age targets), then `python3 young_v11.py Y_z0_age` | `v9_best_noage.json`, then `v9_best.json` (Table 4) | about 3 hours, then about 5 hours |
| 3. Fit check | `python3 calibrate_v9.py check` | Table 5 | 1 minute |
| 4. Experiments | `python3 results_v9.py` | `results_v9.json` (Section 6, Table 6) | 6 minutes |
| 5. Identification and grid check | `python3 ident_v10.py jacobian`, `python3 ident_v10.py grid`, `python3 ident_steps.py` | `ident_v10.json`, `ident_steps.json` (Section 7.3) | 50 minutes |
| 6. Robustness with refitting | `python3 recal_v10.py`, then `RESUME=1 python3 recal_v10.py` to continue each check until it settles | `recal_v10.json` (Table 8) | 6 hours for 30 rounds each; longer to settle |
| 7. Alternative model assumptions | `python3 tests_v9.py`, then `python3 tests_report.py` | `tests_v9.json`, `TESTS.md` (Table 9) | 8 minutes |
| 7b. After the Dec 8 talk | `python3 access_price.py 0.0802 0.1 0.15 0.1612` (permit price with restricted access), `python3 welfare_decomp.py` (where the consumption gain comes from), `python3 young_scan.py` (entrants' productivity shift at the earlier parameters), `python3 baseline_settle.py` (the search continued until it settles), `python3 fit_trial.py 4 share_age_0_4,users_size` (refit with the two largest gaps weighted 4×), `python3 survival_v11.py` (survival of new plants against Statistics Korea, from `bunching/survival_kostat.json`) | `access_price.json` (Table 7), `welfare_decomp.json` (Section 6.2), `young_scan.json` (Section 7.1), `baseline_settle.json`, `fit_trial.json`, `survival_v11.json` (Section 5, Table 5) | 2 minutes; 5 minutes; 2 minutes; about 30 minutes; about 1 hour; 1 minute |
| 8. Figures | from `presentations/dec8/`: `figs_v9.py`, `figs_data.py`, `figs_checks.py` | Figures 1–6 and A1, the fit and robustness charts | 1 minute |
| 9. Paper | `python3 paper/build_paper.py` | `paper/EPS_paper.md`, `paper/EPS_paper.docx` | 10 seconds |
| 10. Slides | from `presentations/dec8/`: `python3 build.py <deck folder> 76` (the Dec 8 talk in the semester deck); `FINAL=1 python3 build.py <deck folder> 1` (the final presentation: the talk plus the changes after it); `FINAL=1 python3 fit_fonts.py <scratch folder>` sizes the final deck's text | slide files under `<deck folder>/project/slides/` | 10 seconds; 3 minutes to size |

`paper/build_paper.py` reads every number in the text and tables from the files above; no number is typed by hand.
`paper/docx_post.py` (called by it) adds the page numbers, watermark, table borders, and cross-reference links.

## Where each result comes from

| In the paper | File |
|---|---|
| Table 1, Figures 2, 3, A1 | `data_requests/ministry_response_2026-11-30.json`, `ministry_annex2_regions.json` |
| Table 3 (external parameters) | `hopenhayn_project/eps_model/targets_v9.json` |
| Tables 4 and 5 (calibration and fit) | `v9_best.json`, `results_v9.json` |
| Section 6, Table 6, Figures 1, 4, 5, 6 | `results_v9.json` |
| Table 7 (restricted access), Section 6.2 decomposition | `access_price.json`, `welfare_decomp.json`, `bunching/manufacturing_share_2024.json` |
| Table 8 (refitted robustness), young plants in Section 7.1 | `recal_v10.json`, `results_v9_noage.json`, `young_scan.json`, `young_v11.json` |
| Table 9 (model assumptions) | `tests_v9.json` |
| Section 2 (eligibility rules) | `data_requests/eps_rules_sources.md` |
| Section 7.3 (identification, step sizes, finer grid) | `ident_v10.json`, `ident_steps.json` |

Model documentation: `hopenhayn_project/eps_model/NOTES.md` (equations and code), `TARGETS.md` (each target and its
source), `TESTS.md` (every check and its verdict). `PROJECT_LOG.md` records each decision and when it was made.
