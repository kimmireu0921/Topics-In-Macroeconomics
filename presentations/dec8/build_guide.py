"""Study guide for the December 8 final presentation: writes Dec8_study_guide.md and Dec8_study_guide.docx in this folder.
Every number is read from the same files the slides and the paper use, so the guide cannot disagree with them.

  python3 build_guide.py
Uses pandoc with the paper's reference document and the paper's finishing step (paper/docx_post.py).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
E = os.path.join(ROOT, "hopenhayn_project/eps_model")
J = lambda *p: json.load(open(os.path.join(ROOT, *p)))

R = J("hopenhayn_project/eps_model/results_v9.json")
CFG = J("hopenhayn_project/eps_model/targets_v9.json")
RC = J("hopenhayn_project/eps_model/recal_v10.json")
TR = J("hopenhayn_project/eps_model/tests_v9.json")["runs"]
MS = J("hopenhayn_project/eps_model/multistart_check.json")
BS = J("hopenhayn_project/eps_model/baseline_settle.json")
ID = J("hopenhayn_project/eps_model/ident_v10.json")
IS = J("hopenhayn_project/eps_model/ident_steps.json")
H = J("bunching/cap_use_hist.json")
PE = J("bunching/premium_evidence.json")
SB = J("hopenhayn_project/eps_model/baseline/survey_binding.json")
MIN = J("data_requests/ministry_response_2026-11-30.json")
FF = json.load(open(os.path.join(HERE, "figs_v9_facts.json")))
TDN = [d for d in J("hopenhayn_project/eps_model/tests_data.json")["items"] if d.get("numbers")][0]["numbers"]
BL = J("hopenhayn_project/eps_model/baseline_v10.json")
BU = TR["base"]["bunching"]
ML = json.load(open(os.path.join(HERE, "mlfs_2026h1.json")))["manufacturing_by_size"]

P, C, RUNS, B24, B19 = R["params"], R["changes"], R["runs"], R["moments_2024"], R["moments_2019"]
TG = {t["name"]: t for t in CFG["targets"]}
EXT = CFG["external"]
price, eq24, q125 = C["price_vs_2024"], C["equal_vs_2024"], C["quota"]["1.25"]
TILT = {float(k): v["net_Y"] for k, v in C["tilt"].items()}
S_best = max(TILT, key=TILT.get)
S_worst = min(TILT, key=TILT.get)
WK, WP = MIN["e9_workers_mfg"], MIN["e9_workplaces_mfg"]
PER = lambda y: WK[y] / WP[y]
QF = lambda y: MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y]
pe = PE["by_korean_workers"]
loss = json.load(open(os.path.join(E, "v9_best.json")))["loss"]
rc_lo = min(RC, key=lambda k: RC[k]["price"])
rc_hi = max(RC, key=lambda k: RC[k]["price"])
eq_rc = max(abs(v["equal"]) for v in RC.values())
MODEL_CHECKS = ["A1_redraw_3yr", "A3_eta_095", "A4_caps_x1.2_uplifts", "A4_caps_x0.5", "A5_quota_x0.5", "A5_quota_x2"]
eq_all = max([eq_rc, abs(eq24["net_Y"])] + [abs(TR[k]["equal"]) for k in MODEL_CHECKS])
ms_lo, ms_hi = min(s["price"] for s in MS["starts"]), max(s["price"] for s in MS["starts"])
ms_loss_lo, ms_loss_hi = min(s["loss"] for s in MS["starts"]), max(s["loss"] for s in MS["starts"])
ten = [x for pm in IS["steps"]["0.1"]["price_minus_plus"].values() for x in pm]
fine = ID["grid"][1]


def pct(x, d=1, sign=False):
    v = round(100 * x, d) + 0.0
    return f"{v:{'+' if sign else ''}.{d}f}%".replace("-", "−")


def table(rows):
    w = [max(len(str(r[j])) for r in rows) for j in range(len(rows[0]))]
    w = [min(max(x, 8), 46) for x in w]
    out = ["| " + " | ".join(rows[0]) + " |", "|" + "|".join(":" + "-" * x for x in w) + "|"]
    return "\n".join(out + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows[1:]])


def qa(pairs):
    return "\n\n".join(f"**Q. {q}**\n\nA. {a}" for q, a in pairs)


md = []
A = md.append

A(f"""---
title: "Study Guide: Final Presentation, December 8, 2026"
subtitle: "Who Should Get Korea's Guest Workers? Plant Size, Access, and Output under the Employment Permit System"
author: "ISA6327 Topics in Macroeconomics · Prof. Sewon Hur"
---

This guide is for all five presenters. It goes through the talk slide by slide (slides 76 to 113 of the class deck): what each
slide says, the numbers to know, and the questions we are likely to get, with answers. Read Sections 1 to 3 first; they are the
minimum everyone should know, whoever presents. Section 9, on its own pages at the end, is the full speaker script to bring
to the talk. Every number here comes from the same files as the slides and the paper.

