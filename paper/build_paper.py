"""Final paper (due December 15, 2026): writes paper/EPS_paper.md from the model results and data files, then converts
it to Word (paper/EPS_paper.docx) with pandoc, so equations are native Word equations. Every number is read from a file.

  python3 build_paper.py
Inputs: hopenhayn_project/eps_model/{results_v9,targets_v9,tests_v9,recal_v10,ident_v10}.json, the Ministry reply
(data_requests/), survey aggregates (bunching/, eps_model/baseline/). Figures are the Dec 8 deck figures.
Sections whose run has not finished yet print a bracketed placeholder instead of numbers.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
E = os.path.join(ROOT, "hopenhayn_project/eps_model")
FIG = os.path.join(ROOT, "presentations/dec8")
J = lambda *p: json.load(open(os.path.join(ROOT, *p)))
opt = lambda *p: J(*p) if os.path.exists(os.path.join(ROOT, *p)) else None

R = J("hopenhayn_project/eps_model/results_v9.json")
CFG = J("hopenhayn_project/eps_model/targets_v9.json")
MIN = J("data_requests/ministry_response_2026-11-30.json")
PE = J("bunching/premium_evidence.json")
H = J("bunching/cap_use_hist.json")
SB = J("hopenhayn_project/eps_model/baseline/survey_binding.json")
TD = {d["title"].split(".")[0]: d for d in J("hopenhayn_project/eps_model/tests_data.json")["items"]}
TR = (opt("hopenhayn_project/eps_model/tests_v9.json") or {}).get("runs", {})
RC = opt("hopenhayn_project/eps_model/recal_v10.json")
ID = opt("hopenhayn_project/eps_model/ident_v10.json")
FF = J("presentations/dec8/figs_v9_facts.json")
REG = J("data_requests/ministry_annex2_regions.json")

P, C, RUNS = R["params"], R["changes"], R["runs"]
B24, B19 = R["moments_2024"], R["moments_2019"]
TG = {t["name"]: t for t in CFG["targets"]}
EXT = CFG["external"]
price, eq24, eq19, q125 = C["price_vs_2024"], C["equal_vs_2024"], C["equal_vs_2019"], C["quota"]["1.25"]
TILT = {float(k): v["net_Y"] for k, v in C["tilt"].items()}
S_best = max(TILT, key=TILT.get)
WK, WP = MIN["e9_workers_mfg"], MIN["e9_workplaces_mfg"]
PER = lambda y: WK[y] / WP[y]
QF = lambda y: MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y]
GRANT = lambda y: MIN["new_permits_all"]["issued"][y] / MIN["new_permits_all"]["applied"][y]
pe = PE["by_korean_workers"]
TODO = lambda what: f"**[To be filled from {what} when the run finishes.]**"


def pct(x, d=1, sign=False):
    v = round(100 * x, d) + 0.0
    s = f"{v:{'+' if sign else ''}.{d}f}%"
    return s.replace("-", "−")


def get(d, key):
    for k in key.split("."):
        d = d[k]
    return d


def table(rows, align=None):
    head, body = rows[0], rows[1:]
    al = align or ["l"] + ["r"] * (len(head) - 1)
    # dash counts set pandoc's relative column widths: proportional to the longest cell, so short columns stay narrow
    w = [max(len(re.sub(r"[*$\\{}]", "", str(r[j]))) for r in rows) for j in range(len(head))]
    w = [min(max(x, 10), 40) for x in w]
    sep = ["|:" + "-" * x if a == "l" else "|" + "-" * x + ":" for a, x in zip(al, w)]
    out = ["| " + " | ".join(head) + " |", "".join(sep) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in body]
    return "\n".join(out)


def fig(name, caption, width="6.3in"):
    fid = "fig" + re.match(r"Figure (A?\d+)\.", caption).group(1)
    return f"![{caption}]({os.path.join(FIG, name)}){{#{fid} width={width}}}"


def house_style(text):
    """Conventions of AEA journals, as in Asturias, Hur, Kehoe, and Ruhl (2023): "percent" spelled out in the text
    (the % sign stays in table cells), subsection numbers followed by a period, table captions as "Table N:" with the
    source moved into a note under the table."""
    out, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        h = re.match(r"^(##+) (\d+\.\d+) (.*)$", line)
        if h:
            out.append(f"{h.group(1)} {h.group(2)}. {h.group(3)}"); i += 1; continue
        if re.match(r"^: Table A?\d+\.", line):
            block = [line]
            while i + 1 < len(lines) and lines[i + 1].strip():
                i += 1; block.append(lines[i])
            cap = re.sub(r"^: Table (A?\d+)\.", r": Table \1:", " ".join(block))
            cap, _, src = cap.partition(" Source: ")
            out.append(_prose(cap))
            if src:
                out += ["", '::: {custom-style="Table Note"}', "Source: " + _prose(src), ":::"]
            i += 1; continue
        out.append(line if line.startswith("|") else _prose(line))
        i += 1
    return "\n".join(out)


def _prose(line):
    return re.sub(r"(\d)\s?%", r"\1 percent", line)


def crossref(text):
    """Headings get ids (#sec7, #sec7-3); every "Section N", "Figure N" and "Table N" in the text links to its target."""
    out = []
    for line in text.split("\n"):
        h = re.match(r"^(#{1,3}) (\d+)(?:\.(\d+))?\.? (.+)$", line)
        if h:
            out.append(f"{line} {{#sec{h.group(2)}{'-' + h.group(3) if h.group(3) else ''}}}")
            continue
        if line == "# References":
            out.append(line + " {#references}")
            continue
        ap = re.match(r"^# Appendix ([A-G])\. |^## ([A-G])\.(\d+)\. ", line)
        if ap:
            out.append(line + (f" {{#app{ap.group(1)}}}" if ap.group(1) else f" {{#app{ap.group(2)}-{ap.group(3)}}}"))
            continue
        if not line.startswith(("#", "title:", "author:", "date:")):
            line = re.sub(r"(?<![\[#])\bSection (\d+)(?:\.(\d+))?",
                          lambda m: f"[{m.group(0)}](#sec{m.group(1)}{'-' + m.group(2) if m.group(2) else ''})", line)
            line = re.sub(r"(?<![\[#])\bAppendix ([A-G])(?:\.(\d+))?\b",
                          lambda m: f"[{m.group(0)}](#app{m.group(1)}{'-' + m.group(2) if m.group(2) else ''})", line)
            line = re.sub(r"(?<!!\[)(?<![\[#])\bFigure (A?\d+)\b", lambda m: f"[{m.group(0)}](#fig{m.group(1)})", line)
            line = re.sub(r"(?<!: )(?<![\[#])\bTable (A?\d+)\b", lambda m: f"[{m.group(0)}](#tbl{m.group(1)})", line)
        out.append(line)
    return "\n".join(out)


# ------------------------------------------------------------------------------------------------ numbers
e24, e19 = R["e_2024"], R["e_2019"]
p_price, w_price = RUNS["price"]["x"], RUNS["price"]["w"]
L24 = RUNS["equal_2024"]["x"]
manual_ratio = P["lamB"] ** (1 / (1 - P["rho"]))
prem = lambda h: 1 + P["psi"] * (1 + h) ** -P["xi"]
ok = [v for v in TR.values() if v and "error" not in v and "price" in v and v.get("price") == v.get("price")]
pr_lo = min([v["price"] for v in ok], default=float("nan"))
pr_hi = max([v["price"] for v in ok], default=float("nan"))
cap_use_m = B19.get("cap_use_mean", float("nan"))
age_m = B24.get("share_age_0_4")

# ------------------------------------------------------------------------------------------------ text
md = []
A = md.append

A(f"""---
title: "Who Should Get Korea's Guest Workers? Plant Size, Access, and Output under the Employment Permit System^[We thank Professor Sewon Hur (Yonsei University GSIS) for his guidance and comments throughout the project, our peers in Topics in Macroeconomics for their feedback and active engagement with the paper, the Ministry of Employment and Labor for its reply to our disclosure request (November 30, 2026), and Statistics Korea's MDIS for access to the 2024 business census. We used Claude, an AI assistant by Anthropic, to help write and run the code for the regressions and the model calibration, and in drafting the text; all modeling choices, results, and remaining errors are our own.]"
author: "Sara Ambre Chekroune, Yitang Donny Chen, Mireu Kim, Julian Henry Raymundo, and Zachary Benjamin Yoo"
date: "December 15, 2026"
abstract: |
  Korea's Employment Permit System (EPS) lets an eligible manufacturer employ foreign workers only up to
  a cap that rises with its number of Korean workers, a size-dependent rule of the kind that can distort
  which plants operate and how large they grow. Using the 2024 business census, a survey of EPS firms,
  and new administrative data, we find that most EPS firms are far below their cap and that a 2023
  reform that more than doubled the caps barely changed foreign employment per workplace. We build a
  Hopenhayn (1992) model with the EPS rules and calibrate it to these facts. Removing the link between
  the cap and plant size changes net output by {pct(eq24['net_Y'], 2)}; giving access to any plant willing to pay a
  permit price, with the same number of foreign workers, raises it by {pct(price['net_Y'], 2)}. Who can use the
  EPS matters far more than how the cap depends on size.

  *Keywords:* guest workers, Employment Permit System, size-dependent policies, misallocation, firm dynamics

  *JEL codes:* D24, F22, J61, L25
---
""")

A(f"""# 1. Introduction

Korea's manufacturers, especially small ones, have trouble hiring Korean workers for manual jobs. Since
2004 the Employment Permit System (EPS) has filled part of that gap with foreign workers on E-9 visas. At the
end of 2024, {WK['2024']:,} E-9 workers were employed in manufacturing, {pct(CFG['quota']['eps_share_of_workers'], 1)}
of all manufacturing workers. Access to these workers is rationed in two ways. A plant must be eligible to
use EPS at all, and an eligible plant may employ E-9 workers only up to a legal cap that depends on its
number of insured Korean workers. A plant with 5 Korean workers may employ up to 15 E-9 workers; a plant
with 200 may employ only 50.

Rules that tie a policy to firm size are a classic source of misallocation (Guner, Ventura, and Xu 2008;
Garicano, Lelarge, and Van Reenen 2016). A size-linked cap could keep unproductive small plants alive and
hold productive plants back. This paper asks two questions. Does tying EPS workers to plant size distort
which plants operate and how large they grow? And with the same number of foreign workers, how much would
output change if they were allocated differently?

The first contribution of this paper is empirical. We combine the 2024 business census of all
{509467:,} manufacturing plants, the KDI–World Bank survey of 772 EPS firms (Dong, Lee, and Yang 2024), and
administrative tables we obtained from the Ministry of Employment and Labor through a disclosure request.
Three facts stand out. First, most EPS firms are far below their legal cap: the median firm uses
{pct(H['median'], 0)} of it, and only {pct(H['at_or_above_cap'], 0)} are at or above it. Second, when the
caps for plants with up to 50 Korean workers rose 2.2 to 3 times in September 2023, E-9 workers per
manufacturing workplace rose only from {PER('2019'):.2f} in 2019 to {PER('2024'):.2f} in 2024. Third, the
manufacturing quota was used in full until 2019 but only {pct(QF('2024'), 0)} of it in 2024 and
{pct(QF('2025'), 0)} in 2025. The cap is rarely what limits a plant; access is.

Our second contribution is quantitative. We build a model of plant dynamics based on Hopenhayn (1992) with
two plant types, a Pareto productivity tail, a cost of hiring Korean manual workers that falls with plant
size, and the EPS rules: random eligibility and the legal cap. We calibrate the model to the census, the
survey, Lee, Peri, and Yang (2026), and the Ministry data, and we use it to compare steady states that hold
the number of Korean and foreign workers fixed and change only the allocation rule.

Removing the link between the cap and plant size, by giving every eligible plant the same limit, changes
net output by {pct(eq24['net_Y'], 2)}. Reshaping the cap schedule in either direction moves net output by at
most {pct(max(abs(v) for v in TILT.values()), 2)}. In contrast, letting any plant hire E-9 workers at a
market-clearing permit price raises net output by {pct(price['net_Y'], 2)} and Korean households'
consumption by {pct(price['welfare_korean'], 2)}. Workers move from large plants, which find Korean workers
easily, to mid-sized plants, where Korean manual workers are scarcest. For comparison, 25 percent more
E-9 workers under today's rules would raise net output by {pct(q125['net_Y'], 1)}, but only if more plants
could use them, since the quota is no longer full.

The size of the access gain rests on two inputs: the extra cost of hiring Korean manual workers, which we
treat as a real cost because small plants report unfilled jobs rather than higher pay, and the productivity
of E-9 workers relative to Koreans. The finding that the size link barely matters holds in every
alternative we consider; the size of the access gain should be read as a range{f", from {pct(min(v['price'] for v in RC.values()), 2)} to {pct(max(v['price'] for v in RC.values()), 2)} across our refitted alternatives" if RC else ""}.

Our work is closest to Lee, Peri, and Yang (2026), who use the 2020–21 stop in E-9 inflows to show that
firms more reliant on EPS workers were more likely to exit, and to Dong, Lee, and Yang (2024), who find that
more E-9 workers at a firm do not lower the wages of its Korean workers. We take their evidence as inputs
and ask a general equilibrium question their designs cannot answer: what a different allocation of the
same workers would do. Our model builds on the firm dynamics literature (Hopenhayn 1992; Hopenhayn and
Rogerson 1993; Asturias, Hur, Kehoe, and Ruhl 2023) and on studies of size-dependent policies and
misallocation (Restuccia and Rogerson 2008; Hsieh and Klenow 2009; Guner, Ventura, and Xu 2008; Garicano,
Lelarge, and Van Reenen 2016). Relative to the macroeconomic literature on immigration (for example,
Cheremukhin et al. 2025), we study how foreign workers are allocated across plants rather than how many
arrive.

Section 2 describes the EPS. Section 3 presents the data and the facts. Section 4 lays out the model, and
Section 5 its calibration. Section 6 reports the experiments, Section 7 the robustness checks, and Section 8
discusses policy implications and limitations. Section 9 concludes.
""")

A(f"""# 2. The Employment Permit System

The EPS admits low-skilled foreign workers on E-9 visas for fixed-term contracts. The government sets a
yearly quota by sector. Plants apply for permits, applications are ranked by a points system, and workers
are matched to their first employer; they may change workplaces only with approval
({MIN['workplace_changes_approved_all']['2024']:,} changes were approved in 2024). To apply, a plant must
first try to recruit Korean workers, and only plants below a size threshold (fewer than 300 workers in
manufacturing, or small capital) are eligible.

An eligible plant may employ E-9 workers only up to a cap that depends on its number of insured Korean
workers $n$. Table 1 shows the base schedules. Until September 2022 the cap rose in steps from 5 to 30 for
eligible plants; since September 2023 a plant with up to 10 Korean workers may employ $n + 10$, a plant
with 11 to 50 may employ $\\min(30, 2n)$, and the cap rises to 60 for the largest eligible plants. Caps are
20 percent higher in listed industries and outside the capital area, and the two uplifts stack. The cap
favors small plants: it allows 3 E-9 workers per Korean worker at a plant with 5 Korean workers, and 1 per
4 at a plant with 200.

{table([["Insured Korean workers", "1–5", "6–10", "11–30", "31–50", "51–100", "101–150", "151–200", "201–299"],
        ["Until Sept. 2022", "5", "7", "10", "12", "15", "20", "25", "30"],
        ["From Sept. 2023", "n + 10", "n + 10", "min(30, 2n)", "30", "35", "40", "50", "60"]])}

: Table 1. Base caps on E-9 workers by insured Korean workers. Source: Ministry of Employment and Labor,
reply to our disclosure request (November 30, 2026), annex 1. Between September 2022 and September 2023 an
intermediate schedule applied.

E-9 workers are concentrated around Seoul and in the industrial southeast (Figure A1 shows
workplaces with E-9 workers by region): Gyeonggi Province alone had {REG['workplaces']['경기']['2025']:,} of the
{REG['workplaces_total']['2025']:,} such workplaces across all industries at the end of 2025.
""")

A(f"""# 3. Data and Facts

We use five sources. The **2024 business census** (MDIS) covers all {509467:,} manufacturing plants and
gives the size distribution; masked headcounts are imputed within their reported bands. The **KDI–World
Bank EPS survey** of 2019 covers 772 manufacturers that use EPS and reports E-9 and Korean employment,
hiring difficulties, wages, and costs (Dong, Lee, and Yang 2024). **Lee, Peri, and Yang (2026)** report
the size and E-9 share of 761 EPS firms in 2020. **Statistics Korea's business demography** gives the exit
rate of manufacturing enterprises. Finally, the **Ministry of Employment and Labor** provided, in reply to
our disclosure request, yearly E-9 workplaces and workers by industry from 2015 to 2025, the manufacturing
quota, applications and permits issued, the cap schedules, and regional tables. The Ministry does not hold
E-9 data by plant size, cap use, or exits by EPS status, so the survey remains our only source on cap use.
Survey and census microdata are used under their access rules; we report only aggregates.

**Fact 1. Few plants use EPS, mostly small ones, and they rely on it heavily.** {pct(TG['users']['value'], 1)} of
manufacturing plants employed E-9 workers at the end of 2024 ({WP['2024']:,} workplaces). In the survey,
{pct(SB['by_total_workers']['0-10']['share_of_firms'], 0)} of EPS firms have fewer than 10 workers, and E-9 workers
make up {pct(SB['by_total_workers']['0-10']['eps_share'], 0)} of their workforce, against
{pct(SB['by_total_workers']['200-300']['eps_share'], 0)} at firms with 200 to 299 workers.

**Fact 2. Most EPS firms are below their legal cap.** In the survey the median EPS firm uses
{pct(H['median'], 0)} of its 2019 cap and the mean is {pct(H['mean'], 1)}; {pct(H['at_or_above_cap'], 0)} are at
or above it (Figure 1). Most of those above it are legal: {pct(TD['D8']['numbers']['over_within_1_44'], 0)}
lie within the industry and regional uplifts. Yet {pct(SB['all']['want_more'], 0)} of firms say they would
hire more E-9 workers if they could, and firms below half their cap want more almost as often
({pct(SB['by_cap_use']['under_half']['want_more'], 0)}) as firms at or above it
({pct(SB['by_cap_use']['at_or_above']['want_more'], 0)}). Something other than the cap limits most firms.

**Fact 3. When caps more than doubled in 2023, EPS firms barely grew their E-9 workforce.** Figure 2 plots
the cap for plants with 1 to 50 Korean workers against E-9 workers per manufacturing workplace. The caps
rose 2.2 to 3 times; E-9 workers per workplace rose from {PER('2019'):.2f} in 2019 to {PER('2024'):.2f} in
2024 ({pct(PER('2024') / PER('2019') - 1, 0, True)}). Permits last about three years, so the stock adjusts
slowly, but a cap that bound for most firms would have produced a much larger response.

**Fact 4. Access was rationed in 2019; in 2024 and 2025 the quota was not filled.** Permits issued in
manufacturing equaled the quota from 2015 to 2019 ({pct(QF('2015'), 0)} to {pct(QF('2018'), 0)}). In 2024 and
2025 only {pct(QF('2024'), 0)} and {pct(QF('2025'), 0)} of the quota was used, and about {pct(GRANT('2024'), 0)}
of applications across sectors were granted (Figure 3). What limits EPS use today is who can and does
apply.

**Fact 5. The smaller the plant, the harder it is to hire Korean manual workers.** Among survey firms that
tried to hire Koreans, {pct(PE['share_with_difficulty'], 0)} had difficulty, and {pct(PE['reason_no_applicants'], 0)}
of those named the lack of applicants as the main reason, against {pct(PE['reason_labor_cost'], 0)} who named
labor costs. Firms with 1 to 5 Korean workers left {pct(pe['1-5']['unfilled_manual_aggregate'], 0)} of their
planned Korean manual hires unfilled; firms with more than 50 left {pct(pe['51-plus']['unfilled_manual_aggregate'], 0)}.
Core jobs (managers, professionals, clerical staff) are much easier to fill at every size.

**Fact 6. Small plants do not pay Koreans more.** The median ratio of the Korean to the E-9 monthly wage is
{pe['1-5']['wage_ratio_korean_to_eps_median']:.2f} at firms with 1 to 5 Korean workers and
{pe['51-plus']['wage_ratio_korean_to_eps_median']:.2f} at firms with more than 50. The difficulty of hiring
Koreans at small plants shows up as empty jobs, recruiting effort, and lost output, not as higher pay.

{fig('fig_capuse.png', 'Figure 1. Share of the 2019 legal cap used by EPS firms: survey (772 firms) and the model.')}

{fig('fig_cap_rise.png', 'Figure 2. Legal caps for plants with 1–50 Korean workers against E-9 workers per manufacturing workplace, index 2019 = 100. Source: Ministry reply (November 30, 2026).')}

{fig('fig_quota_fill.png', 'Figure 3. Manufacturing quota and new permits issued, 2015–2025 (thousands). Labels: issued ÷ quota. Source: Ministry reply.')}
""")

A(f"""# 4. Model

Time is discrete and annual, and we study stationary equilibria. There is one good. Korean labor $N$ is
supplied inelastically at wage $w$, and the stock of E-9 workers $M$ is fixed by policy.

## 4.1 Plants

A plant draws three permanent characteristics at entry, independently: a type $t$, light ($A$) or
manual-intensive ($B$), with $\\Pr(B) = \\pi_B$; a permanent productivity level $x$ drawn from a Pareto
distribution with tail $\\gamma$; and EPS eligibility $\\iota \\in \\{{0, 1\\}}$ with $\\Pr(\\iota = 1) = e$.
Productivity is $s = x z$, where

$$\\log z' = \\rho_s \\log z + \\sigma_s \\varepsilon', \\qquad \\varepsilon' \\sim N(0, 1),$$

and entrants draw $z$ from its stationary distribution. A plant combines core Korean workers $h$ with manual
work $\\ell$:

$$y = s\\,\\big(h^{{\\rho}} + \\lambda_t\\,\\ell^{{\\rho}}\\big)^{{\\alpha/\\rho}}, \\qquad \\ell = k + m,$$

where manual work is done by Korean manual workers $k$ or E-9 workers $m$, one for one, and $\\alpha < 1$. A
core worker costs $w$. A Korean manual worker costs

$$w\\,\\big(1 + \\psi\\,(1 + h)^{{-\\xi}}\\big),$$

where the second term captures the difficulty of filling manual jobs with Koreans at small plants (Facts 5
and 6). It is a resource cost: unfilled positions, recruiting effort, and lost output. An E-9 worker costs
$w$, and using any E-9 workers costs a fixed $c_m$ per year (management time, the housing obligation, and
paperwork). Operating costs a fixed $c_{{f,t}}$ per year.

## 4.2 EPS rules

A plant with $\\iota = 0$ cannot hire E-9 workers. A plant with $\\iota = 1$ may hire

$$0 \\le m \\le q(h + k) \\qquad \\text{{if }} h \\ge 1 \\text{{ and }} h + k < 300,$$

where $q$ is the legal cap of Table 1, counted on all insured Korean workers. Eligibility is random and
stands in for everything that decides which plants can and do use EPS: eligibility rules, the recruitment
requirement, the points ranking, and, in 2019, the rationed quota. The eligible share $e$ is an equilibrium
object that adjusts so that total E-9 employment equals $M$.

## 4.3 The plant's problem

For type $t$, eligibility $\\iota$, and productivity $s$, static profit is

$$\\pi_{{t,\\iota}}(s) = \\max_{{h, k, m}}\\; s\\,f_t(h, k + m) - w h - w\\big(1 + \\psi (1 + h)^{{-\\xi}}\\big) k - w m - c_m \\mathbb{{1}}[m > 0] - c_{{f,t}}$$

subject to the EPS rule. Because an E-9 worker is cheaper than a Korean manual worker, an eligible plant that
uses EPS fills its manual work with E-9 workers up to its cap. Each year a plant exits exogenously with
probability $\\delta$; survivors decide whether to stay, subject to a logit taste shock with scale
$\\sigma_\\varepsilon$. With $C_{{t,\\iota}}(s) = \\beta (1 - \\delta)\\, \\mathbb{{E}}[V_{{t,\\iota}}(s') \\mid s]$,

$$V_{{t,\\iota}}(s) = \\pi_{{t,\\iota}}(s) + \\sigma_\\varepsilon \\log\\big(1 + e^{{C_{{t,\\iota}}(s)/\\sigma_\\varepsilon}}\\big), \\qquad \\Pr(\\text{{stay}} \\mid s) = \\frac{{1}}{{1 + e^{{-C_{{t,\\iota}}(s)/\\sigma_\\varepsilon}}}}.$$

New plants pay $c_e$ and enter until

$$\\sum_t \\Pr(t)\\Big[e \\int V_{{t,1}}\\, d\\nu + (1 - e) \\int V_{{t,0}}\\, d\\nu\\Big] = c_e,$$

where $\\nu$ is the entrants' distribution of $s$.

## 4.4 Equilibrium and output

For each $(t, \\iota)$ the measure of plants satisfies

$$\\mu_{{t,\\iota}}(s') = M_e \\Pr(t) \\Pr(\\iota)\\, \\nu(s') + (1 - \\delta) \\sum_s \\Pr(\\text{{stay}} \\mid s)\\, P(s' \\mid s)\\, \\mu_{{t,\\iota}}(s),$$

where $M_e$ is the mass of entrants. A stationary equilibrium is a wage $w$, an eligible share $e$, an entry
mass $M_e$, policies, and measures such that plants solve their problem, free entry holds, the Korean labor
market clears, $\\sum_{{t,\\iota}} \\int (h + k)\\, d\\mu_{{t,\\iota}} = N$, and the E-9 workforce is used,
$\\sum_{{t,\\iota}} \\int m \\, d\\mu_{{t,\\iota}} = M$. Our measure of output nets out the resources the economy
uses up:

$$Y^{{net}} = \\int y\\, d\\mu - \\int \\big[w \\psi (1 + h)^{{-\\xi}} k + c_m \\mathbb{{1}}[m > 0]\\big]\\, d\\mu - \\sum_t c_{{f,t}}\\, \\mu_t - c_e M_e.$$

Wages are transfers to households and are not subtracted. Korean households' consumption equals net output
less the wages paid to E-9 workers. E-9 workers are outside the model's welfare calculation.

## 4.5 Experiments

Each experiment holds $N$ and $M$ fixed and compares steady states (Table 2). The **equal limit** keeps the
same eligible plants and replaces the size-based cap with one limit $L$ for all; it removes only the link
to size. The **cap tilt** replaces the schedule with $A\\,n^{{S}}$ for a range of tilts $S$, keeping the same
eligible plants; today's schedule is close to $S = {FF['tilt_today_S']:.2f}$. The **permit price** lets any
plant with $h \\ge 1$ hire E-9 workers at cost $w + p$, with the permit revenue $pM$ returned to
households. Finally, we vary $M$ under today's rules.

{table([["", "Who may hire E-9 workers", "How many", "Clears the E-9 market"],
        ["Today", "Eligible plants (share $e$)", "Up to $q(h + k)$", "$e$"],
        ["Equal limit", "The same eligible plants", "Up to $L$, same for all", "$L$"],
        ["Cap tilt", "The same eligible plants", "Up to $A\\,n^S$", "$A$"],
        ["Permit price", "Any plant", "Any number, at $w + p$", "$p$"]], ["l", "l", "l", "l"])}

: Table 2. Allocation experiments.

We solve the model by value iteration on a grid of {320} points for core workers and {201} for manual work,
with extra points just past every cap step so plants can bunch at the steps. Productivity uses 24 Pareto
nodes for $x$ and 11 Tauchen nodes for $z$. The wage solves free entry and the eligible share (or $p$, $L$,
$A$) solves the E-9 market condition, both by Brent's method. Section 7.3 compares the results on a
finer grid.
""")

# ---- calibration
ORDER_EXT = ["alpha", "gamma", "rho", "xi", "delta", "rho_s", "beta", "sig_e"]
LAB = dict(alpha="Returns to scale, $\\alpha$", gamma="Pareto tail, $\\gamma$", rho="Substitution core/manual, $\\rho$",
           xi="Premium slope, $\\xi$", delta="Exogenous exit, $\\delta$", rho_s="Persistence, $\\rho_s$",
           beta="Discount factor, $\\beta$", sig_e="Exit taste shock, $\\sigma_\\varepsilon$")
SRC = dict(alpha="Asturias, Hur, Kehoe, and Ruhl (2023)", gamma="Census 2024 size tail of plants with 50+ workers, $\\zeta/(1-\\alpha)$",
           rho="Elasticity 1.5, Ciccone and Peri (2005)", xi="Survey: unfilled Korean manual hires by size (slope −0.50)",
           delta="Statistics Korea: exit of firms with 50+ workers, 2024", rho_s="Our earlier calibration to Korea's size distribution",
           beta="Standard annual value", sig_e="Smooths the exit choice only")
ext_rows = [["Parameter", "Value", "Source"]] + [[LAB[k], f"{EXT[k]['value']:g}", SRC[k]] for k in ORDER_EXT if k in EXT]
FREE_LAB = dict(cm="EPS fixed cost, $c_m$", psi="Premium level, $\\psi$", lamA="Manual weight, light, $\\lambda_A$",
                cfA="Operating cost, light, $c_{f,A}$", lamB="Manual weight, manual-intensive, $\\lambda_B$",
                cfB="Operating cost, manual-intensive, $c_{f,B}$", shB="Share manual-intensive, $\\pi_B$",
                sigma_s="Shock s.d., $\\sigma_s$", ce="Entry cost, $c_e$")
main_t = (ID or {}).get("jacobian", {}).get("main_target_for_param", {})
TLAB = dict(avg_size="Average plant size", share_small="Plants with 1–4 workers", share_50plus="Plants with 50+ workers",
            exit_rate="Exit rate", users="Plants using EPS", eps_share_users="E-9 share at EPS firms",
            users_size="Workers at EPS firms", use_of_cap="Share of the 2019 cap used", eps_per_user_2019="E-9 workers per EPS plant, 2019",
            eps_per_user="E-9 workers per EPS plant, 2024", share_age_0_4="Plants aged 0–4 (untargeted)")
free_rows = [["Parameter", "Value", "Most informative target"]] + [
    [FREE_LAB[k], f"{P[k]:.3f}", TLAB.get(main_t.get(k), "[identification run]") + (" (weakly identified; see Section 7.3)" if k == "lamA" and main_t else "")] for k in CFG["free"]]
SRCT = dict(avg_size="Census 2024", share_small="Census 2024", share_50plus="Census 2024", exit_rate="Statistics Korea",
            users="Ministry ÷ census", eps_share_users="Lee, Peri, and Yang", users_size="Lee, Peri, and Yang",
            use_of_cap="EPS survey 2019", eps_per_user_2019="Ministry", eps_per_user="Ministry", share_age_0_4="Census 2024")
fmt = lambda name, v: f"{v:.2f}" if name in ("avg_size", "users_size", "eps_per_user", "eps_per_user_2019") else pct(v, 1)
fit_rows = [["Moment", "Data", "Model", "Source"]]
for t in CFG["targets"]:
    if t.get("value") is None or t["name"] not in TLAB:
        continue
    mv = get(B24 if t["caps"] == 2024 else B19, t["moment"]) if (t["caps"] == 2019 or t["moment"] in B24) else None
    if mv is None:
        continue
    fit_rows.append([TLAB[t["name"]], fmt(t["name"], t["value"]), fmt(t["name"], mv), SRCT.get(t["name"], "")])
loss = json.load(open(os.path.join(E, "v9_best.json"))).get("loss")

A(f"""# 5. Calibration

We set {len([k for k in ORDER_EXT if k in EXT])} parameters outside the model (Table 3) and choose the remaining
{len(CFG['free'])} to minimize the sum of squared percentage gaps between {len([t for t in CFG['targets'] if t.get('weight', 0) > 0 and t.get('value') is not None])}
model moments and their data counterparts, with equal weights (Table 4). Census, exit, and 2024 E-9 moments
are computed under the 2024 caps and E-9 workforce; survey, Lee–Peri–Yang, and 2019 E-9 moments under the
2019 caps and workforce, the rules those firms faced. The search is a local random search from our
previous calibration followed by a Nelder–Mead refinement; Appendix D reports the search and the checks on it.

{table(ext_rows, ["l", "r", "l"])}

: Table 3. Parameters set outside the model.

{table(free_rows, ["l", "r", "l"])}

: Table 4. Calibrated parameters. The last column is the target whose model value moves most with the
parameter (Section 7.3).

The returns to scale follow Asturias, Hur, Kehoe, and Ruhl (2023), who calibrate the same technology for
Korea, and the Pareto tail is set so that the model's employment tail matches the census tail exponent
$\\zeta$ of plants with 50 or more workers, $\\gamma = \\zeta / (1 - \\alpha)$. The slope of the Korean
premium, $\\xi$, comes from the survey: the share of planned Korean manual hires left unfilled falls with
firm size with an elasticity of about one half. Its level, $\\psi$, is calibrated, mainly to the size of EPS
firms and the E-9 share of their workforce. A plant with no core Korean workers pays
{prem(0):.2f} times the wage for a Korean manual worker and one with 150 core workers {prem(150):.2f} times.

Table 5 reports the fit (loss {loss:.3f}). The model matches the size distribution, the exit rate, how many
plants use EPS, and how many E-9 workers they employ in both years. It understates the size of EPS firms and
the E-9 share of their workforce somewhat.

{table(fit_rows, ["l", "r", "r", "l"])}

: Table 5. Targeted moments and the untargeted share of young plants.

**Untargeted checks.** The model reproduces the survey's mean cap use (targeted) and much of its spread
(Figure 1): its median EPS firm uses {pct(RUNS['hist_2019']['median'], 0)} of its 2019 cap, against
{pct(H['median'], 0)} in the survey. It has too few firms far below the cap, because the fixed cost of using
EPS keeps very small users out. Only {pct(B24.get('at_or_above_cap', float('nan')), 1)} of E-9 users are at their
2024 cap, consistent with Fact 3. The share of plants aged 0 to 4 is
{pct(age_m, 1) if age_m is not None else '[age check]'} in the model against {pct(TG['share_age_0_4']['value'], 1)} in
the census. In our model a plant's productivity does not grow with age, so most exit happens right after
entry; targeting the age distribution pulls the other moments away from the data, and we report it as a
check instead. Section 7 shows the results when the model is fit to it.
""")

PL = RUNS["plans"]
mech_table = table([["Eligible manual-intensive plant", "E-9 workers: today → price", "Korean manual workers: today → price"]] + [
    [lab, f"{PL['today']['m'][i]:.0f} → {PL['price']['m'][i]:.0f}", f"{PL['today']['k'][i]:.0f} → {PL['price']['k'][i]:.0f}"]
    for i, lab in enumerate(["Small (10th percentile)", "Median", "Top 1 percent"])]) + "\n\n: Table 6. Hiring of three eligible manual-intensive plants today and under the permit price."

A(f"""# 6. Results

## 6.1 The size link

Replacing the size-based cap with one limit for every eligible plant, $L = {L24:.0f}$ E-9 workers, changes net
output by {pct(eq24['net_Y'], 3)} and Korean households' consumption by {pct(eq24['welfare_korean'], 3)}. Under
the 2019 caps the change is {pct(eq19['net_Y'], 3)}. The reason is that caps rarely bind. A manual-intensive
plant wants about {manual_ratio:.2f} E-9 workers per core Korean worker; the 2024 cap binds only for plants with
more than about {FF['bind_from_2024']} core Korean workers, and few eligible plants are that large (Figure 4).

{fig('fig_why_caps.png', 'Figure 4. E-9 workers a manual-intensive plant wants against the 2019 and 2024 legal caps, by core Korean workers.')}

Reshaping the schedule does not change this conclusion (Figure 5). Tilting the cap toward small plants or
toward large ones, with the same eligible plants and E-9 workforce, moves net output by between
{pct(min(TILT.values()), 2)} and {pct(max(TILT.values()), 2, True)}; {f"the best tilt we tried, $S = {S_best:g}$, gains {pct(TILT[S_best], 2)}" if TILT[S_best] > 0 else f"no tilt we tried raises output above today's schedule, and the closest, $S = {S_best:g}$, changes it by {pct(TILT[S_best], 2)}"}. Steep tilts toward large plants lose output because they squeeze the small plants that
gain most from E-9 workers.

{fig('fig_tilt.png', 'Figure 5. Change in net output against the tilt S of the cap schedule (cap = A·n^S), same eligible plants and E-9 workforce.')}

## 6.2 Access

Letting any plant hire E-9 workers at a permit price changes the allocation more. The price that uses
the E-9 workforce (to within 1 percent; Appendix B.4) is {pct(p_price / w_price, 0)} of the wage. Net output rises by {pct(price['net_Y'], 2)},
gross output by {pct(price['Y'], 2)}, the number of plants by {pct(price['firms'], 1)}, and Korean households'
consumption by {pct(price['welfare_korean'], 2)}. E-9 workers move away from the largest plants, which can hire
Koreans at little extra cost, toward mid-sized plants where Korean manual workers are scarcest. Plants
with 10 to 29 core Korean workers employ {pct(RUNS['today_2024']['by_h']['10-30'], 0)} of E-9 workers today and
{pct(RUNS['price']['by_h']['10-30'], 0)} under the price. Table 6 follows three eligible manual-intensive
plants: the largest replaces its E-9 workers with Korean manual workers, for whom it pays little extra.

{mech_table}

The gain is the extra
cost of Korean manual workers that E-9 workers save. If that cost were higher pay rather than a real cost,
the gain would be {pct(C['price_premium_as_pay_vs_2024'], 2)}; Facts 5 and 6 are why we treat it as a real cost.

## 6.3 Quantity

Under today's rules, 25 percent more E-9 workers would raise net output by {pct(q125['net_Y'], 1)} and Korean
households' consumption by {pct(q125['welfare_korean'], 1)}; the difference is the E-9 workers' wages. Because
the quota went unfilled in 2024 and 2025, more E-9 workers would require more plants able to use them, not
only a larger quota. Figure 6 puts the experiments side by side.

{fig('fig_summary.png', "Figure 6. Change in net output and Korean households' consumption under each experiment.")}
""")

# ---- robustness

REC_LAB = {"R_xi_0.22": "Premium slope ξ = 0.22 (firm-weighted survey slope)",
    "R_sigma_1.4": "Elasticity core/manual 1.4", "R_sigma_2.0": "Elasticity core/manual 2.0",
    "R_delta_0.003": "Exogenous exit δ = 0.3%", "R_gamma_ccdf": "Pareto tail from the census CCDF slope",
    "R_productivity_mid": "E-9 workers 86% as productive, full cost", "R_productivity_low": "E-9 workers 74% as productive, full cost",
    "R_sig_e_0.05": "Exit taste shock σε = 0.05", "R_alpha_0.62": "Returns to scale α = 0.62", "R_alpha_0.72": "Returns to scale α = 0.72",
    "R_no_ministry_targets": "Without the Ministry targets", "R_rho_s_0.80": "Persistence ρs = 0.80", "R_rho_s_0.95": "Persistence ρs = 0.95",
    "R_age_target": "Age distribution targeted, ρs free"}
if RC:
    rrows = [["Alternative (all free parameters refit)", "Fit loss", "Equal limit", "Permit price"],
             ["Baseline", f"{loss:.3f}", pct(eq24['net_Y'], 3), pct(price['net_Y'], 2)]]
    rrows += [[REC_LAB.get(k, k), f"{v['loss']:.3f}", pct(v['equal'], 3), pct(v['price'], 2)] for k, v in RC.items()]
    rec_table = table(rrows) + "\n\n: Table 7. Robustness with recalibration."
    lo = min(v["price"] for v in RC.values()); hi = max(v["price"] for v in RC.values())
    eqm = max([abs(v["equal"]) for v in RC.values()] + [abs(eq24["net_Y"])])
    worse = [(k, v["loss"]) for k, v in RC.items() if v["loss"] > 2 * loss]
    WORSE_LAB = {"R_productivity_low": "the version with E-9 workers 74 percent as productive",
                 "R_age_target": "the version that targets the age distribution", "R_xi_0.22": "the version with the flatter premium slope"}
    rec_text = (f"Across these alternatives the equal limit never moves net output by more than {pct(eqm, 2)}, while "
                f"the permit-price gain ranges from {pct(lo, 2, True)} to {pct(hi, 2, True)}. The gain is largest with a flatter "
                f"premium schedule and smallest when E-9 workers are less productive."
                + (" Most alternatives fit about as well as the baseline; " + " and ".join(f"{WORSE_LAB.get(k, k)} (loss {l:.3f})" for k, l in worse)
                   + " fit clearly worse, so we put less weight on them." if worse else ""))
else:
    rec_table, rec_text = TODO("recal_v10.json"), ""
A_LAB = [("A1_redraw_3yr", "Eligibility redrawn every three years"), ("A3_eta_095", "Imperfect substitutes, η = 0.95"),
         ("A4_caps_x1.2_uplifts", "Caps × 1.2 (industry and regional uplifts)"), ("A4_caps_x0.5", "Caps × 0.5"),
         ("A5_quota_x0.5", "E-9 workforce × 0.5"), ("A5_quota_x2", "E-9 workforce × 2")]
arows = [["Alternative model assumption", "Equal limit", "Permit price", "Users at 2024 cap"]] + [
    [lab, pct(TR[k]["equal"], 3), pct(TR[k]["price"], 2), pct(TR[k]["at_cap_2024"], 1)] for k, lab in A_LAB if k in TR and "equal" in TR[k]]
if ID and "jacobian" in ID:
    import numpy as _np
    TLOW = dict(use_of_cap="the share of the 2019 cap used", eps_per_user_2019="E-9 workers per EPS plant in 2019",
                eps_per_user="E-9 workers per EPS plant in 2024", users_size="workers at EPS firms", eps_share_users="the E-9 share at EPS firms",
                share_small="the share of plants with 1–4 workers", share_50plus="the share of plants with 50 or more workers",
                exit_rate="the exit rate", avg_size="average plant size", users="the share of plants using EPS")
    WLAB = dict(lamA="the weight of manual work in light plants, $\\lambda_A$")
    jac = ID["jacobian"]
    _P, _T = jac["params"], jac["targets"]
    _G = _np.array(jac["G"])
    _dP = _np.array([jac["d_price_dlogtheta"][k] for k in _P])
    _sv, _vt = _np.linalg.svd(_G, full_matrices=False)[1:]
    weak = _P[int(_np.argmax(_np.abs(_vt[-1])))]                      # parameter behind the smallest singular value
    _keep = [i for i, k in enumerate(_P) if k != weak]
    _G2, _dP2 = _G[:, _keep], _dP[_keep]
    cond2 = _np.linalg.cond(_G2)
    _s1 = -(_dP2 @ -_np.linalg.solve(_G2.T @ _G2, _G2.T)) * 0.01        # price gain per +1% in each target, weak parameter fixed
    top = sorted(zip(_T, _s1), key=lambda kv: -abs(kv[1]))[:2]
    weak_el = max(abs(x) for x in _G[:, _P.index(weak)])
    ident_text = (f"The Jacobian of the targets with respect to the free parameters has full rank ({jac['rank']} of "
                  f"{len(_P)}), but its condition number is {jac['cond']:,.0f}. Almost all of this comes from one parameter, "
                  f"{WLAB.get(weak, FREE_LAB[weak])}: a 1 percent change in it moves no target by more than {100 * weak_el * 0.01:.3f} percent, "
                  f"and it does not affect the results (the derivative of the permit-price gain with respect to it is "
                  f"{abs(jac['d_price_dlogtheta'][weak]):.5f}). With it held fixed, the condition number is {cond2:,.0f}. "
                  f"Following Andrews, Gentzkow, and Shapiro (2017), the permit-price gain depends mainly on two targets, "
                  + " and ".join(f"{TLOW.get(n, n)} ({f'{100 * v:+.2f}'.replace('-', '−')} percentage points per 1 percent increase)" for n, v in top)
                  + ". The two pull in opposite directions: together they pin down how far below its cap the typical EPS firm "
                  "stays, and through it the premium and the cost of using EPS. Errors that move both targets together largely "
                  "cancel; errors that move one without the other change the gain a lot, which is why we report the gain as "
                  "the range of the refitted alternatives in Table 7 rather than as a point.")
    g = ID.get("grid")
    grid_text = (f" On a finer productivity grid ({g[1]['grid'].get('nx')} Pareto and {g[1]['grid'].get('nz')} Tauchen nodes) "
                 f"the permit-price gain is {pct(g[1]['price'], 2)} instead of {pct(g[0]['price'], 2)}, and the equal limit "
                 f"{pct(g[1]['equal'], 3)} instead of {pct(g[0]['equal'], 3)}: the baseline grid slightly understates the "
                 f"access gain, and the equal-limit effect is within numerical error of zero." if g else "")
else:
    ident_text, grid_text = TODO("ident_v10.json"), ""

PC = opt("hopenhayn_project/eps_model/price_clear.json")
clear_text = (f" One more accuracy issue concerns the permit price: many grid plants switch at the same price, so no single price "
              f"uses exactly $M$ E-9 workers, and the baseline run uses {pct(PC['base_2024']['jump_low'], 2)} too many. Splitting the indifferent plants so that the "
              f"market clears exactly gives a gain of {pct(PC['base_2024']['price_exact'], 2)} instead of {pct(price['net_Y'], 2)} (Appendix B.4)."
              if PC else "")

A(f"""# 7. Robustness

## 7.1 Parameters and targets

For each externally set parameter we take an alternative value and refit all free parameters to the same
targets, so that the result reflects the assumption rather than a worse fit (Table 7). We also refit the
model without the two Ministry targets (Appendix F gives the refitted parameters), at two other values of productivity persistence, and with the
census age distribution as an additional target. {rec_text}

{rec_table}

## 7.2 Model assumptions

Table 8 relaxes assumptions of the model itself, holding the other parameters at their baseline values:
redrawing eligibility over time, imperfect substitution between Korean and E-9 manual workers, cap uplifts,
tighter caps, and a smaller or larger E-9 workforce. The equal limit never matters much; tighter caps make
more plants hit them, but caps that tight are inconsistent with the survey's cap use. The E-9 productivity
assumption matters a great deal for the access gain: with E-9 workers 74 percent as productive as Koreans at their
full cost, the gain falls to {pct(TR.get('A2_productivity_low', {}).get('price', float('nan')), 2)} with the other parameters at their
baseline values, and to {pct(RC.get('R_productivity_low', {}).get('price', float('nan')), 2) if RC else '[refit]'} when the model is refit to the same targets (Table 7). In the survey,
firms rate E-9 workers at 87 to 96 percent of a Korean worker after their first year.

{table(arows)}

: Table 8. Alternative model assumptions (other parameters at baseline).

## 7.3 Identification and numerical accuracy

{ident_text}{grid_text}{clear_text}
""")

A(f"""# 8. Policy Implications and Limitations

Four implications follow. First, raising or reshaping the size-based caps is a weak lever: few plants are
at their cap, and the 2023 reform, which more than doubled the caps of small plants, barely changed E-9
employment per workplace. Second, reforms should focus on who can use EPS: the eligibility rules, the
Korean recruitment requirement, the points system, and the paperwork of hosting foreign workers. Third, a
priced permit, such as a levy or an auction with the revenue returned, would send workers to the plants
that value them most; in our model it raises net output by {pct(price['net_Y'], 2)} with the same E-9 workforce.
Fourth, such a reform has losers: under a price the smallest plants give up E-9 workers to mid-sized plants,
and the distributional consequences should be weighed.

Our analysis has limitations. The access gain rests on the extra cost of Korean manual workers, whose pattern
the survey documents but whose level is calibrated, and on E-9 workers' productivity. In our model, plants
with E-9 workers rarely exit, while Lee, Peri, and Yang (2026) find that plants exposed to the 2020–21 stop in
inflows closed more often; the model likely understates how fragile EPS users are. Eligibility is random,
whereas in practice rules and the points system decide. E-9 workers are outside our welfare measure, and
Korean labor supply is fixed, so the model is silent on native wage effects. Finally, the Ministry does not
hold E-9 data by plant size; employment insurance records linking E-9 and Korean workers by plant would
measure cap use, exits by EPS status, and the cost of Korean recruitment directly.

# 9. Conclusion

Korea ties the number of foreign workers a manufacturer may employ to its size. The data and our model agree
that this link is not where output is lost: caps rarely bind, a large increase in caps barely changed E-9
employment, and removing the size link changes net output by {pct(eq24['net_Y'], 2)}. What matters is access.
Allocating the same foreign workers to any plant willing to pay for them raises net output by
{pct(price['net_Y'], 2)}, and expanding their number helps only if more plants can use them. Debates over the
EPS should focus on who can use the program rather than on the size schedule.

# References

Andrews, I., M. Gentzkow, and J. M. Shapiro. 2017. "Measuring the Sensitivity of Parameter Estimates to
Estimation Moments." *Quarterly Journal of Economics* 132 (4): 1553–92.

Asturias, J., S. Hur, T. J. Kehoe, and K. J. Ruhl. 2023. "Firm Entry and Exit and Aggregate Growth."
*American Economic Journal: Macroeconomics* 15 (1): 48–105.

Cheremukhin, A., S. Hur, R. Mau, K. Mertens, A. W. Richter, and X. Zhou. 2025. "The Postpandemic U.S.
Immigration Surge: New Facts and Inflationary Implications." Working Paper 2407, Federal Reserve Bank of
Dallas (revised September 2025).

Ciccone, A., and G. Peri. 2005. "Long-Run Substitutability between More and Less Educated Workers:
Evidence from U.S. States, 1950–1990." *Review of Economics and Statistics* 87 (4): 652–63.

Dong, M., J. Lee, and H.-S. Yang. 2024. "How Does Low-Skilled Immigration Affect Native Wages? Evidence
from Employment Permit System in Korea." *Oxford Economic Papers* 76 (2): 433–50.

Garicano, L., C. Lelarge, and J. Van Reenen. 2016. "Firm Size Distortions and the Productivity
Distribution: Evidence from France." *American Economic Review* 106 (11): 3439–79.

Guner, N., G. Ventura, and Y. Xu. 2008. "Macroeconomic Implications of Size-Dependent Policies."
*Review of Economic Dynamics* 11 (4): 721–44.

Hopenhayn, H. A. 1992. "Entry, Exit, and Firm Dynamics in Long Run Equilibrium." *Econometrica* 60 (5):
1127–50.

Hopenhayn, H. A., and R. Rogerson. 1993. "Job Turnover and Policy Evaluation: A General Equilibrium
Analysis." *Journal of Political Economy* 101 (5): 915–38.

Hsieh, C.-T., and P. J. Klenow. 2009. "Misallocation and Manufacturing TFP in China and India."
*Quarterly Journal of Economics* 124 (4): 1403–48.

Lee, J., G. Peri, and H.-S. Yang. 2026. "The Effects of a Sudden Stop in Low-Skilled Immigration:
Evidence from Korea's Guest Worker Program." Working Paper 34927, National Bureau of Economic Research.

Restuccia, D., and R. Rogerson. 2008. "Policy Distortions and Aggregate Productivity with Heterogeneous
Establishments." *Review of Economic Dynamics* 11 (4): 707–20.

**Data.** MDIS business census (전국사업체조사) 2024; KDI–World Bank EPS survey 2019; Ministry of Employment
and Labor, reply to our disclosure request (November 30, 2026); Statistics Korea, business demography
(기업생멸행정통계), October 2026 release; Ministry of Employment and Labor, occupational labor force survey at
establishments (직종별사업체노동력조사), first half of 2026.
""")

import appendix
A("```{=openxml}\n<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>\n```\n")
A(appendix.build(globals()))
A("""## G.3. Replication package

All code and data we are permitted to share are at
<https://github.com/kimmireu0921/Topics-In-Macroeconomics>; `REPLICATION.md` lists the steps and the file behind
each table and figure. The repository contains the model, the calibration and every experiment, the scripts that
compute each target from the census and the survey, the Ministry's reply as data and in English translation, and the
scripts that build every table and figure in this paper. The MDIS census and the EPS survey microdata cannot be
redistributed; the repository includes the aggregates computed from them, so every step after the data step runs
without the microdata.
""")

text = house_style(crossref("\n".join(md)))
out_md = os.path.join(HERE, "EPS_paper.md")
open(out_md, "w").write(text)
ref = os.path.join(HERE, "reference.docx")
subprocess.run(["pandoc", out_md, "-o", os.path.join(HERE, "EPS_paper.docx"), "--reference-doc", ref,
                "--resource-path", FIG], check=True)
subprocess.run([sys.executable, os.path.join(HERE, "docx_post.py"), os.path.join(HERE, "EPS_paper.docx")], check=True)
words = len([w for w in text.split() if w.isalpha() or w[:1].isalpha()])
print("written", out_md, "words ~", words, "| placeholders:", text.count("[To be filled"))
