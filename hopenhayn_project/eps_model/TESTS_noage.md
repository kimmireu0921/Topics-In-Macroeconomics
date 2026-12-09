# Tests of every assumption (v9)

Every assumption and open question in the project, with the test we ran and what it showed. Model tests change one thing, keep the other calibrated parameters (`v9_best.json`), and re-solve the economy; the eligible share, the permit price and the equal limit still clear the quota. Built by `tests_v9.py` (model) and `tests_data.py` (survey and public data); this file is written by `tests_report.py`.

**Columns.** *Fit loss*: the calibration loss on the 10 targets (baseline below). *Permit price* and *Equal limit*: change in net output against today under the 2024 caps. *Users at 2024 cap*: share of EPS users at or above their cap. *Closure slope*: Lee–Peri–Yang design (data 0.152).

## Baseline

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| v9 as calibrated | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |

| Target | Data | Model |
|---|---|---|
| Average plant size | 8.14 | 8.40 |
| Plants with 1-4 workers | 71.3% | 65.8% |
| Plants with 50+ workers | 2.1% | 2.0% |
| Exit rate | 6.6% | 6.7% |
| Plants using EPS | 7.9% | 7.8% |
| EPS share at EPS firms | 36.9% | 32.9% |
| Workers at EPS firms | 20.78 | 17.28 |
| Share of the cap used (2019) | 62.4% | 58.4% |
| E-9 workers per EPS plant (2019) | 4.58 | 4.92 |
| E-9 workers per EPS plant (2024) | 5.39 | 5.66 |

## A1. Eligibility is permanent

Real permits last three years, so access can be lost and regained. We let each plant's eligibility be redrawn every year with probability r (r = 1/3: three-year permits; r = 1: every year).

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| Redrawn, 3-year permits | 0.064 | +0.68% | -0.067% | 1.2% | 0.000 |
| Redrawn every year | 0.064 | +0.68% | -0.067% | 1.2% | 0.000 |

**Verdict.** Holds (v10). Redrawing eligibility raises the permit-price gain slightly, from +0.67% to +0.68%, and moves the equal limit from −0.064% to −0.067%; the fit barely changes (loss 0.060 to 0.064). Three-year and one-year redraws give the same numbers: EPS users rarely exit, so even slow redrawing fully mixes eligibility across plants.

## A2. EPS and Korean workers are equally productive and equally costly

Survey Q14: EPS productivity is 74, 87 and 96 (Korean = 100) under one year, 1–2 and 3–5 years of experience; we use the average 0.856 and the lowest 0.737. Full cost of an EPS worker relative to a Korean worker (survey medians: wage 220 vs 250만원 a month, plus 20만원 dorm and meals) is 0.96. Caps and the quota stay in heads.

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| Productivity 0.856 | 0.094 | +0.38% | -0.019% | 2.0% | -0.000 |
| Productivity 0.737 | 0.182 | +0.09% | +0.000% | 0.0% | 0.000 |

**Verdict.** The size result holds; the size of the price gain does not survive low productivity (v10). With EPS workers 86% as productive and their full cost (0.96 of a Korean wage, so 1.12 per unit of work), the equal limit changes output by −0.02% and the price gain falls to +0.38%. At 74% productivity (1.30 per unit of work) the eligible share has to rise to 46% to employ the E-9 workforce, no plant is at its 2024 cap (13% are at the lower 2019 cap), the equal limit changes nothing, and the price gain is only +0.09%. These rows keep the other parameters at baseline (loss 0.094 and 0.182); refit to the same targets (recal_v10.json, R_productivity_mid and R_productivity_low) the gain is +0.45% and +0.24%. The price result therefore needs EPS workers to be close to Korean workers in output per won; survey Q14 puts them at 87–96% of a Korean worker after the first year.

## A3. Perfect substitutes