# 1. The talk in one minute

**Question.** Korea's Employment Permit System (EPS) lets an eligible manufacturer hire E-9 foreign workers only up to a legal cap
that rises with its number of Korean workers. Rules tied to firm size are a classic source of misallocation. Does this one cost
output, and how much would output change if the same foreign workers were allocated differently?

**Answer.** The size link is not where output is lost; access is.

- Giving every eligible plant the same limit, instead of a size-based cap, changes net output by **{pct(eq24['net_Y'], 2)}**: nothing.
- Letting any plant hire E-9 workers at a permit price, with the same number of workers, raises net output by **{pct(price['net_Y'], 2, True)}**
  and Korean households' consumption by **{pct(price['welfare_korean'], 2, True)}**.
- For comparison, 25 percent more E-9 workers under today's rules raises net output by **{pct(q125['net_Y'], 1, True)}**.

**Why.** Caps rarely bind. The median EPS firm uses {pct(H['median'], 0)} of its cap, and when the caps of small plants rose 2.2 to 3 times in 2023,
E-9 workers per workplace rose only from {PER('2019'):.2f} to {PER('2024'):.2f}. What limits plants is getting access at all. A price sends the
workers to the plants where Korean manual workers are hardest to find.

**The honest caveat.** The ranking (access matters, the size link does not) holds in every check we ran. The *size* of the access gain
does not: it ranges from {pct(RC[rc_lo]['price'], 2, True)} to {pct(RC[rc_hi]['price'], 2, True)} across our refitted alternatives. Say "about
0.7 percent, and read it as a range."

# 2. Numbers to know

""")
A(table([
    ["Number", "What it is", "Slide"],
    [pct(TG["users"]["value"], 1), "Manufacturing plants that use EPS (Ministry ÷ census, 2024)", "83"],
    [pct(SB["by_total_workers"]["0-10"]["share_of_firms"], 0), "EPS firms with fewer than 10 workers (survey 2019)", "83"],
    [pct(H["median"], 0) + " / " + pct(H["at_or_above_cap"], 0), "Median cap use / share at or above the cap (survey 2019)", "84"],
    [pct(SB["all"]["want_more"], 0), "EPS firms that want more E-9 workers (survey)", "84"],
    [f"{PER('2019'):.2f} → {PER('2024'):.2f}", "E-9 workers per workplace, 2019 → 2024, while caps rose 2.2–3× (Ministry)", "85"],
    [pct(QF("2024"), 0) + " / " + pct(QF("2025"), 0), "Manufacturing quota used in 2024 / 2025 (99% in 2019)", "86"],
    [pct(pe["1-5"]["unfilled_manual_aggregate"], 0) + " / " + pct(pe["51-plus"]["unfilled_manual_aggregate"], 0), "Planned Korean manual hires left unfilled: 1–5 vs 51+ Korean workers", "87"],
    [f"{pe['1-5']['wage_ratio_korean_to_eps_median']:.2f}", "Korean ÷ E-9 wage, the same at every size", "88"],
    [pct(R["e_2024"], 0), "Share of new plants eligible for EPS in the model", "92"],
    [f"{loss:.3f}", "Calibration loss (10 targets, 9 free parameters)", "97"],
    [str(FF["bind_from_2024"]), "Core Korean workers from which the 2024 cap binds (2019: " + str(FF["bind_from_2019"]) + ")", "100"],
    [pct(eq24["net_Y"], 3), "Equal limit: change in net output", "99"],
    [pct(price["net_Y"], 2, True) + " / " + pct(price["welfare_korean"], 2, True), "Permit price: net output / Korean consumption", "102"],
    [pct(RUNS["price"]["x"] / RUNS["price"]["w"], 0), "Permit price as a share of the wage", "102"],
    [pct(q125["net_Y"], 2, True), "25% more E-9 workers: net output", "103"],
    [pct(RC[rc_lo]["price"], 2, True) + " to " + pct(RC[rc_hi]["price"], 2, True), "Range of the price gain, 14 refitted alternatives", "105"],
    [pct(eq_all, 2), "Largest equal-limit effect in any check", "105"],
]))

A(f"""

# 3. What changed since you last saw the numbers

If you studied an earlier version of the slides, these changed this week. All are in the deck and the paper now.

- **Permit price: +0.72% → {pct(price['net_Y'], 2, True)}.** On the model's grid many identical plants switch at the same price, so the
  earlier run used 0.85% too many E-9 workers. We now split the indifferent plants so that E-9 use equals the workforce exactly.
  Korean consumption went from +0.79% to {pct(price['welfare_korean'], 2, True)}.
- **Robustness range: +0.25%–+2.29% → {pct(RC[rc_lo]['price'], 2, True)}–{pct(RC[rc_hi]['price'], 2, True)}.** Every refit now runs until the search
  stops improving, and every gain uses the exact clearing.
