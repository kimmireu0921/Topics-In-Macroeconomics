"""Appendices A-G of the paper. build_paper.py calls build(g) with its own globals; every number is read from a file.
A section whose input file does not exist yet says so in a bracketed placeholder."""
import json
import os

import numpy as np

LETTERS = "ABCDEFG"


def build(g):
    R, CFG, MIN, PE, H, SB, TR, RC, ID, P, C, RUNS, B24, B19 = (g[k] for k in (
        "R", "CFG", "MIN", "PE", "H", "SB", "TR", "RC", "ID", "P", "C", "RUNS", "B24", "B19"))
    pct, table, fig, TODO, opt, J, EXT, TG = (g[k] for k in ("pct", "table", "fig", "TODO", "opt", "J", "EXT", "TG"))
    E = "hopenhayn_project/eps_model/"
    C24, C19, AGE = J("bunching/census_targets_2024.json"), J("bunching/census_targets_2019.json"), J("bunching/census_age.json")["2024"]
    BL, PC = J(E + "baseline_v10.json"), opt(E + "price_clear.json")
    R30, MS, BS = opt(E + "recal_v10_r30.json"), opt(E + "multistart_check.json"), opt(E + "baseline_settle.json")
    REC_LAB, FREE_LAB, TLAB, fmt = g["REC_LAB"], g["FREE_LAB"], g["TLAB"], g["fmt"]
    loss = g["loss"]
    price, eq24 = C["price_vs_2024"]["net_Y"], C["equal_vs_2024"]["net_Y"]
    num = lambda x, d=2: f"{x:.{d}f}".replace("-", "−")
    out, tn = [], [0]
    A = out.append

    ref = {}

    def tab(rows, caption, align=None, key=None):
        tn[0] += 1
        if key:
            ref[key] = tn[0]
        A(table(rows, align) + f"\n\n: Table A{tn[0]}. {caption}\n")
        return tn[0]

    # ------------------------------------------------------------------------------------------------ A. Data
    A(f"""# Appendix A. Data

This appendix lists every sample rule and every number the model takes from the data.

## A.1. Business census

The 2024 business census (MDIS, 전국사업체조사) lists {C24['plants']:,} manufacturing plants (KSIC section C). The public
file hides the headcount of {C24['masked']:,} of them ({pct(C24['masked'] / C24['plants'], 1)}) and reports only the number of digits:
1 to 9 workers ({C24['masked_by_code']['*']:,} plants), 10 to 99 ({C24['masked_by_code']['**']:,}), 100 to 999
({C24['masked_by_code']['***']:,}), 1,000 to 9,999 ({C24['masked_by_code']['****']:,}), and 10,000 or more
({C24['masked_by_code']['*****']:,}). We keep these plants and give each the average size, and the shares with 1 to 4 and
50 or more workers, of the plants in the same band whose headcount is shown. <<census>> compares the result with
dropping them.
""")
    tab([["", "With hidden headcounts imputed (used)", "Shown headcounts only"],
         ["Plants", f"{C24['plants']:,}", f"{C24['unmasked']['plants']:,}"],
         ["Average size (workers)", num(C24["average_size"]), num(C24["unmasked"]["average_size"])],
         ["Plants with 1–4 workers", pct(C24["share_1_4"], 1), pct(C24["unmasked"]["share_1_4"], 1)],
         ["Plants with 50+ workers", pct(C24["share_50plus"], 2), pct(C24["unmasked"]["share_50plus"], 2)],
         ["Workers, total", f"{C24['workers']:,.0f}", "—"]],
        "Census 2024, manufacturing: effect of the hidden headcounts.", key="census")
    A(f"""The census counts everyone who works at the plant, including foreign workers. The E-9 share of manufacturing
workers in the model, {pct(CFG['quota']['eps_share_of_workers'], 2)} for 2024 and {pct(CFG['quota_2019']['eps_share_of_workers'], 2)} for 2019,
divides the Ministry's count of E-9 workers by the census total ({C24['workers']:,.0f} and {C19['workers']:,.0f}). Plant age is the
census year minus the founding year; the {AGE['founding_year_missing_or_bad']:,} plants with a hidden headcount also have no founding
year in the file, so the age shares use the other {AGE['plants'] - AGE['founding_year_missing_or_bad']:,}. The plant count rose from
{C19['plants']:,} in 2019 to {C24['plants']:,} in 2024, mostly among plants with 1 to 4 workers ({pct(C19['share_1_4'], 1)} to
{pct(C24['share_1_4'], 1)} of plants). The model has one plant distribution, calibrated to 2024.

In the model, plants with fewer than five workers are compared with the census share of plants with 1 to 4
workers. Model labor is continuous, so this group includes plants that hire less than one worker.

## A.2. EPS survey

The KDI–World Bank survey of 2019 covers {SB['all']['firms']} manufacturing firms, all of which employ at least one E-9 worker. We
use the replication file of Dong, Lee, and Yang (2024). Cap use is the number of E-9 workers at the firm divided by its 2019
base cap, which we compute from the firm's number of listed Korean workers with the schedule in Table 1. No firm is dropped from
the cap-use statistics. A firm wants more E-9 workers if it reports a positive number when asked how many more it would hire
with no limit. <<capuse>> reports cap use by size, under the 2019 caps and, for the same 2019 workforce, under the 2024 caps.
""")
    tab([["Listed Korean workers", "Firms", "E-9 workers per firm", "Mean use of 2019 cap", "At or above 2019 cap", "Want more", "Mean use of 2024 cap"]]
        + [[k.replace("-", "–"), v["firms"], num(v["eps"], 1), pct(v["cap_2019_use"], 0), pct(v["at_or_above"], 0), pct(v["want_more"], 0), pct(v["cap_2024_use"], 0)]
           for k, v in SB["bins"].items()]
        + [["All", SB["all"]["firms"], num(SB["all"]["eps"], 1), pct(SB["all"]["cap_2019_use"], 0), pct(SB["all"]["at_or_above"], 0), pct(SB["all"]["want_more"], 0), pct(SB["all"]["cap_2024_use"], 0)]],
        "EPS survey: use of the legal cap by number of Korean workers. Source: KDI–World Bank EPS survey 2019; authors' calculations.", key="capuse")
    bk, nb = PE["by_korean_workers"], sum(v["firms"] for v in PE["by_korean_workers"].values())
    A(f"""Cells above 50 Korean workers are small, so we do not build targets on them. Timing matters little: with the August count
of Korean workers instead of the listed count, {pct(SB['check_survey_count']['at_or_above'], 1)} of firms are at or above their cap instead of
{pct(SB['all']['at_or_above'], 1)}.

The hiring statistics (Facts 5 and 6, and the premium slope $\\xi$) use the survey's question on Korean workers the firm planned to hire
and hired last year. Manual jobs are production and elementary jobs; core jobs are managers, professionals, and clerical staff. The
unfilled share of a size group is one minus total hires over total planned hires, among firms that planned at least one hire. Firms
with no Korean workers are left out, which leaves {nb} of the {SB['all']['firms']} firms. Regressing the log unfilled share of the five
size groups on the group mean of $\\log(1 + n)$ gives {num(PE['slope_log_unfilled_on_log_1_plus_n']['aggregate'])}, our $\\xi$. Giving each firm
equal weight within its group gives {num(PE['slope_log_unfilled_on_log_1_plus_n']['firm_mean'])}, which we use as a robustness value.
Both slopes rest on five points.
""")
    tab([["Korean workers", "Firms", "Planned a manual hire", "Manual hires unfilled", "Same, firms weighted equally", "Core hires unfilled", "Korean ÷ E-9 wage, median"]]
        + [[k.replace("-plus", "+").replace("-", "–"), v["firms"], v["firms_planning_manual"], pct(v["unfilled_manual_aggregate"], 0), pct(v["unfilled_manual_firm_mean"], 0),
            pct(v["unfilled_core_aggregate"], 0), num(v["wage_ratio_korean_to_eps_median"])] for k, v in bk.items()],
        "EPS survey: planned Korean hires left unfilled, and relative wages. Source: KDI–World Bank EPS survey 2019; authors' calculations.")
    yrs = [str(y) for y in range(2019, 2026)]
    A(f"""## A.3. Ministry data

The Ministry of Employment and Labor answered our disclosure request on November 30, 2026. It gave year-end E-9 workplaces and
workers by industry, the manufacturing quota, permits applied for and issued, workplace changes, the cap schedules with their
uplifts, and regional tables. Manufacturing is KSIC section C and includes the shipbuilding row the Ministry lists separately.
Workplaces with E-9 workers are tracked only from 2019. <<moel>> gives the series behind Figures 2 and 3.
""")
    tab([["", *yrs],
         ["E-9 workplaces", *[f"{MIN['e9_workplaces_mfg'][y]:,}" for y in yrs]],
         ["E-9 workers", *[f"{MIN['e9_workers_mfg'][y]:,}" for y in yrs]],
         ["Workers per workplace", *[num(MIN["e9_workers_mfg"][y] / MIN["e9_workplaces_mfg"][y]) for y in yrs]],
         ["Permits issued ÷ quota", *[pct(MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y], 0) for y in yrs]]],
        "Manufacturing E-9 workplaces, workers, and use of the quota. Source: Ministry of Employment and Labor (November 30, 2026).", key="moel")
    A(f"""The Ministry does not hold, and so could not give, E-9 data by plant size, the share of the cap that plants use, the number of
plants at their cap, applications by size, exits of plants with and without E-9 workers, recruitment of Koreans before applying, or
pay. These would be the natural tests of the model.

## A.4. Other sources and units

Lee, Peri, and Yang (2026) report the mean E-9 share and size of {761} EPS firms in their descriptive statistics; the model computes both the same way,
over E-9 users under the 2019 caps. The exit rate is for enterprises, not plants, and for all manufacturing; a multi-plant enterprise
exits only when all its plants do, so the two rates can differ. A workplace in the Ministry data and a plant in the census may
also not be the same unit. The share of plants using EPS, {pct(TG['users']['value'], 1)}, inherits this.

{fig('fig_map.png', 'Figure A1. Workplaces with E-9 workers by region, end of 2025, all industries (Gwangju and Jeollanam-do reported together). Source: Ministry reply (November 30, 2026), annex 2.', '3.6in')}
""")

    # ------------------------------------------------------------------------------------------------ B. Model
    A(f"""# Appendix B. Model and Computation

## B.1. Assumptions

<<assume>> lists the model's assumptions and where each is relaxed or tested.
""")
    tab([["Assumption", "Why", "Relaxed or tested"],
         ["Eligibility is random and permanent", "Stands in for the points ranking and the eligibility rules", "Redrawn over time, Table 9"],
         ["Korean and E-9 manual workers are perfect substitutes", "Same jobs at the same firm in the survey", "Imperfect substitutes, Table 9"],
         ["An E-9 worker is as productive as a Korean and costs $w$", "Survey: 87 to 96 percent after the first year", "86 and 74 percent, Table 8"],
         ["The extra cost of Korean manual workers is a resource cost", "Unfilled jobs, not higher pay (Facts 5 and 6)", "Treated as pay, Section 6.2"],
         ["One base cap schedule; no industry or regional uplifts", "The survey does not say which firms have them", "Caps 1.2 times the base, Table 9"],
         ["Permanent Pareto productivity with an AR(1) shock", "Size tail of the census", "Other tail, persistence, Table 8"],
         ["Entrants' AR(1) draw is shifted by $z_0$ standard deviations", "Share and size of young plants in the census", "$z_0 = 0$ without the age targets, Section 7.1"],
         ["Korean labor supply is fixed; wages clear one market", "Keeps the experiments about allocation", "Limitation, Section 8"],
         ["E-9 workers do not choose plants", "Workplace changes need approval", "Limitation, Section 8"]],
        "Assumptions.", ["l", "l", "l"], key="assume")
    A(f"""## B.2. The plant's choice set

A plant chooses $(h, \\ell)$ from a grid of 320 log-spaced values of $h$ from 0.25 to 20,000 (plus 0, 1, every cap step, and a
point just past it) and 200 log-spaced values of $\\ell$ from 0.05 to 15,000 (plus 0). For every $h$ we add the points where all
Korean workers $n = h + k$ are just past each cap step, or just under 300, with E-9 workers at the cap, so plants can sit exactly at
the steps. At each $(h, \\ell)$ the largest $m$ allowed is the solution to $m \\le q(h + \\ell - m)$, found by bisection because giving up
one E-9 worker adds one Korean worker, which can only raise the cap. It does not depend on prices and is computed once. An E-9
worker costs less than a Korean manual worker, so a plant that uses EPS uses the largest $m$ it is allowed, up to $\\ell$, and uses EPS at
all only if that saves more than $c_m$. A point can be optimal at some $s$ only if no cheaper point produces as much, and we search
only over those.

## B.3. Solution steps

1. Guess the variable that clears the E-9 market: $e$ today, $L$ for the equal limit, $A$ for a cap tilt, or $p$ for the permit price.
2. Guess the wage. Solve each plant's static problem, then iterate on the value function from $\\max(\\pi, 0)$ until the largest change
is below $10^{{-9}}$.
3. Find the wage at which expected entry value equals $c_e$, by Brent's method on $\\log w$ (tolerance $10^{{-9}}$).
4. Find the stationary measure by solving the linear system $\\mu = \\nu + (1 - \\delta) P' (\\text{{stay}} \\cdot \\mu)$ for one entrant, and set
$M_e$ so that Korean labor demand equals $N = 1$.
5. Compute E-9 use and find the clearing variable by Brent's method.

Productivity uses {24} log-spaced Pareto nodes up to the $1 - 10^{{-4}}$ quantile, each with its exact probability, and 11 Tauchen nodes
for $z$ over three standard deviations. Eligible and ineligible plants of each type are solved separately.

## B.4. Clearing the E-9 market
""")
    if PC and "base_2024" in PC:
        b, b9, bf = PC["base_2024"], PC["base_2019"], PC.get("base_fine")
        A(f"""Under today's rule and the equal limit a value of $e$ or $L$ uses exactly $M$ E-9 workers. Under the permit price, and
under some cap tilts, E-9 demand jumps: many grid plants share the same productivity and switch at the same price. At the clearing
price of {num(b['p'], 4)}, E-9 use is {pct(b['jump_low'], 1)} above $M$ if the indifferent plants use EPS and {pct(-b['jump_high'], 1)} below $M$
if they do not. In equilibrium they split so that E-9 use equals $M$. We compute both sides of the jump and mix them in the
proportion that does this. Aggregates are linear in the measure of plants and the wage is the same on both sides, so the mix is
exact.
{f"On the finer grid of Section 7.3 the jump is close to zero." if bf and abs(bf['jump_low']) < 1e-3 else ""}
""")
    else:
        A(TODO("price_clear.json"))

    # ------------------------------------------------------------------------------------------------ C. Baseline
    M24, M19 = B24["by_band"], B19["by_band"]
    g4 = B24["groups"]
    A(f"""# Appendix C. The Baseline Economy

This appendix describes today's economy before any experiment: who hires what, who uses EPS, and who is at the cap.

## C.1. Hiring by productivity

Figure A2 shows the hiring of manual-intensive plants. A small eligible plant does its little manual work
with Koreans. Above a threshold it uses EPS and fills all its manual work with E-9 workers until its cap binds; only then does it add Korean
manual workers. A plant without access does the manual work
with Koreans and hires a different mix. On the model's grid, the smallest eligible plant that uses EPS has {num(BL['eligible_manual']['smallest_user_core'], 1)}
core workers: below that the saving does not cover the fixed cost $c_m$.

{fig('../../paper/figA_policy.png', 'Figure A2. Hiring of manual-intensive plants by productivity, 2024 caps, with and without access to EPS.')}

## C.2. Who uses EPS

Light plants do almost no manual work and never use EPS, whether eligible or not. Among eligible manual-intensive plants, {pct(g4['manual_eligible']['user_rate'], 0)}
use EPS. The eligible share of entrants, {pct(B24['eligible_share_entrants'], 1)}, sets {pct(B24['users'], 1)} of all plants as users; {pct(B24['applicants'], 0)} of all
plants would use EPS today if they were eligible, so {pct(B24['allocation_rate'], 0)} of them have access. In the model the rest are the plants without access.
""")
    tab([["Plants", "Share of plants", "Share using EPS", "Average size", "Exit rate"]]
        + [[lab, pct(v["plants"], 1), pct(v["user_rate"], 0), num(v["size"], 1), pct(v["exit"], 1)] for lab, v in
           (("Light, eligible", g4["light_eligible"]), ("Light, not eligible", g4["light_not"]),
            ("Manual-intensive, eligible", g4["manual_eligible"]), ("Manual-intensive, not eligible", g4["manual_not"]))],
        "Plants by type and eligibility, 2024.")
    A(f"""## C.3. Who is at the cap

<<bands>> reports EPS use by number of Korean workers under the 2019 and 2024 caps. Under the 2024 caps no user with 50 or fewer
Korean workers is above 90 percent of its cap. Users with 51 to 100 Korean workers are at or near it, and every user with 101 to 300 is at it.
Plants with 101 to 300 Korean workers employ {pct(M24['101-300']['eps_workers'], 0)} of E-9 workers, so a binding cap affects few of them. In the 2019 economy the cap binds from fewer
workers, and {pct(B19['at_or_above_cap'], 0)} of users are at it, against {pct(B24['at_or_above_cap'], 1)} in 2024.
""")
    band = lambda m, k: (pct(m[k]["plants"], 1), pct(m[k]["user_rate"], 0), pct(m[k]["eps_workers"], 0),
                         pct(m[k]["cap_use_mean"], 0) if "cap_use_mean" in m[k] else "—",
                         pct(m[k]["cap_use_buckets"]["100%"], 0) if "cap_use_buckets" in m[k] else "—")
    tab([["Korean workers", "Plants", "Use EPS, 2024", "E-9 workers, 2024", "Mean cap use, 2024", "At cap, 2024", "Use EPS, 2019", "Mean cap use, 2019", "At cap, 2019"]]
        + [[k.replace("-", "–"), *band(M24, k), band(M19, k)[1], band(M19, k)[3], band(M19, k)[4]] for k in M24],
        "EPS use and caps by number of Korean workers in the model.", key="bands")

    # ------------------------------------------------------------------------------------------------ D. Calibration
    jac = (ID or {}).get("jacobian")
    A("""# Appendix D. Calibration and Identification

## D.1. Search

""")
    YA = J(E + "young_v11.json")["Y_z0_age"]
    A(f"""The calibration without the age targets ($z_0 = 0$, {len(CFG['free']) - 1} free parameters, ten targets) comes from a local random search with
8 candidates per round, for 40 rounds, and a Nelder–Mead refinement of 120 steps; its loss is {g['L0']:.3f}. Each candidate solves the economy twice,
under the 2024 and the 2019 rules. From those parameters, with $z_0$ free and the two age moments added, we ran the same kind of random search for
150 rounds and then until 15 rounds in a row at the smallest step brought no improvement. The loss on all {len(g['_tg'])} targets fell from
{YA['loss_start']:.3f} to {loss:.3f}.""")
    if BS:
        A(f"""
We then ran the baseline through the stopping rule of the refitted alternatives (Section 7.1, Appendix F), starting from the reported
parameters: at least 15 rounds in a row without improvement at a step of 0.015. The loss went from {BS['loss_start']:.4f} to {BS['loss']:.4f} and the
permit-price gain from {pct(price, 2, True)} to {pct(BS['price'], 2, True)} with the equal limit at {pct(BS['equal'], 3, True)}.
""")
    if MS and MS.get("starts"):
        lo, hi = min(s["loss"] for s in MS["starts"]), max(s["loss"] for s in MS["starts"])
        P0 = g["R0"]["params"]
        A(f"""
For the calibration without the age targets, as a check that the search did not stop at a local optimum, we drew {MS['draws']} random points over the parameter box ({MS['solved']} of them solve) and ran
the local search from the best {len(MS['starts'])}. <<multi>> lists them. The starts end at losses between {lo:.3f} and {hi:.3f}, against {g['L0']:.3f} for that
calibration, which is the best of the points we found. The other fits sit at different parameters and give permit-price gains from
{pct(min(x['price'] for x in MS['starts']), 2, True)} to {pct(max(x['price'] for x in MS['starts']), 2, True)}; the equal limit stays small in all of them. A search from more starting points might find a fit as good as ours with a different gain, which is why we read the gain as a range.
""")
        tab([["Start", "Loss at start", "Loss at end", "$\\lambda_B$", "$c_m$", "$\\psi$", "Permit price", "Equal limit"],
             ["Without the age targets", "", f"{g['L0']:.3f}", num(P0["lamB"]), num(P0["cm"]), num(P0["psi"]),
              pct(g["C0"]["price_vs_2024"]["net_Y"], 2, True), pct(g["C0"]["equal_vs_2024"]["net_Y"], 3, True)]]
            + [[s["tag"].replace("draw", "Random draw "), f"{s['start_loss']:.2f}", f"{s['loss']:.3f}", num(s["lamB"]), num(s["cm"]), num(s["psi"]),
                pct(s["price"], 2, True), pct(s["equal"], 3, True)] for s in MS["starts"]],
            "Multistart check of the calibration without the age targets: random starting points.", key="multi")
    else:
        A("\n" + TODO("multistart_check.json") + "\n")
    if jac:
        Gm, pn, tn_ = np.array(jac["G"]), jac["params"], jac["targets"]
        tab([["Target ↓ / Parameter →"] + [FREE_LAB[k].split(", ")[-1] for k in pn]]
            + [[TLAB[t]] + [num(Gm[i, j]) for j in range(len(pn))] for i, t in enumerate(tn_)],
            "Elasticity of each target with respect to each free parameter, at the calibrated point.", key="jac")
        A(f"""## D.2. What identifies the parameters

<<jac>> is the Jacobian of the targets: the percent change in each target from a 1 percent increase in each parameter, from central
differences. Rows differ enough to have full rank, but no parameter is tied to one target. Table 4 lists the target that responds
most to each parameter, which is a guide and not a one-to-one match. The column is based on a 2 percent step. For
$\\lambda_A$, $\\lambda_B$, and $c_{{f,B}}$ the target that responds most is a different one at some of the other step sizes we tried (1, 5, and 10
percent), and at 10 percent this is also true of $c_m$ and $\\psi$. The share of the cap used and E-9 workers per plant respond to every parameter with the same sign and similar size.
""")
    get = g["get"]
    gaps = [abs(get(B24 if t["caps"] == 2024 else B19, t["moment"]) / t["value"] - 1) for t in CFG["targets"] if t.get("weight", 0) > 0 and t.get("value")]
    _w = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve".split()
    n_in = _w[sum(x < 0.10 for x in gaps)] if sum(x < 0.10 for x in gaps) < len(gaps) else "All"
    A(f"""## D.3. Fit

{fig('fig_fit.png', 'Figure A3. Model divided by data, minus one, for every target.', '5.6in')}

{n_in} of the {len(gaps)} targets are within 10 percent of the data. The largest gaps are {g['GNAME'].get(g['TOP'][0])}
({pct(g['GAPS'][g['TOP'][0]], 0, True)}) and {g['GNAME'].get(g['TOP'][1])} ({pct(g['GAPS'][g['TOP'][1]], 0, True)}).
""")

    # ------------------------------------------------------------------------------------------------ E. More results
    cl = [("Today, 2024 caps", RUNS["today_2024"], "Eligible share $e$"), ("Today, 2019 caps", RUNS["today_2019"], "Eligible share $e$"),
          ("Permit price, 2024", RUNS["price"], "Price $p$"), ("Permit price, 2019", RUNS["price_2019"], "Price $p$"),
          ("Equal limit, 2024", RUNS["equal_2024"], "Limit $L$"), ("Equal limit, 2019", RUNS["equal_2019"], "Limit $L$")]
    A("""# Appendix E. Additional Results

## E.1. What clears the E-9 market
""")
    tab([["Economy", "Cleared by", "Value", "E-9 use ÷ $M$ − 1", "Wage", "Net output ÷ today"]]
        + [[n, v, f"{r['x']:.4f}", pct(r["eq_error"], 4), f"{r['w']:.4f}", pct(r["net_Y"] / RUNS['today_2019' if '2019' in n else 'today_2024']["net_Y"] - 1, 4, True)] for n, r, v in cl],
        "The variable that clears the E-9 market under each rule and cap schedule.")
    A(f"""The equal limit of {RUNS['equal_2024']['x']:.1f} E-9 workers under the 2024 rules is above what almost any plant would want: only the largest plants are near it. Net
output falls by {pct(abs(eq24), 3)}, which is close to the numerical accuracy of the grid, and the finer grid in Section 7.3 gives {pct(ID['grid'][1]['equal'], 4)}.

## E.2. Where the E-9 workers work
""")
    bh = lambda k: (RUNS[k]["by_h"][x] for x in ("2-5", "5-10", "10-30", "30-1e+09"))
    tab([["Core Korean workers", "2–4", "5–9", "10–29", "30 or more"]] + [[lab] + [pct(v, 0) for v in bh(k)] for lab, k in
        (("Share of E-9 workers, today", "today_2024"), ("Under the permit price", "price"), ("Under the equal limit", "equal_2024"))],
        "Distribution of E-9 workers by plant size.")
    A(f"""Plants with fewer than 5 core workers employ {pct(RUNS['today_2024']['by_h']['2-5'], 0)} of E-9 workers today and none under the price, and plants with 5 to 9 fall from
{pct(RUNS['today_2024']['by_h']['5-10'], 0)} to {pct(RUNS['price']['by_h']['5-10'], 0)}. Small eligible plants hire few E-9 workers each, and once they pay the price
their savings no longer cover the fixed cost of using EPS. The
number of plants rises by {pct(C['price_vs_2024']['firms'], 1)}.

## E.3. Cap tilts
""")
    Tl = C["tilt"]
    tab([["Tilt $S$", "Net output", "Korean households' consumption"]] + [[f"{float(s):g}".replace("-", "−"), pct(v["net_Y"], 3, True), pct(v["welfare_korean"], 3, True)] for s, v in Tl.items()],
        "Change from today under every cap tilt (cap $= A n^S$), same eligible plants and E-9 workforce.")
    A("""## E.4. Number of E-9 workers
""")
    qs = C["quota"]
    tab([["E-9 workforce"] + [f"× {q}" for q in qs], ["Net output vs. today"] + [pct(v["net_Y"], 2, True) for v in qs.values()],
         ["Korean households' consumption"] + [pct(v["welfare_korean"], 2, True) for v in qs.values()]],
        "Net output and Korean consumption against the size of the E-9 workforce, under today's rules.")
    bu = TR["base"]["bunching"]
    steps = ["5", "10", "30", "50", "100", "150", "200"]
    A("""## E.5. Bunching at the cap steps

<<bunch>> reports the share of plants in the one-worker bin just at each cap step, where a plant would move to get the higher cap. The
census shows no excess at any step in 2015 to 2024. It counts total workers while the law counts Korean workers, which blurs any
bunching, so this is weak evidence. In the model, no EPS user sits at the first four steps and few sit at the others, because few plants are near their cap.
The grid of productivity makes plant sizes take few values, so the share at the step is more informative than the usual ratio to the neighboring bins.
""")
    GL = [("Korean workers, EPS users", "korean_users"), ("Korean workers, all plants", "korean_all"), ("Total workers, EPS users", "total_users"), ("Total workers, all plants", "total_all")]
    GL = [x for x in GL if x[1] in bu]
    tab([["Count", *steps]] + [[lab] + [pct(bu[k][s]["share_of_group"], 2) for s in steps] for lab, k in GL], "Share of plants at each cap step in the model.", key="bunch")

    # ------------------------------------------------------------------------------------------------ F. Robustness
    n_better = sum(R30[k]["loss"] - v["loss"] > 5e-5 for k, v in RC.items()) if RC and R30 else 0
    # A check counts as settled when recal_v10.json says so, or when the continued search (after the first "ALL DONE"
    # of the 30-round pass in recal_v10.log) has logged its DONE line.
    _SET = {k for k, v in (RC or {}).items() if v.get("settled")}
    if os.path.exists(E + "recal_v10.log"):
        _lg = open(E + "recal_v10.log").read().split("ALL DONE", 1)
        _SET |= {k for k in (RC or {}) if len(_lg) > 1 and f"[{k}] DONE" in _lg[1]}
    ALL_SET = bool(RC) and _SET >= set(RC)
    A(f"""# Appendix F. Robustness Details

## F.1. How the refits were run

Each alternative is refit from the baseline parameters by the local search of Appendix D. The search first ran for 30 rounds per
check. We then continued each check from its 30-round solution until 15 consecutive rounds at the smallest step brought no
improvement, or 200 rounds. """ + (f"""<<refits>> shows the loss at both points and the results at the settled parameters. {n_better} of the
{len(RC or {})} checks improved after the first 30 rounds.""" if ALL_SET else f"""In this draft the continued search had finished for {len(_SET)} of the {len(RC or {})} checks,
so <<refits>> shows the loss and the results after 30 rounds.""") + """ Small changes in the loss can move the permit-price gain by a tenth of a point or
more, so the gain is less precise than the fit, and we read it as a range. The equal limit moves little.
""")
    if RC and R30 and not ALL_SET:
        rows = [["Alternative", "Loss, 30 rounds", "Permit price", "Equal limit"],
                ["Baseline", f"{loss:.3f}", pct(price, 2, True), pct(eq24, 3, True)]]
        for k in RC:
            v = R30[k]
            rows.append([REC_LAB.get(k, k), f"{v['loss']:.3f}", pct(v["price"], 2, True), pct(v["equal"], 3, True)])
        tab(rows, "Robustness with refitting: fit and results after 30 rounds of the search.", key="refits")
    elif RC and R30:
        rows = [["Alternative", "Loss, 30 rounds", "Loss, settled", "Permit price", "Equal limit"],
                ["Baseline", f"{loss:.3f}", f"{loss:.3f}", pct(price, 2, True), pct(eq24, 3, True)]]
        for k, v in RC.items():
            rows.append([REC_LAB.get(k, k), f"{R30[k]['loss']:.3f}", f"{v['loss']:.3f}", pct(v["price"], 2, True), pct(v["equal"], 3, True)])
        tab(rows, "Robustness with refitting: fit after 30 rounds and after the search settled, and results at the settled parameters.", key="refits")
    A(f"""{fig('fig_robust.png', 'Figure A4. Permit-price gain and equal-limit change under every robustness check.', '6.3in')}

## F.2. Refitted parameters
""")
    if RC:
        fr = CFG["free"]
        tab([["Alternative"] + [FREE_LAB[k].split(", ")[-1] for k in fr], ["Baseline"] + [num(P[k], 2 if P[k] >= 1 else 3) for k in fr]]
            + [[REC_LAB.get(k, k)] + [num(v["params"][p], 2 if v["params"][p] >= 1 else 3) for p in fr] for k, v in RC.items()],
            "Free parameters in each refitted alternative.")
    A("""## F.3. Model assumptions at the baseline parameters

<<more>> extends Table 9 with the cases that are not in the main text. These change one assumption and keep the other parameters, so several fit badly.
""")
    BL_A = [("A1_redraw_1yr", "Eligibility redrawn every year"), ("A2_productivity_mid", "E-9 workers 86% as productive, full cost"),
            ("A2_productivity_low", "E-9 workers 74% as productive, full cost"), ("A4_caps_x0.25", "Caps × 0.25"), ("S_psi_x0.8", "Premium level × 0.8"),
            ("S_psi_x1.2", "Premium level × 1.2")]
    tab([["Assumption", "Fit loss", "Permit price", "Equal limit", "Users at 2024 cap"]]
        + [[lab, f"{TR[k]['loss']:.3f}", pct(TR[k]["price"], 2, True), pct(TR[k]["equal"], 3, True), pct(TR[k]["at_cap_2024"], 1)] for k, lab in BL_A if k in TR and "price" in TR[k]],
        "Other model checks, other parameters at baseline.", key="more")

    # ------------------------------------------------------------------------------------------------ G. Untargeted
    sz = SB["by_total_workers"]
    ms = RUNS["hist_2019"]["size"]
    A(f"""# Appendix G. Checks Against Data We Did Not Target

## G.1. Who uses EPS, by size
""")
    tab([["Total workers", "0–9", "10–19", "20–49", "50–99", "100–199", "200–299"],
         ["Share of EPS firms, survey"] + [pct(sz[k]["share_of_firms"], 0) for k in ("0-10", "10-20", "20-50", "50-100", "100-200", "200-300")],
         ["Share of EPS users, model"] + [pct(ms[k]["share_of_users"], 0) for k in ("0-10", "10-20", "20-50", "50-100", "100-200", "200-300")],
         ["E-9 share of workers, survey"] + [pct(sz[k]["eps_share"], 0) for k in ("0-10", "10-20", "20-50", "50-100", "100-200", "200-300")],
         ["E-9 share of workers, model"] + [pct(ms[k]["eps_share"], 0) for k in ("0-10", "10-20", "20-50", "50-100", "100-200", "200-300")]],
        "EPS firms by size and the E-9 share of their workforce: survey 2019 and model under the 2019 caps.")
    A(f"""The model has more EPS users below 10 workers than the survey ({pct(ms['0-10']['share_of_users'], 0)} against {pct(sz['0-10']['share_of_firms'], 0)}) and gives small EPS firms
a lower E-9 share of workers ({pct(ms['0-10']['eps_share'], 0)} against {pct(sz['0-10']['eps_share'], 0)}). It gets the decline of the E-9 share with size.

{fig('fig_size.png', 'Figure A5. EPS users by firm size and E-9 share of their workforce: survey and model.')}

## G.2. Other untargeted checks

<<untarg>> lists the remaining checks. The change in E-9 workers per plant between 2019 and 2024 has both ends targeted; we show it because the model reaches both with one plant distribution.
""")
    PERm = lambda d: d["eps_per_user"]
    tab([["Check", "Data", "Model"],
         ["Plants using EPS, 2019", pct(TG["users_2019"]["value"], 1), pct(B19["users"], 1)],
         ["E-9 workers per plant, change 2019 to 2024", pct(MIN["e9_workers_mfg"]["2024"] / MIN["e9_workplaces_mfg"]["2024"] / (MIN["e9_workers_mfg"]["2019"] / MIN["e9_workplaces_mfg"]["2019"]) - 1, 0, True),
          pct(PERm(B24) / PERm(B19) - 1, 0, True)],
         ["EPS users at the 2019 cap", pct(H["at_or_above_cap"], 0) + " (at or above)", pct(B19["at_or_above_cap"], 0)],
         ["Median use of the 2019 cap", pct(H["median"], 0), pct(RUNS["hist_2019"]["median"], 0)],
         ["Closure response to losing E-9 workers (slope on exposure, Lee, Peri, and Yang 2026)", "0.152", num(B19["slope_lpy"], 3)]],
        "Untargeted checks.", ["l", "r", "r"], key="untarg")
    A("""The closure slope is the model's clearest failure. In Lee, Peri, and Yang, firms more exposed to the stop in inflows closed more often. In the
model EPS users rarely close: an EPS user exits only with probability $\\delta$ and its value is far from the exit margin, so losing E-9 workers does not push it to exit. We treat this as a limitation
(Section 8). It means that the model says nothing about closures, and that it likely understates how much a loss of access costs.
""")
    text = "\n".join(out)
    for k, v in ref.items():
        text = text.replace(f"<<{k}>>", f"Table A{v}")
    for k in ("refits", "multi"):                          # tables whose run has not finished yet
        text = text.replace(f"<<{k}>>", "**[table pending]**")
    assert "<<" not in text, text[text.index("<<"):][:40]
    return text