Korean and EPS manual workers combine as l = (k^η + m^η)^(1/η). η = 0.95 is a small step away from perfect substitutes.

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| η = 0.95 | 0.061 | +0.68% | -0.033% | 1.7% | 0.000 |

**Verdict.** Holds (v10). With η = 0.95 the fit is almost unchanged (loss 0.061), the equal limit changes output by −0.03% and the price gain is +0.68%.

## A4. Caps rarely bind

Actual caps are about 1.2 times the base schedule once industry and regional uplifts are counted (D8); we rerun the model with them. The main result (the size link does not matter) could also come from caps that are too generous in the model, so we cut every cap by half and to a quarter, which puts many more plants at their cap.

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| Caps × 1.2 (uplifts) | 0.106 | +0.72% | -0.022% | 0.7% | 0.000 |
| Caps × 0.5 | 0.379 | +0.70% | +0.044% | 3.8% | 0.000 |
| Caps × 0.25 | 1.113 | +0.58% | +0.040% | 5.7% | 0.000 |

**Verdict.** Holds (v10). Counting the industry and regional uplifts (caps × 1.2) leaves 0.7% of users at their 2024 cap; the equal limit changes output by −0.02%. Halving every cap puts 3.8% of users at their 2024 cap and the equal limit changes output by +0.04%; caps at a quarter put 5.7% at the 2024 cap and 64% at the 2019 cap, and the equal limit changes output by +0.04%. Caps that tight are ruled out by the data (fit loss 1.11; the survey has 7% of EPS firms exactly at the 2019 cap), and even then the size link does not matter. The price gain stays between +0.58% and +0.72%.

## A5. The size result at a different E-9 workforce

More EPS workers mean caps bind more often.

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| E-9 workforce × 0.5 | 0.322 | +0.29% | -0.011% | 1.0% | 0.000 |
| E-9 workforce × 2 | 0.991 | +0.85% | -0.080% | 1.1% | 0.000 |

**Verdict.** Holds (v10). Halving the E-9 workforce: equal limit −0.01%, price +0.29%. Doubling it: equal limit −0.08% (the largest size effect among these tests), price +0.85%. More EPS workers make caps bind slightly more often but never enough for the size link to matter.

## S. Externally set parameters

One at a time, the alternative value named, others fixed (not recalibrated).

| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |
|---|---|---|---|---|---|
| Baseline | 0.060 | +0.67% | -0.064% | 1.1% | 0.000 |
| ξ = 0.22 (survey, firms weighted equally) | 0.097 | +2.08% | -0.014% | 1.5% | 0.003 |
| σ = 1.4 (ρ = 0.286) | 0.213 | +0.85% | -0.031% | 0.9% | 0.003 |
| σ = 2.0 (ρ = 0.5) | 0.704 | +0.38% | +0.043% | 2.8% | 0.000 |
| δ = 0.3% (2023 exit rate, 50+) | 0.283 | +0.82% | -0.021% | 1.1% | 0.000 |
| γ from the census CCDF slope (ζ = 1.56) | 0.166 | +0.75% | -0.008% | 1.2% | 0.000 |
| ψ × 0.8 (smaller extra cost of Korean manual workers) | 0.109 | +0.49% | -0.059% | 1.3% | -0.000 |
| ψ × 1.2 (larger extra cost) | 0.073 | +0.97% | -0.027% | 1.7% | 0.000 |

**Verdict.** Superseded by the refitted checks (section R): these rows change one parameter without refitting, so several fit badly (σ = 2.0: loss 0.70; δ = 0.3%: 0.28). The size result holds in every row (equal limit within 0.06% of today). The price gain is positive throughout: +0.38% (σ = 2.0) to +2.08% (ξ = 0.22), and +0.49% to +0.97% for ψ ± 20%.

## R. Robustness with refitting

Each row changes one outside parameter, target set or assumption and refits all free parameters to the same targets (`recal_v10.py`), so the result reflects the change rather than a worse fit. These rows supersede section S.