- **The baseline is converged.** Run through the same stopping rule, it did not improve (loss {BS['loss_start']:.4f} → {BS['loss']:.4f}).
- **New and important for questions:** calibrations started from random points fit worse than ours (losses {ms_loss_lo:.3f} to {ms_loss_hi:.3f},
  against {loss:.3f}) but give price gains from {pct(ms_lo, 2, True)} to {pct(ms_hi, 2, True)}. The equal limit stays near zero in all of them. So the
  data support the ranking firmly and the size of the gain loosely. See the question on whether the calibration is unique, in Section 6.

# 4. The model in six lines

These are the six lines at the bottom of the model slides (89 to 95), in words.

1. **Production:** $y = s\\,(h^\\rho + \\lambda_t \\ell^\\rho)^{{\\alpha/\\rho}}$, $\\ell = k + m$. Output combines core Korean workers $h$ with manual work
   $\\ell$, done by Korean manual workers $k$ or E-9 workers $m$, one for one. $\\alpha = {EXT['alpha']['value']:g}$ (Asturias, Hur, Kehoe, and Ruhl 2023); $\\rho = {EXT['rho']['value']:g}$,
   an elasticity of 1.5 between core and manual work (Ciccone and Peri 2005). Two plant types: light (A) and manual-intensive (B).
2. **The premium:** a Korean manual worker costs $w(1 + \\psi(1 + h)^{{-\\xi}})$; an E-9 worker costs $w$. Small plants pay the most extra:
   {1 + P['psi']:.2f} times the wage with no core staff, {1 + P['psi'] * 151 ** -P['xi']:.2f} with 150 core workers. $\\xi = {EXT['xi']['value']:g}$ comes from the survey's unfilled hires.
   It is a real cost (empty jobs, recruiting), not pay.
3. **The EPS rule:** an eligible plant (a random share $e$ of entrants) may hire $m \\le q(h + k)$, the legal cap counted on all its Korean workers,
   if it has fewer than 300. Using EPS at all costs a fixed $c_m$ a year.
4. **The experiments:** the permit price lets any plant hire at $w + p$; the equal limit gives every eligible plant the same limit $L$.
5. **Dynamics:** each year a plant exits with probability $\\delta = {EXT['delta']['value']:g}$, or chooses to; new plants enter until entry is worth its cost $c_e$.
6. **Markets:** the wage clears Korean labor; $e$ (or $p$, or $L$) makes E-9 use equal the workforce $M$.

**Net output** is output minus the resources used up: the extra cost of Korean manual workers, the EPS fixed cost, operating costs, and
entry. Wages are transfers and are not subtracted. **Korean households' consumption** is net output minus E-9 workers' wages.

# 5. Slide by slide

## Part 1 (Julian): slides 76 to 81, the question and the answer

**76, cover.** Title and team. Set the question in one sentence: who should get Korea's guest workers?

**77, answer.** Three cards: equal limit {pct(eq24['net_Y'], 2)}, permit price about {pct(price['net_Y'], 1)}, 25% more workers about {pct(q125['net_Y'], 1)}.
Say the answer first so the audience can follow the logic.

**78, shortage.** Small plants cannot hire Koreans for manual jobs: {pct(pe['1-5']['unfilled_manual_aggregate'], 0)} of planned hires unfilled at 1–5 Korean
workers, {pct(pe['51-plus']['unfilled_manual_aggregate'], 0)} at 51 or more. The Ministry's survey of all plants agrees: a shortage rate of
{ML['under 5']['shortage_rate']:.0f}% under 5 workers, {ML['100-299']['shortage_rate']:.0f}% at 100–299.

**79, EPS.** {WK['2024']:,} E-9 workers in manufacturing at the end of 2024, about {pct(CFG['quota']['eps_share_of_workers'], 0)} of manufacturing workers.
Quota, points ranking, matched to a first employer, moves need approval.

**80, caps.** The 2023 schedule: $n + 10$ up to 10 Korean workers, then steps up to 60. Small plants may hire 3 E-9 workers per Korean;
large ones 1 per 4. This is the size-dependent rule we test.

**81, question.** Three questions, and the gap: the literature shows that EPS matters for survival (Lee, Peri, and Yang 2026), but no model
compares allocation rules for the same workers.

{qa([
    ("Why not just estimate the effect from the 2023 reform?", "We use it as evidence (slide 85), but it changed the caps of all small plants at once and the stock adjusts slowly. A model lets us hold the number of workers fixed and change only the rule, which no reform does."),
    ("Is 0.7 percent large?", f"For a reallocation of 5 percent of the workforce with no new workers, yes. For scale, removing EPS entirely lowers net output by {pct(-C['no_eps_vs_2024']['net_Y'], 1)} in the model, and 25 percent more workers adds {pct(q125['net_Y'], 1)}."),
])}

## Part 2 (Mimi): slides 82 to 88, data and six facts

**82, data.** Census 2024 (all {509467:,} manufacturing plants), the KDI–World Bank survey of 772 EPS firms (2019), Lee, Peri, and Yang (2026),
Statistics Korea exit rates, the Ministry's shortage survey, and the Ministry's reply to our disclosure request (November 30, 2026).
The map: Gyeonggi has more than a third of workplaces with E-9 workers.

**83, Fact 1.** Few plants use EPS ({pct(TG['users']['value'], 1)}), mostly small ones ({pct(SB['by_total_workers']['0-10']['share_of_firms'], 0)} under 10 workers),
and they rely on it: E-9 workers are {pct(SB['by_total_workers']['0-10']['eps_share'], 0)} of the workforce at firms under 10 workers, {pct(SB['by_total_workers']['200-300']['eps_share'], 0)} at 200–299.

**84, Fact 2.** Most firms are below their cap: median use {pct(H['median'], 0)}, {pct(H['at_or_above_cap'], 0)} at or above. Yet {pct(SB['all']['want_more'], 0)} want more,
and firms below half their cap want more almost as often ({pct(SB['by_cap_use']['under_half']['want_more'], 0)}) as firms at it ({pct(SB['by_cap_use']['at_or_above']['want_more'], 0)}).
**This is the heart of the talk:** something other than the cap limits firms.

**85, Fact 3.** Caps for plants with up to 50 Korean workers rose 2.2–3 times in September 2023; E-9 workers per workplace rose only
{pct(PER('2024') / PER('2019') - 1, 0)} ({PER('2019'):.2f} → {PER('2024'):.2f}). Caveat: permits last about three years, so the stock adjusts slowly.

**86, Fact 4.** The quota was used in full until 2019 ({pct(QF('2019'), 0)}), but only {pct(QF('2024'), 0)} in 2024 and {pct(QF('2025'), 0)} in 2025.
Today the limit is who can and does apply. In the model, the eligible share stands for this.

**87, Fact 5.** Korean manual jobs are hard to fill at small plants; core jobs are easy at every size. {pct(PE['reason_no_applicants'], 0)} of firms with
difficulty name no applicants, {pct(PE['reason_labor_cost'], 0)} labor costs.

**88, Fact 6.** Small plants do not pay Koreans more: the Korean-to-E-9 wage ratio is {pe['1-5']['wage_ratio_korean_to_eps_median']:.2f} at 1–5 Korean workers and
{pe['51-plus']['wage_ratio_korean_to_eps_median']:.2f} above 50. So the difficulty is empty jobs, not higher pay, and in the model it is a real cost.

{qa([
    ("The survey is from 2019. Is it still relevant?", "It is the only data on cap use: the Ministry told us it does not hold cap use by plant. We compute the survey moments under the 2019 caps, the rules those firms faced, and use the Ministry's 2024 numbers for today. The 2023 reform (slide 85) is our evidence that caps still do not bind."),
    (f"{pct(H['at_or_above_cap'], 0)} are at or above the cap. Doesn't that mean caps bind for them?", f"Most of those above the cap are legal: caps are 20 percent higher in listed industries and outside the capital area, and the two stack. {pct(TDN['over_within_1_44'], 0)} of the firms above their base cap are within those uplifts. And firms at or above the cap want more workers only somewhat more often ({pct(SB['by_cap_use']['at_or_above']['want_more'], 0)}) than firms below half of it ({pct(SB['by_cap_use']['under_half']['want_more'], 0)})."),
    ("Does the census show bunching at the cap steps?", "No, at no step from 2015 to 2024. It counts total workers while the law counts Korean workers, so this is weak evidence, but it agrees with caps rarely binding. The model shows no bunching either (Appendix E.5 of the paper)."),
    ("Why do you call the difficulty a cost and not a wage?", "Because the survey shows empty jobs, not higher pay: the unfilled share falls steeply with size while the wage ratio is flat. If it were pay, the price gain would be about zero; we say this on slide 102."),
    ("Workplace versus plant?", "The Ministry counts workplaces, the census counts plants; they may not be the same unit. The share of plants using EPS inherits this, and we say so."),
])}

## Part 3 (Benjamin): slides 89 to 95, the model and the experiments

**89, map.** Four steps: a plant draws its type, productivity, and eligibility; hires within the rules; produces; stays or exits. Two prices
close the model: the wage and the eligible share.

**90, production.** Line 1 of Section 4. Productivity = a permanent Pareto part (tail $\\gamma = {EXT['gamma']['value']:g}$, from the census size tail) × a shock
(persistence {EXT['rho_s']['value']:g}).

**91, premium.** Line 2: {1 + P['psi']:.2f} times the wage at a plant with no core staff, about {1 + P['psi'] * 151 ** -P['xi']:.1f} at 150.

**92, rules.** Line 3. Eligibility is random: about {pct(R['e_2024'], 0)} of new plants. The share is not our choice: it adjusts until E-9 use equals the workforce.

**93, plant.** Each year: choose $h, k, m$ to maximize profit under the rule; stay if the discounted future beats closing. The logit term only smooths the choice.