| Check | Fit loss (before refit) | Fit loss | Equal limit | Permit price | Users at 2024 cap |
|---|---|---|---|---|---|
| Baseline | | 0.060 | -0.064% | +0.67% | 1.1% |
| ξ = 0.22 | 0.097 | 0.084 | -0.019% | +2.29% | 1.4% |
| σ = 1.4 | 0.213 | 0.064 | -0.050% | +0.80% | 1.1% |
| σ = 2.0 | 0.704 | 0.066 | -0.013% | +0.52% | 1.4% |
| δ = 0.3% | 0.283 | 0.060 | -0.035% | +0.77% | 1.1% |
| γ from the census CCDF slope | 0.166 | 0.070 | +0.000% | +0.53% | 1.1% |
| E-9 workers 86% as productive, full cost | 0.094 | 0.071 | -0.015% | +0.44% | 2.2% |
| E-9 workers 74% as productive, full cost | 0.182 | 0.144 | +0.000% | +0.24% | 0.0% |
| σ_ε = 0.05 | 0.061 | 0.061 | -0.053% | +0.77% | 1.1% |
| α = 0.62 | 0.396 | 0.075 | +0.000% | +0.57% | 1.3% |
| α = 0.72 | 1.298 | 0.065 | +0.007% | +1.11% | 1.4% |
| Without the two Ministry targets | 0.053 | 0.037 | +0.004% | +0.68% | 1.7% |
| ρ_s = 0.80 | 0.077 | 0.071 | +0.003% | +0.78% | 1.3% |
| ρ_s = 0.95 | 0.210 | 0.066 | +0.002% | +0.86% | 1.4% |
| Age share 0-4 targeted, ρ_s free | 0.298 | 0.298 | -0.017% | +0.66% | 1.7% |

**Verdict.** The size result holds after refitting (v10, each search run until it settles): across 14 alternatives, each refit to the same targets, the equal limit never moves net output by more than 0.053% (0.064% in the baseline). The price gain, with the E-9 market cleared exactly, is positive in every one, from +0.24% (E-9 workers 74% as productive) to +2.29% (ξ = 0.22); returns to scale 0.72 give +1.11%. Without the two Ministry targets the model fits its remaining targets better (loss 0.037) and gives +0.68%, so the Ministry targets do not drive the result. Two alternatives fit clearly worse than the baseline: 74% productivity (0.144) and the age-targeted fit (0.298).

## A6. The fixed cost of using EPS, and why no plant uses under 30% of its cap

Share of EPS users by share of the 2019 cap used (survey: 21% below 30%, 11% above 100%).

| Variant | Fit loss | Below 30% | 100% | Above 100% | Workers at EPS firms |
|---|---|---|---|---|---|
| Baseline c_m | 0.060 | 0.0% | 8.9% | 0.0% | 17.3 |
| c_m × 0.5 | 0.338 | 25.0% | 6.3% | 0.0% | 13.3 |
| c_m × 0.25 | 0.692 | 34.3% | 5.0% | 0.0% | 11.4 |
| c_m = survey money cost only | 2.191 | 52.9% | 3.4% | 0.0% | 9.8 |

**Verdict.** The calibrated fixed cost trades off two targets (v10). Lowering it produces the survey's firms far below their cap (c_m × 0.5: 25% of users below 30% of the cap, survey 21%) but EPS firms become too small (13.3 workers against 20.8 in the data; loss 0.34). The survey's money cost alone, a lower bound on the true cost, gives 53% below 30% and 9.8 workers (loss 2.19). No single fixed cost fits both, so the model keeps the size target and misses the left tail, as stated in the limitations. No variant produces firms above 100% of their base cap because the uplifts are not in the model; D8 shows they explain most of the survey's above-cap firms. These rows report cap use only, not the experiments.

## A7. Bunching at the cap steps