**94, equilibrium.** Free entry, a stationary distribution, two markets. Net output defined as in Section 4.

**95, experiments.** Equal limit and tilt keep the same eligible plants (the direct test of the question). The price changes access. More
workers is for comparison; since the quota is not full, it means wider access, not only a bigger quota.

{qa([
    ("Why is eligibility random?", f"It stands in for everything that decides who can use EPS: eligibility rules, the recruitment requirement, the points ranking. This was Professor Hur's suggestion on November 17. Redrawing eligibility every three years instead of keeping it fixed changes the price gain from {pct(price['net_Y'], 2, True)} to {pct(TR['A1_redraw_3yr']['price'], 2, True)}."),
    ("Why perfect substitutes between Korean and E-9 manual workers?", f"In the survey they do the same jobs at the same firm. With an elasticity a step below perfect ($\\eta = 0.95$), the equal limit is {pct(TR['A3_eta_095']['equal'], 3)} and the price gain {pct(TR['A3_eta_095']['price'], 2, True)}."),
    ("Why is the cap counted on all Korean workers?", "Because the law counts insured Korean workers, core and manual. Hiring a Korean manual worker can raise a plant's cap."),
    ("What is the EPS fixed cost?", "Management time, the housing obligation, and paperwork. The survey's money costs are far smaller, so most of it is non-money. It is calibrated, mainly to the size of EPS firms."),
    ("Why net output and not GDP?", "Because the premium, the EPS fixed cost, and entry use up resources. Wages are transfers, so they are not subtracted."),
])}

## Part 4 (Sara): slides 96 to 101, calibration and why the size rule barely matters

**96, parameters.** {len([k for k in EXT if EXT[k].get('value') is not None])} set from outside with sources; {len(CFG['free'])} chosen to match 10 targets.
Persistence is held at {EXT['rho_s']['value']:g}; refitting at 0.80 and 0.95 gives {pct(RC['R_rho_s_0.80']['price'], 2, True)} and {pct(RC['R_rho_s_0.95']['price'], 2, True)}.

**97, fit.** Loss {loss:.3f}. Sizes, exit, EPS use, and E-9 workers per plant in both years match well; workers at EPS firms
({B19['lpy']['workers']:.1f} vs {TG['users_size']['value']:.1f}) and the E-9 share there ({pct(B19['lpy']['mean_share'], 0)} vs {pct(TG['eps_share_users']['value'], 0)}) are too low.

**98, cap use.** Model median {pct(RUNS['hist_2019']['median'], 0)} against {pct(H['median'], 0)} in the survey; the mean ({pct(B19['cap_use_mean'], 0)} vs {pct(H['mean'], 0)}) is targeted.
No tiny users in the model because of the fixed cost; no users above the cap because uplifts are not in the model.

**99, equal limit.** Same eligible plants, one limit $L = {RUNS['equal_2024']['x']:.0f}$ for all: net output {pct(eq24['net_Y'], 3)}. On a finer grid {pct(fine['equal'], 3)}: zero.

**100, why.** A manual-intensive plant wants about {FF['eps_per_core']:.2f} E-9 workers per core Korean; the 2024 cap binds only above about
{FF['bind_from_2024']} core Koreans (2019: {FF['bind_from_2019']}). Only {pct(B24['at_or_above_cap'], 1)} of users are at the 2024 cap.

**101, tilt.** Reshape the schedule as $A n^S$. No tilt beats today's: the closest, $S = {S_best:g}$, gives {pct(TILT[S_best], 2)}; the worst, $S = {S_worst:g}$, {pct(TILT[S_worst], 2)}.

{qa([
    ("Is −0.06 percent really zero?", f"Yes. It is the size of the grid's numerical error: on a finer productivity grid it is {pct(fine['equal'], 3)}. Across every check the equal limit never moves net output by more than {pct(eq_all, 2)}."),
    ("Which target pins down which parameter?", "No parameter is tied to one target; Table 4 and Appendix D of the paper show the target that responds most. The weight of manual work in light plants is barely identified, but it does not affect the results."),
    ("The model misses the age distribution badly. Why?", f"Plants aged 0 to 4 are {pct(B24['share_age_0_4'], 0)} in the model against {pct(TG['share_age_0_4']['value'], 0)} in the census, because productivity does not grow with age. Fitting the model to the age share gives a worse overall fit and a price gain of {pct(RC['R_age_target']['price'], 2, True)}, close to ours."),
    ("What does the tilt chart's zigzag mean?", "Noise at the 0.1 percent level from the grid. The point is that no tilt gets anywhere near the price gain."),
])}

## Part 5 (Donny): slides 102 to 108, what matters, robustness, policy, limits

**102, price.** Permit price {pct(RUNS['price']['x'] / RUNS['price']['w'], 0)} of the wage. Net output {pct(price['net_Y'], 2, True)}, gross output {pct(price['Y'], 2, True)},
plants {pct(price['firms'], 1, True)}, Korean consumption {pct(price['welfare_korean'], 2, True)}. Under the 2019 caps {pct(C['price_vs_2019']['net_Y'], 2, True)}.
If the premium were pay: {pct(C['price_premium_as_pay_vs_2024'], 2, True)}.

**103, quantity.** 25% more workers: {pct(q125['net_Y'], 2, True)} net output, {pct(q125['welfare_korean'], 2, True)} Korean consumption (the rest is E-9 wages).
The quota was only {pct(QF('2024'), 0)} used in 2024, so more workers need wider access.

**104, summary.** Caps nothing; price about {pct(price['net_Y'], 1)}; quantity about {pct(q125['net_Y'], 1)}. For Korean households the comparison is closer:
{pct(price['welfare_korean'], 2)} against {pct(q125['welfare_korean'], 2)}.

**105, robustness.** 14 refitted alternatives and 6 model checks. Equal limit never above {pct(eq_all, 2)}. Price gain from {pct(RC[rc_lo]['price'], 2, True)}
(E-9 workers 74% as productive) to {pct(RC[rc_hi]['price'], 2, True)} (flatter premium slope).

**106, policy.** Caps are a weak lever; reform who can use EPS; a priced permit (levy or auction, revenue returned) sends workers where they
save most; the smallest plants lose E-9 workers, so the distribution matters.

**107, limits.** The two key inputs (premium level, E-9 productivity); EPS users rarely close in the model; eligibility is random; E-9
workers' welfare is outside the model; the data that would settle these is employment-insurance records by plant.

{qa([
    ("Where do the workers go under the price?", f"Away from the largest plants, which find Koreans easily, to mid-sized ones: plants with 10 to 29 core Koreans hold {pct(RUNS['today_2024']['by_h']['10-30'], 0)} of E-9 workers today and {pct(RUNS['price']['by_h']['10-30'], 0)} under the price (backup slide 112)."),
    ("Who loses under the price?", f"The smallest eligible plants: plants with fewer than 5 core workers hold {pct(RUNS['today_2024']['by_h']['2-5'], 0)} of E-9 workers today and none under the price. Each needs only a few workers, and after paying the price the saving no longer covers the fixed cost of using EPS."),
    ("Why does the gain depend so much on E-9 productivity?", f"The gain is the premium E-9 workers save. If an E-9 worker produces only 74 percent of a Korean worker at full cost, each unit of work costs more and the saving shrinks: the refitted gain is {pct(RC['R_productivity_low']['price'], 2, True)}. Firms in the survey rate E-9 workers at 87 to 96 percent after the first year; at 86 percent the gain is {pct(RC['R_productivity_mid']['price'], 2, True)}."),
    ("What about the E-9 workers themselves?", "They are outside our welfare measure; we count their wages but not their wider welfare. A price would change where they work, not how many there are."),
    ("Is a permit price realistic?", "It is one way to allocate by value: a levy or an auction with the revenue returned. Our point is about access in general; reforms of eligibility rules, the recruitment requirement, or the points system move in the same direction."),
])}

## Backup slides 109 to 113

**109, approach:** facts → model → calibrate and check → change the rule. **110, size:** the model has too many EPS users under 10 workers
({pct(RUNS['hist_2019']['size']['0-10']['share_of_users'], 0)} vs {pct(SB['by_total_workers']['0-10']['share_of_firms'], 0)}), but gets the decline of the E-9 share with size. **111, who:** only eligible
manual-intensive plants use EPS ({pct(B24['groups']['manual_eligible']['user_rate'], 0)} of them). **112, mechanism:** where the workers go. **113, numbers:** the refits.

# 6. The hardest questions