Share of each group in the one-worker bin just at each cap step (the bin a plant would move into to get the higher cap). The census counts total workers; the law counts Korean workers. Census (2015–24, total workers): no excess at any step (`bunching/RESULTS.md`). The model's productivity grid is discrete, so plant sizes take a fixed set of values and the usual ratio to neighboring bins is mostly 0 or undefined; the share at the step is the informative number.

| Count | 5 | 10 | 30 | 50 | 100 | 150 | 200 |
|---|---|---|---|---|---|---|---|
| Korean workers, EPS users | 0.00% | 0.00% | 0.00% | 0.00% | 0.40% | 0.27% | 0.19% |
| Korean workers, all plants | 3.07% | 1.39% | 0.00% | 0.00% | 0.03% | 0.02% | 0.01% |
| Total workers, EPS users | 18.92% | 0.00% | 4.47% | 0.00% | 0.00% | 0.00% | 0.27% |
| Total workers, all plants | 4.54% | 1.39% | 0.35% | 0.00% | 0.00% | 0.00% | 0.02% |

**Verdict.** No bunching at the legal steps in the model, as in the census (v10). Counting Korean workers, the count the law uses, no EPS user sits at the 5, 10, 30 or 50 step, and 0.4% sit at 100. Counting total workers, as the census does, 19% of EPS users are in the 5–6 bin; this is not bunching but the smallest EPS user on the model's discrete productivity grid, whose Korean count is below the step. Across all plants the 5–6 bin holds less mass than its neighbors (ratio 0.70). The absence of bunching follows from caps rarely binding: few plants gain from crossing a step. The census shows no excess at any step either.

## D. Tests against survey and public data

### D1. The extra cost of Korean manual workers is a real cost, not higher pay (survey Q4, Q6, Q13)

If small plants paid Korean workers more, the premium would be a transfer and the permit-price gain would mostly vanish (-0.08% when the premium is treated as pay). The survey shows the opposite pattern: the unfilled share falls steeply with size while the Korean-to-EPS wage ratio is flat. 77% of firms that tried to hire Koreans had difficulty; the main reason was no applicants (49%), not cost (21%).

| Korean workers | 1-5 | 6-10 | 11-30 | 31-50 | 51-plus |
|---|---|---|---|---|---|
| Planned Korean manual hires not filled | 56% | 44% | 39% | 19% | 11% |
| Korean ÷ EPS monthly wage (median) | 1.12 | 1.12 | 1.12 | 1.12 | 1.07 |

**Verdict.** Supported. The difficulty shows up as empty jobs, not wages, so treating the premium as a resource cost is consistent with the data. Its money size (ψ) is not measured directly and stays calibrated.

### D2. How fast the premium falls with size, ξ (survey Q4)

Slope of log unfilled share on log(1 + Korean workers): -0.50 (totals within each band) and -0.22 (each firm counted equally). The Ministry labor force survey (2026 H1, manufacturing, all occupations) gives shortage rates of 4.0%, 3.0% and 2.0% for plants with under 5, 10–29 and 100–299 workers, a flatter slope of about 0.18.

**Verdict.** ξ is now set to 0.50 from the survey totals (v8 had calibrated 0.59). Test S in the model section reruns everything at 0.22.

### D3. Korean and EPS manual workers do the same work (survey Q13-2, Q31–37)

Main job at the same firm: EPS workers mainly in production at 98% of firms, Korean workers at 89%, both in production at 88%. Tasks done regularly are similar; Korean workers do somewhat more reading, arithmetic and problem solving, which fits the model's split between core (h) and manual (k) Korean workers. Dong, Lee and Yang (2024) find that more EPS workers at a firm do not lower its Korean wages and read this as imperfect substitution. In our model Korean wages are set in the market, so a firm's EPS hiring does not move them under perfect substitutes either; their finding does not separate the two.

| Task done regularly | EPS workers | Korean workers |
|---|---|---|
| Reading | 17% | 24% |
| Writing | 9% | 19% |
| Arithmetic | 23% | 33% |
| Heavy physical work | 54% | 52% |
| Problem solving | 15% | 24% |
| Presenting, persuading | 6% | 14% |
| Working with colleagues | 46% | 49% |

**Verdict.** Supported for the job content: same occupation, similar tasks. Productivity differs (D4), which test A2 builds in; test A3 relaxes perfect substitution directly.

### D4. EPS workers' productivity (survey Q14)

Productivity of EPS workers with Korean = 100: 73.7 (under one year), 87.3 (1–2 years), 95.9 (3–5 years); medians 80, 90, 100. The model treats an EPS worker as one Korean worker.

**Verdict.** Not equal in the data. Test A2 puts the productivity gap and the full cost of an EPS worker into the model.

### D5. The fixed cost of using EPS, c_m (survey Q21)

Medians: one-off entry cost 30만원, dorm and meals 20만원 a month, insurance 15만원 a month, culture 10만원 a year. Spread over a 3-year permit, the one-off cost is about 0.3% of a Korean worker's annual wage; the calibrated c_m is far larger. Setting c_m to the money cost alone puts EPS into the smallest plants (test A6).

**Verdict.** Money costs are a lower bound. c_m stays calibrated (matched mainly by the size of EPS firms) and is read as mostly non-money: management time, the dorm obligation and paperwork. Stated as an assumption.

### D6. Parameters now set from outside the model

| Parameter | Value | Source |
|---|---|---|
| ρ (core vs manual) | 0.333 | Elasticity of substitution 1.5 between more and less educated workers, Ciccone and Peri (2005) |
| ξ (premium falls with size) | 0.50 | Survey Q4 slope (D2) |
| δ (exit floor) | 0.6% | Statistics Korea 기업생멸행정통계 (Oct 22, 2026), table 1.3: enterprises with 50+ workers, 210 exits in 2024 out of 35,676 |
| α (returns to scale) | 0.67 | Asturias, Hur, Kehoe and Ruhl (2023), Table 4: one technology for the US, Chile and Korea |
| γ (productivity tail) | 4.22 | Census 2024 size tail of plants with 50+ workers, ζ = 1.39 (censored maximum likelihood); γ = ζ / (1 − α) |
| β (discount factor) | 0.96 | Standard annual value |
| σ_ε (exit taste shock) | 0.1 | Smoothing only; 0.05 as robustness |

**Verdict.** Each has a source except the persistence of the transitory shock, which is held at 0.8975, the value of our first calibration to Korea's size distribution; section R refits the model at 0.80 and 0.95. Nine parameters are calibrated to ten targets. The v8 calibration had chosen γ = 4.56 by itself, close to the census tail.

### D7. Is EPS rationed? (Ministry reply, Nov 30, 2026, items 4 and 5)

The model assumes more plants want EPS workers than get them; the eligible share e clears the E-9 stock. The Ministry data show two regimes. Up to 2019, and again in 2023, manufacturing permits filled the quota (99-113%), and in 2016-2017 only 41-61% of applied-for workers were issued: access was rationed. In 2024 and 2025 the manufacturing quota was not filled (58% and 42%), and about 81% of applications were granted. The applications count only plants that applied; plants deterred by the rules or by the odds are not in them.

| Year | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Manufacturing permits issued ÷ manufacturing quota | 100% | 100% | 102% | 104% | 99% | 61% | 66% | 96% | 113% | 58% | 42% |
| New permits issued ÷ applied (all sectors) | 89% | 61% | 41% | 69% | 86% | 85% | 61% | 62% | 84% | 81% | 81% |

**Verdict.** Supported for 2019, the year of the survey and of the Lee-Peri-Yang shock design. Not supported as quota rationing in 2024-25: the binding limit then is who can and does apply (eligibility rules, the recruitment test, the cost of using EPS), not the quota. In the model, e is therefore read as the share of plants for which EPS is available, and 'more EPS workers' experiments as wider access, not a larger quota.