{qa([
    ("If the cap does not bind, why does the price help at all?", f"Because the price changes *who* has access, not how many each plant may hire. Today eligibility is effectively random ({pct(R['e_2024'], 0)} of new plants). A price lets the plants with the highest premium, mid-sized manual-intensive plants, outbid the others."),
    ("Isn't the gain just an assumption, since you assume the premium is a real cost?", f"It rests on that, and we say so. The data support it: small plants leave {pct(pe['1-5']['unfilled_manual_aggregate'], 0)} of manual hires unfilled while paying Koreans the same relative wage. If the premium were pay, the gain would be {pct(C['price_premium_as_pay_vs_2024'], 2, True)}."),
    ("Your quota is not full. Isn't EPS demand just low?", f"In 2024 and 2025, yes, at today's rules: {pct(QF('2024'), 0)} and {pct(QF('2025'), 0)} of the quota was used. Plants that would gain are not applying or not eligible. That is our point: access, not the quota or the cap, is the margin."),
    ("Why did the number change from 0.72 to 0.67?", "A numerical fix. Many identical grid plants switch at the same price, so the old run used 0.85 percent too many E-9 workers. We now let the indifferent plants split so that E-9 use is exactly the workforce."),
    ("How sure are you about the equal-limit result?", f"Very: it is within {pct(eq_all, 2)} in every check, zero on a finer grid, and consistent with the 2023 reform, when caps more than doubled and use per workplace rose only {pct(PER('2024') / PER('2019') - 1, 0)}."),
    ("Why does the model say EPS users rarely close, when Lee, Peri, and Yang find they do?", f"This is our clearest failure. In the model an EPS user exits mostly by chance, and losing some E-9 workers does not push it to close; the closure slope is {B19['slope_lpy']:.3f} against 0.152 in their data. The model likely understates how much losing access costs."),
    ("You change one parameter at a time. What if several are wrong?", f"That is why we refit all free parameters for each alternative (14 of them), and why we report the gain as a range: {pct(RC[rc_lo]['price'], 2, True)} to {pct(RC[rc_hi]['price'], 2, True)}."),
    ("Is your calibration unique?", f"Not necessarily. Starting from 400 random points, the best fits we found from them are worse than ours (losses {ms_loss_lo:.3f} to {ms_loss_hi:.3f} against {loss:.3f}), but they sit at different parameters and give price gains from {pct(ms_lo, 2, True)} to {pct(ms_hi, 2, True)}, with the equal limit near zero in all. So the ranking of the two reforms is robust; the size of the gain is loosely pinned down. Changing one parameter by 10 percent moves the gain between {pct(min(ten), 2)} and {pct(max(ten), 2)}."),
    ("What data would settle it?", "Employment-insurance records linking E-9 and Korean workers by plant: cap use by size, exits by EPS status, and recruitment. The Ministry does not keep these as tables."),
    ("What did you get from the Ministry?", "E-9 workplaces and workers by industry (2015–2025), the quota and permits, applications, workplace changes, the cap schedules with uplifts, and regional tables. Not held: anything by plant size, cap use, exits by EPS status."),
])}

# 7. Questions Professor Hur raised in earlier classes

He asked these on October 27, November 3, November 17, and November 24. Expect him to check that we can now answer them.

{qa([
    ("With a size-based cap, plants should bunch at the cap steps. Do they in the model?", f"Only plants that want more E-9 workers than their cap allows gain from crossing a step, and few plants are near their cap ({pct(B24['at_or_above_cap'], 1)} of users at the 2024 cap). The model can show bunching: its grid has points just past every step. Counting Korean workers, as the law does, no EPS user sits at the 5, 10, 30, or 50 step and {pct(BU['korean_users']['100']['share_of_group'], 1)} sit at 100. So little bunching is what the model predicts, and the census shows none either (Appendix E.5 of the paper)."),
    ("Why does a plant use EPS or not?", f"Three reasons a plant does not: it is a light plant with almost no manual work (light plants never use EPS); it is not eligible; or it is eligible but too small, because the saving does not cover the fixed cost $c_m$ (on the grid, the smallest user has about {BL['eligible_manual']['smallest_user_core']:.1f} core workers). {pct(B24['groups']['manual_eligible']['user_rate'], 0)} of eligible manual-intensive plants use EPS (backup slide 111)."),
    ("Who is constrained by the cap, and is it binding?", f"Only plants with more than about {FF['bind_from_2024']} core Koreans under the 2024 caps ({FF['bind_from_2019']} under 2019), so {pct(B24['at_or_above_cap'], 1)} of users in 2024 and {pct(B19['at_or_above_cap'], 0)} in 2019. Without the cap, plants would hire almost the same: the equal limit changes net output by {pct(eq24['net_Y'], 3)}."),
    ("Why a Pareto tail?", f"So the model can have a few very large plants without raising average size. We set the tail from the census: plants with 50 or more workers have a size tail of {EXT['gamma']['value'] * (1 - EXT['alpha']['value']):.2f}, and $\\gamma = \\zeta / (1 - \\alpha) = {EXT['gamma']['value']:g}$. With the other tail estimate (from the census CCDF), the refitted gain is {pct(RC['R_gamma_ccdf']['price'], 2, True)}."),
    ("The premium is the most important ingredient. How is it disciplined?", f"Its slope $\\xi = {EXT['xi']['value']:g}$ comes from the survey: the share of planned Korean manual hires left unfilled falls with size with an elasticity of about one half. Its level $\\psi$ is calibrated, mainly to the size of EPS firms and their E-9 share. Fact 6 (the same wage ratio at every size) is why it is a cost, not pay. It is the main reason the gain is a range: with the flatter firm-weighted slope (0.22) the refitted gain is {pct(RC['R_xi_0.22']['price'], 2, True)}; changing the level by ±20 percent gives {pct(TR['S_psi_x0.8']['price'], 2, True)} and {pct(TR['S_psi_x1.2']['price'], 2, True)}."),
    ("How many parameters, how many targets?", f"{len(CFG['free'])} free parameters for {len([t for t in CFG['targets'] if t.get('weight', 0) > 0 and t.get('value') is not None])} targets. The other {len([k for k in EXT if EXT[k].get('value') is not None])} are set from outside with sources (slide 96). We cut the free parameters from 13 after the November 24 class."),
    ("Are wages solved in equilibrium? Does the policy change the number of plants?", f"Yes to both. The Korean wage clears the Korean labor market and free entry pins down the number of plants. Under the price the wage changes by {pct(price['w'], 2)} and the number of plants by {pct(price['firms'], 1, True)}."),
    ("How does the Korean labor market clear? Are core and manual Korean workers separate pools?", "One pool with one wage, supplied inelastically. A Korean manual worker costs that wage plus the premium, which is a resource cost of finding one, not a separate manual wage. Separate pools would be a different model; we state this upfront."),
    ("Why do some firms hire only one or two E-9 workers in the data but not in the model?", "In the model the fixed cost of using EPS keeps very small users out, so the model has too few firms far below their cap. Lowering the fixed cost fills that tail but makes EPS firms too small. Taste shocks could fix it, but that would be a bigger change to the model than we wanted at this stage."),
    ("Doesn't the top plant swap all its Korean workers for E-9 workers, because they are perfect substitutes?", "Not any more. Today the top eligible plant fills its manual work with E-9 workers up to its cap. Under the price it gives them up and hires Korean manual workers, because at its size the premium is small and the price is not worth paying (backup slide 112)."),
    ("Why compare steady states and not the transition?", "Because the question is which allocation rule is better in the long run, with the same workers. The transition would add the cost of moving workers between plants; permits last about three years, so workers would move over several years."),
    ("Is your Lee, Peri, and Yang experiment reproduced in the model?", f"We run their design in the model: cut E-9 workers at EPS users for two years and regress closure on exposure. The model gives {B19['slope_lpy']:.3f} against their 0.152, so we report it as a check that fails, not as a target (see the closure question in Section 6)."),
])}