### D8. Cap uplifts and the survey firms above their cap (Ministry annex 1, survey 2019)

The legal cap is 20% higher in listed industries and root industries, and 20% higher outside Seoul, Incheon and Gyeonggi; the two stack (up to 1.44 times the base cap). Listed industries alone hold 57% of manufacturing E-9 workplaces in 2019 and 65% in 2024 (a lower bound: root-industry plants in other divisions also qualify). In the survey, 43% of EPS firms are outside the capital area. Of the 83 survey firms above 100% of the base cap, 54% are within 1.2 times it and 78% within 1.44 times; their median is 1.20. Above-cap firms are as common inside the capital area (10.7%) as outside it (10.8%), so the industry uplift does most of the work. Average cap use falls from 62.4% to 58.0% when only the regional uplift is applied.

**Verdict.** Most of the survey's "above the cap" tail is legal: firms with uplifted caps. The model's single base schedule understates actual caps by about 20% on average, which makes caps bind even less than the model says. Test A4 reruns the model with caps 1.2 times the base.

### D9. When caps more than doubled in 2023, did EPS firms fill them? (Ministry items 2 and 14)

Manufacturing E-9 workplaces and workers, year-end (our sums of the Ministry's industry tables, KSIC C incl. shipbuilding):

| Year | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Workplaces | 39,343 | 36,457 | 34,457 | 36,650 | 39,049 | 40,420 | 40,910 |
| E-9 workers | 180,335 | 146,017 | 129,406 | 163,055 | 197,937 | 217,999 | 224,910 |
| Workers per workplace | 4.58 | 4.01 | 3.76 | 4.45 | 5.07 | 5.39 | 5.50 |

The September 2023 schedule multiplied the caps of plants with 1-50 Korean workers by 2.2 to 3 (2019: 5-12 workers; from 2023: 11-30), and the per-round limit on new permits (3-6 per plant) was abolished in 2023. Supply did not hold plants back in 2024-25: the manufacturing quota was not filled (D7). Yet workers per E-9 workplace rose only from 4.58 to 5.39 (+18%) and 5.50 in 2025. Caveat: the stock adjusts slowly (permits last about three years), and the 2019-2024 change also reflects demand.

**Verdict.** Supports the main result: caps were not the binding limit for most EPS firms. Both years are calibration targets; the model's 2019-to-2024 change is reported next to the data in TESTS.md.

### D10. Do EPS workers move between workplaces? (Ministry item 13)

Approved workplace changes: 66,533 in 2024 against 271,925 E-9 workers at year-end (all sectors), about 24% a year. Workers cannot choose their first workplace, and changes need approval, but a quarter of the stock moves each year.

**Verdict.** The model treats EPS workers as allocated by plants' access, not by workers' choice. The mobility figure says the allocation is not frozen; a price regime that moves workers toward plants that value them is not far from what workplace changes already do at the margin. Stated as context, not a model input.

## Not held by the Ministry (reply of November 30, 2026)

- **Cap use by size, and whether caps bind in 2024** — Ministry item 3. The Ministry does not hold it (부존재). The 2019 survey and the 2019-to-2024 change in workers per workplace (D9) are our evidence.
- **Applications and allocations by size** — Ministry item 4. Only totals were disclosed (D7).
- **Exits of EPS users and non-users** — Ministry items 7 and 8. Not held. The closure check stays with Lee, Peri and Yang.
- **Size transitions** — Ministry item 9. Not held.
- **Share of manual-intensive plants** — Ministry item 10. Not held; the public labor force survey report has no manufacturing-by-occupation table. Stays calibrated.
- **Korean recruitment before applying, by size** — Ministry item 11. Not held. The survey's unfilled shares (D2) remain the evidence on ξ.
- **Pay of Korean and E-9 workers** — Ministry item 12. Not held. The survey's wage ratio (D1) remains the evidence.