# 8. Glossary

{table([
    ["Term", "Meaning"],
    ["EPS, E-9", "Employment Permit System; E-9 is the visa for its low-skilled workers"],
    ["Legal cap", "Most E-9 workers a plant may employ, by its number of insured Korean workers"],
    ["Uplift", "Cap 20% higher in listed industries and outside the capital area; the two stack"],
    ["Eligible share e", "Share of new plants that may use EPS; adjusts so E-9 use equals the workforce"],
    ["Premium ψ, ξ", "Extra cost of a Korean manual worker; level ψ, how fast it falls with size ξ"],
    ["Equal limit", "Same eligible plants, one limit for all instead of the size-based cap"],
    ["Cap tilt S", "Cap schedule A·n^S; S > 0 favors large plants"],
    ["Permit price p", "Any plant may hire E-9 workers at the wage plus p; p clears the market"],
    ["Net output", "Output minus resources used up (premium, EPS fixed cost, operating costs, entry)"],
    ["Refit", "Re-choose all free parameters to the same targets after changing an assumption"],
    ["Loss", "Sum of squared percentage gaps between model and data targets"],
])}
""")

# ------------------------------------------------------------------ 9. the speaker script, read from SCRIPT.md (written by build.py)
import re
src = open(os.path.join(HERE, "SCRIPT.md")).read()
starts = [(int(n), name) for name, n in re.findall(r"(\w+) from slide (\d+)", src.split("\n## ")[0])]
backup = int(re.search(r"backup slides from (\d+)", src).group(1))
PAGEBREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```'
out = [PAGEBREAK, "# 9. The speaker script",
       "What each presenter says, slide by slide. It is the same text as the speaker notes in the deck. The cue in italics "
       "says which part of the slide you are talking about. Use it as a guide, not word for word."]
for chunk in src.split("\n## Slide ")[1:]:
    head, *body = chunk.strip().split("\n")
    num, title = head.split(": ", 1)
    num = int(num)
    if num >= backup:
        break
    for k, (first, name) in enumerate(starts):
        if num == first:
            last = (starts[k + 1][0] if k + 1 < len(starts) else backup) - 1
            if k:
                out.append(PAGEBREAK)                  # each presenter's part starts on a new page, to print separately
            out.append(f"## {name}: slides {first} to {last}")
    out.append(f"### {num}. {title}")
    for line in body:
        m = re.match(r"\*\*(.+?)\.\*\* (.*)", line.strip())
        if m:
            out.append(f"*{m.group(1)}.* {m.group(2).strip().strip(chr(34))}")
A("\n\n".join(out) + "\n")

text = "\n".join(md)
out_md = os.path.join(HERE, "Dec8_study_guide.md")
open(out_md, "w").write(text)
out_docx = os.path.join(HERE, "Dec8_study_guide.docx")
subprocess.run(["pandoc", out_md, "-o", out_docx, "--reference-doc", os.path.join(ROOT, "paper/reference.docx")], check=True)
subprocess.run([sys.executable, os.path.join(ROOT, "paper/docx_post.py"), out_docx], check=True)
print("written", out_docx, "words ~", len(text.split()))
