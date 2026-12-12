---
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
  the cap and plant size changes manufacturing net output by 0.02 percent; giving access to any plant
  willing to pay a permit price, with the same number of foreign workers, raises it by 0.99 percent, and
  almost all of that gain comes from wider access rather than from the price itself. Who can use the
  EPS matters far more than how the cap depends on size.

  *Keywords:* guest workers, Employment Permit System, size-dependent policies, misallocation, firm dynamics

  *JEL codes:* D24, F22, J61, L25
---

# 1. Introduction {#sec1}

Korea's manufacturers, especially small ones, have trouble hiring Korean workers for manual jobs. Since
2004 the Employment Permit System (EPS) has filled part of that gap with foreign workers on E-9 visas. At the
end of 2024, 217,999 E-9 workers were employed in manufacturing, 5.3 percent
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
509,467 manufacturing plants, the KDI–World Bank survey of 772 EPS firms (Dong, Lee, and Yang 2024), and
administrative tables we obtained from the Ministry of Employment and Labor through a disclosure request.
Three facts stand out. First, most EPS firms are far below their legal cap: the median firm uses
60 percent of it, and only 18 percent are at or above it. Second, when the
caps for plants with up to 50 Korean workers rose 2.2 to 3 times in September 2023, E-9 workers per
manufacturing workplace rose only from 4.58 in 2019 to 5.39 in 2024. Third, the
manufacturing quota was used in full until 2019 but only 58 percent of it in 2024 and
42 percent in 2025. The cap is rarely what limits a plant; access is.

Our second contribution is quantitative. We build a model of plant dynamics based on Hopenhayn (1992) with
two plant types, a Pareto productivity tail, a cost of hiring Korean manual workers that falls with plant
size, and the EPS rules: random eligibility and the legal cap. We calibrate the model to the census, the
survey, Lee, Peri, and Yang (2026), and the Ministry data, and we use it to compare steady states that hold
the number of Korean and foreign workers fixed and change only the allocation rule.

Removing the link between the cap and plant size, by giving every eligible plant the same limit, changes
net output by 0.02 percent. Reshaping the cap schedule in either direction moves net output by at
most 0.15 percent. In contrast, letting any plant hire E-9 workers at a
market-clearing permit price raises net output by 0.99 percent and Korean households'
consumption by 1.08 percent. Workers move from large plants, which find Korean workers
easily, to mid-sized plants, where Korean manual workers are scarcest. The gain comes from access, not from the
price: a price for today's eligible plants alone changes net output by only +0.09 percent.
The model is one of manufacturing, and all percentages are percent of manufacturing output. For comparison, 25 percent more
E-9 workers under today's rules would raise net output by 1.6 percent, but only if more plants
could use them, since the quota is no longer full.

The size of the access gain rests on two inputs: the extra cost of hiring Korean manual workers, which we
treat as a real cost because small plants report unfilled jobs rather than higher pay, and the productivity
of E-9 workers relative to Koreans. The finding that the size link barely matters holds in every
alternative we consider; the size of the access gain should be read as a range, from 0.04 percent to 2.93 percent across our refitted alternatives.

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

[Section 2](#sec2) describes the EPS. [Section 3](#sec3) presents the data and the facts. [Section 4](#sec4) lays out the model, and
[Section 5](#sec5) its calibration. [Section 6](#sec6) reports the experiments, [Section 7](#sec7) the robustness checks, and [Section 8](#sec8)
discusses policy implications and limitations. [Section 9](#sec9) concludes.

# 2. The Employment Permit System {#sec2}

The EPS admits low-skilled foreign workers on E-9 visas for fixed-term contracts. The government sets a
yearly quota by sector. Plants apply for permits, applications are ranked by a points system, and workers
are matched to their first employer; they may change workplaces only with approval
(66,533 changes were approved in 2024). A plant must first
register a vacancy for Korean workers with a public employment office and may apply for a permit only if it
could not hire (Act on the Employment of Foreign Workers, Articles 6 and 8); the required search lasted 14
days in most sectors in 2023 and 7 days in 2026 (Ministry of Employment and Labor 2023, 2026). In
manufacturing, plants with fewer than 300 regular workers or capital of 8 billion won or less are eligible
(Suwon City n.d.); since late 2023, larger root-industry plants outside the capital area may also apply.
Plants that meet the requirements are ranked by points, and lower-ranked plants wait for a later round. The
Foreign Workforce Policy Committee under the Prime Minister sets the sectors and the number of workers
(Article 4). The stated aims are to let small firms that cannot find Korean workers hire foreign workers,
to keep those workers from settling permanently, and to limit the effect on Korean workers: the Ministry
describes changes to the system as made "while minimizing the effect on the Korean labor market" (Ministry
of Employment and Labor 2022).

An eligible plant may employ E-9 workers only up to a cap that depends on its number of insured Korean
workers $n$. [Table 1](#tbl1) shows the base schedules. Until September 2022 the cap rose in steps from 5 to 30 for
eligible plants; since September 2023 a plant with up to 10 Korean workers may employ $n + 10$, a plant
with 11 to 50 may employ $\min(30, 2n)$, and the cap rises to 60 for the largest eligible plants. Caps are
20 percent higher in listed industries and outside the capital area, and the two uplifts stack; for 2026 the
uplift outside the capital area was raised to 30 percent (Ministry of Employment and Labor 2025). The cap
favors small plants: it allows 3 E-9 workers per Korean worker at a plant with 5 Korean workers, and 1 per
4 at a plant with 200.

| Insured Korean workers | 1–5 | 6–10 | 11–30 | 31–50 | 51–100 | 101–150 | 151–200 | 201–299 |
|:----------------------|----------:|----------:|-----------:|----------:|----------:|----------:|----------:|----------:|
| Until Sept. 2022 | 5 | 7 | 10 | 12 | 15 | 20 | 25 | 30 |
| From Sept. 2023 | n + 10 | n + 10 | min(30, 2n) | 30 | 35 | 40 | 50 | 60 |

: Table 1: Base caps on E-9 workers by insured Korean workers.

::: {custom-style="Table Note"}
Source: Ministry of Employment and Labor, reply to our disclosure request (November 30, 2026), annex 1. Between September 2022 and September 2023 an intermediate schedule applied.
:::

E-9 workers are concentrated around Seoul and in the industrial southeast ([Figure A1](#figA1) shows
workplaces with E-9 workers by region): Gyeonggi Province alone had 22,128 of the
59,669 such workplaces across all industries at the end of 2025.

# 3. Data and Facts {#sec3}

We use five sources. The **2024 business census** (MDIS) covers all 509,467 manufacturing plants and
gives the size distribution; masked headcounts are imputed within their reported bands. The **KDI–World
Bank EPS survey** of 2019 covers 772 manufacturers that use EPS and reports E-9 and Korean employment,
hiring difficulties, wages, and costs (Dong, Lee, and Yang 2024). **Lee, Peri, and Yang (2026)** report
the size and E-9 share of 761 EPS firms in 2020. **Statistics Korea's business demography** gives the exit
rate of manufacturing enterprises and how many new ones survive each year. Finally, the **Ministry of Employment and Labor** provided, in reply to
our disclosure request, yearly E-9 workplaces and workers by industry from 2015 to 2025, the manufacturing
quota, applications and permits issued, the cap schedules, and regional tables. The Ministry does not hold
E-9 data by plant size, cap use, or exits by EPS status, so the survey remains our only source on cap use.
Survey and census microdata are used under their access rules; we report only aggregates.

**Fact 1. Few plants use EPS, mostly small ones, and they rely on it heavily.** 7.9 percent of
manufacturing plants employed E-9 workers at the end of 2024 (40,420 workplaces). In the survey,
41 percent of EPS firms have fewer than 10 workers, and E-9 workers
make up 52 percent of their workforce, against
6 percent at firms with 200 to 299 workers.

**Fact 2. Most EPS firms are below their legal cap.** In the survey the median EPS firm uses
60 percent of its 2019 cap and the mean is 62.4 percent; 18 percent are at
or above it ([Figure 1](#fig1)). Most of those above it are legal: 78 percent
lie within the industry and regional uplifts. Yet 44 percent of firms say they would
hire more E-9 workers if they could, and firms below half their cap want more almost as often
(41 percent) as firms at or above it
(50 percent). Something other than the cap limits most firms.

**Fact 3. When caps more than doubled in 2023, EPS firms barely grew their E-9 workforce.** [Figure 2](#fig2) shows,
in levels, the cap for plants with 5, 10, and 20 Korean workers and E-9 workers per manufacturing workplace. The caps
rose 2.2 to 3 times; E-9 workers per workplace rose from 4.58 in 2019 to 5.39 in
2024 (+18 percent). Permits last about three years, so the stock adjusts
slowly, but a cap that bound for most firms would have produced a much larger response.

**Fact 4. Access was rationed in 2019; in 2024 and 2025 the quota was not filled.** Permits issued in
manufacturing equaled the quota from 2015 to 2019 (100 percent to 104 percent). In 2024 and
2025 only 58 percent and 42 percent of the quota was used, and about 81 percent
of applications across sectors were granted ([Figure 3](#fig3)). For 2026 the government cut the E-9 quota across
sectors from 130,000 to 80,000 (Ministry of Employment and Labor 2025). What limits EPS use today is who can
and does apply.

**Fact 5. The smaller the plant, the harder it is to hire Korean manual workers.** Among survey firms that
tried to hire Koreans, 77 percent had difficulty, and 49 percent
of those named the lack of applicants as the main reason, against 21 percent who named
labor costs. Firms with 1 to 5 Korean workers left 56 percent of their
planned Korean manual hires unfilled; firms with more than 50 left 11 percent.
Core jobs (managers, professionals, clerical staff) are much easier to fill at every size.

**Fact 6. Small plants do not pay Koreans more.** The median ratio of the Korean to the E-9 monthly wage is
1.12 at firms with 1 to 5 Korean workers and
1.07 at firms with more than 50. The difficulty of hiring
Koreans at small plants shows up as empty jobs, recruiting effort, and lost output, not as higher pay.

![Figure 1. Share of the 2019 legal cap used by EPS firms: survey (772 firms) and the model.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_capuse.png){#fig1 width=6.3in}

![Figure 2. Legal cap for plants with 5, 10, and 20 Korean workers (left) and E-9 workers per manufacturing workplace (right), year-end, 2019–2025. Source: Ministry reply (November 30, 2026).](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_cap_rise.png){#fig2 width=6.3in}

![Figure 3. Manufacturing quota and new permits issued, 2015–2025 (thousands). Labels: issued ÷ quota. Source: Ministry reply.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_quota_fill.png){#fig3 width=6.3in}

# 4. Model {#sec4}

Time is discrete and annual, and we study stationary equilibria. There is one good. Korean labor $N$ is
supplied inelastically at wage $w$, and the stock of E-9 workers $M$ is fixed by policy.

## 4.1. Plants {#sec4-1}

A plant draws three permanent characteristics at entry, independently of each other: a type $j$, light ($A$) or
manual-intensive ($B$), with $\Pr(B) = \pi_B$; a permanent productivity level $x$ drawn from a Pareto
distribution with tail $\gamma$; and an EPS status $\iota$, equal to 1 if the plant is eligible to hire E-9
workers and 0 if not, with $\Pr(\iota = 1) = e$. Productivity is $s = x z$, where

$$\log z' = \rho_s \log z + \sigma_s \varepsilon', \qquad \varepsilon' \sim N(0, 1),$$

and entrants draw $\log z$ from a normal distribution with the stationary standard deviation and a mean $z_0$
standard deviations above the incumbents' mean. The Pareto draw $x$ makes plants permanently
different and gives the size distribution its thick tail. The shock $z$ is there for exit: without it a
plant's productivity would never change after entry, and existing plants would close only through the
exogenous shock $\delta$ (0.6 percent a year), far below the exit rate of 6.6 percent. With it, 92 percent of exits in
the model are plants choosing to close, and $\sigma_s$ is pinned down mainly by the exit rate ([Table 4](#tbl4)). The
shift $z_0$ is there for young plants: with $z_0 = 0$ the model has 11 percent of plants aged 0 to 4, against
26 percent in the census. It is pinned down by the census share and relative size of young plants
([Section 5](#sec5)); the other targets alone leave it undetermined ([Section 7.1](#sec7-1)). A
plant combines core Korean workers $h$ with manual work $\ell$:

$$y = s\,\big(h^{\rho} + \lambda_j\,\ell^{\rho}\big)^{\alpha/\rho}, \qquad \ell = k + m,$$

where manual work is done by Korean manual workers $k$ or E-9 workers $m$, one for one, and $\alpha < 1$.
There is one Korean labor market: every Korean worker, core or manual, is paid the same wage $w$. For the
plant, however, a Korean manual worker costs

$$w\,\big(1 + \psi\,(1 + h)^{-\xi}\big),$$

where the second term captures the difficulty of filling manual jobs with Koreans at small plants (Facts 5
and 6). The worker does not receive this term: it is a resource cost of filling the job (unfilled
positions, recruiting effort, and lost output), which is why small plants in the survey report empty manual
jobs rather than higher Korean pay. An E-9 worker costs $w$, and using any E-9 workers costs a fixed $c_m$ per
year (management time, the housing obligation, and paperwork). Operating costs a fixed $c_{f,j}$ per year.

## 4.2. EPS rules {#sec4-2}

A plant with $\iota = 0$ cannot hire E-9 workers. A plant with $\iota = 1$ may hire

$$0 \le m \le q(h + k) \qquad \text{if } h \ge 1 \text{ and } h + k < 300,$$

where $q$ is the legal cap of [Table 1](#tbl1), counted on all insured Korean workers. Eligibility is random and
stands in for everything that decides which plants can and do use EPS: eligibility rules, the recruitment
requirement, the points ranking, and, in 2019, the rationed quota. The eligible share $e$ is an equilibrium
object that adjusts so that total E-9 employment equals $M$.

## 4.3. The plant's problem {#sec4-3}

For type $j$, EPS status $\iota$, and productivity $s$, static profit is

$$\pi_{j,\iota}(s) = \max_{h, k, m}\; s\,f_j(h, k + m) - w h - w\big(1 + \psi (1 + h)^{-\xi}\big) k - w m - c_m \mathbb{1}[m > 0] - c_{f,j}$$

subject to the EPS rule. Because an E-9 worker is cheaper than a Korean manual worker, an eligible plant that
uses EPS fills its manual work with E-9 workers up to its cap. Each year a plant exits exogenously with
probability $\delta$; survivors stay if the value of continuing, $C_{j,\iota}(s) = \beta (1 - \delta)\,
\mathbb{E}[V_{j,\iota}(s') \mid s]$, is positive, as in Hopenhayn (1992). We solve this choice with small
Type I extreme value (logit) shocks to the values of staying and closing, with scale $\sigma_\varepsilon$
(Rust 1987). The shocks are a numerical device, not a feature of the economy: on a discrete productivity
grid, a hard cutoff makes exit, entry, and the wage jump when a parameter changes, and the shocks smooth the
choice. With them,

$$V_{j,\iota}(s) = \pi_{j,\iota}(s) + \sigma_\varepsilon \log\big(1 + e^{C_{j,\iota}(s)/\sigma_\varepsilon}\big), \qquad \Pr(\text{stay} \mid s) = \frac{1}{1 + e^{-C_{j,\iota}(s)/\sigma_\varepsilon}},$$

which becomes the cutoff rule $V = \pi + \max\{0, C\}$ as $\sigma_\varepsilon \to 0$. We set $\sigma_\varepsilon = 0.1$;
halving it changes the results little ([Table 8](#tbl8)). New plants pay $c_e$ before they know their type, status,
or productivity, and enter until the expected value of entering equals that cost:

$$\sum_{j} \Pr(j)\Big[e \int V_{j,1}(s)\, d\nu(s) + (1 - e) \int V_{j,0}(s)\, d\nu(s)\Big] = c_e,$$

where $\nu$ is the distribution of productivity $s$ among entrants.

## 4.4. Equilibrium and output {#sec4-4}

For each type $j$ and status $\iota$ the measure of plants is entrants plus survivors:

$$\mu_{j,\iota}(s') = M_e \Pr(j) \Pr(\iota)\, \nu(s') + (1 - \delta) \sum_s \Pr(\text{stay} \mid s)\, P(s' \mid s)\, \mu_{j,\iota}(s),$$

where $M_e$ is the mass of entrants. A stationary equilibrium is a wage $w$, an eligible share $e$, an entry
mass $M_e$, policies, and measures such that plants solve their problem, free entry holds, the Korean labor
market clears at the wage $w$, $\sum_{j,\iota} \int (h + k)\, d\mu_{j,\iota} = N$, and the eligible share
$e$ adjusts so that the E-9 workforce is used, $\sum_{j} \int m \, d\mu_{j,1} = M$ (only eligible plants
hire E-9 workers). Our measure of output nets out the resources the economy uses up:

$$Y^{net} = \int y\, d\mu - \int \big[w \psi (1 + h)^{-\xi} k + c_m \mathbb{1}[m > 0]\big]\, d\mu - \sum_j c_{f,j}\, \mu_j - c_e M_e.$$

Wages are transfers to households and are not subtracted. Korean households' consumption equals net output
less the wages paid to E-9 workers. E-9 workers are outside the model's welfare calculation.

## 4.5. Experiments {#sec4-5}

Each experiment holds $N$ and $M$ fixed and compares steady states ([Table 2](#tbl2)). The **equal limit** keeps the
same eligible plants and replaces the size-based cap with one limit $L$ for all; it removes only the link
to size. The **cap tilt** replaces the schedule with $A\,n^{S}$ for a range of tilts $S$, keeping the same
eligible plants; today's schedule is close to $S = 0.32$. The **permit price** lets any
plant with $h \ge 1$ hire E-9 workers at cost $w + p$, with the permit revenue $pM$ returned to
households. Finally, we vary $M$ under today's rules.

|  | Who may hire E-9 workers | How many | Clears the E-9 market |
|:------------|:-------------------------|:---------------------|:---------------------|
| Today | Eligible plants (share $e$) | Up to $q(h + k)$ | $e$ |
| Equal limit | The same eligible plants | Up to $L$, same for all | $L$ |
| Cap tilt | The same eligible plants | Up to $A\,n^S$ | $A$ |
| Permit price | Any plant | Any number, at $w + p$ | $p$ |

: Table 2: Allocation experiments.

We solve the model by value iteration on a grid of 320 points for core workers and 201 for manual work,
with extra points just past every cap step so plants can bunch at the steps. Productivity uses 24 Pareto
nodes for $x$ and 11 Tauchen nodes for $z$. The wage solves free entry and the eligible share (or $p$, $L$,
$A$) solves the E-9 market condition, both by Brent's method. [Section 7.3](#sec7-3) compares the results on a
finer grid.

# 5. Calibration {#sec5}

We set 8 parameters outside the model ([Table 3](#tbl3)) and choose the remaining
10 to minimize the sum of squared percentage gaps between 12
model moments and their data counterparts, with equal weights ([Table 4](#tbl4)). Census, exit, and 2024 E-9 moments
are computed under the 2024 caps and E-9 workforce; survey, Lee–Peri–Yang, and 2019 E-9 moments under the
2019 caps and workforce, the rules those firms faced. The search is a local random search from our
previous calibration followed by a Nelder–Mead refinement; [Appendix D](#appD) reports the search and the checks on it.

| Parameter | Value | Source |
|:----------------------------------|----------:|:----------------------------------------|
| Returns to scale, $\alpha$ | 0.67 | Asturias, Hur, Kehoe, and Ruhl (2023) |
| Pareto tail, $\gamma$ | 4.221 | Census 2024 size tail of plants with 50+ workers, $\zeta/(1-\alpha)$ |
| Substitution core/manual, $\rho$ | 0.3333 | Elasticity 1.5, Ciccone and Peri (2005) |
| Premium slope, $\xi$ | 0.5 | Survey: unfilled Korean manual hires by size (slope −0.50) |
| Exogenous exit, $\delta$ | 0.006 | Statistics Korea: exit of firms with 50+ workers, 2024 |
| Persistence, $\rho_s$ | 0.8975 | Our earlier calibration to Korea's size distribution |
| Discount factor, $\beta$ | 0.96 | Standard annual value |
| Exit taste shock, $\sigma_\varepsilon$ | 0.1 | Numerical smoothing of the exit choice (Rust 1987) |

: Table 3: Parameters set outside the model.

| Parameter | Value | Most informative target |
|:----------------------------------------|----------:|:----------------------------------------|
| EPS fixed cost, $c_m$ | 0.954 | E-9 workers per EPS plant, 2024 |
| Premium level, $\psi$ | 2.887 | Plants with 50+ workers |
| Manual weight, light, $\lambda_A$ | 0.031 | Workers at EPS firms (weakly identified; see [Section 7.3](#sec7-3)) |
| Operating cost, light, $c_{f,A}$ | 0.701 | Plants with 50+ workers |
| Manual weight, manual-intensive, $\lambda_B$ | 0.638 | Workers at EPS firms |
| Operating cost, manual-intensive, $c_{f,B}$ | 2.140 | Plants with 50+ workers |
| Share manual-intensive, $\pi_B$ | 0.303 | Plants with 50+ workers |
| Shock s.d., $\sigma_s$ | 0.148 | Plants using EPS |
| Entry cost, $c_e$ | 14.239 | Exit rate |
| Entrants' productivity shift, $z_0$ | 1.281 | Plants with 50+ workers |

: Table 4: Calibrated parameters. The last column is the target whose model value moves most with the parameter ([Section 7.3](#sec7-3)).

The returns to scale follow Asturias, Hur, Kehoe, and Ruhl (2023), who calibrate the same technology for
Korea, and the Pareto tail is set so that the model's employment tail matches the census tail exponent
$\zeta$ of plants with 50 or more workers, $\gamma = \zeta / (1 - \alpha)$. The slope of the Korean
premium, $\xi$, comes from the survey: the share of planned Korean manual hires left unfilled falls with
firm size with an elasticity of about one half. Its level, $\psi$, is calibrated, mainly to the size of EPS
firms and the E-9 share of their workforce. A plant with no core Korean workers pays
3.89 times the wage for a Korean manual worker and one with 150 core workers 1.23 times.

[Table 5](#tbl5) reports the fit (loss 0.172). The model matches the size distribution, how many plants use EPS,
and how many E-9 workers they employ in both years. With 10 parameters for 12 targets the fit is
not exact. The largest gaps are the share of young plants (−28 percent) and
the size of EPS firms (−16 percent). For the first, the census share is above what a stationary economy can have, and too few of the model's entrants survive their first year (see below); for the second,
the model has more very small EPS users than the 2019 EPS survey ([Appendix G](#appG)). Every other target is within
14 percent. These gaps come from the model rather than from the search: searching further from our solution until it settles lowers the loss only from 0.1721 to 0.1720; at that point the permit price raises net output by 0.93 percent (against 0.99 percent) and the equal limit changes it by +0.006 percent, so the results do not hinge on where the search stops.
Weighting the two largest gaps four times as heavily brings them to −13 percent and −6 percent but moves the exit rate to +23 percent and raises the equal-weight loss to 0.226; the permit price then raises net output by 0.92 percent and the equal limit changes it by −0.004 percent, so we keep the equally weighted calibration. Before we targeted the age moments, with $z_0 = 0$,
the model had 10.7 percent of plants aged 0 to 4 (−60 percent against the census)
and their relative size was 0.37 (−39 percent); [Section 7.1](#sec7-1) reports that version.

The young-plant gap has two sources. First, the census share is higher than a stationary economy can
produce. With Statistics Korea's survival rates for new manufacturing firms (69.9 percent still active after one
year, 44.9 percent after five) and the 6.6 percent exit rate, which equals the entry rate in a
steady state, 21.7 percent of firms would be aged 0 to 4. The number of manufacturing plants also grew
16 percent between the 2019 and 2024 censuses, and a growing population has more young plants than a
stationary one. Second, too few of the model's entrants survive: 51 percent are still active after one year
and 28 percent after five (bottom of [Table 5](#tbl5)). Entrants learn their permanent productivity $x$ at once, and
those with low $x$ leave after their first year, so exit is concentrated among the youngest plants; without the age targets only
17 percent of entrants last a year. Against the stationary benchmark, the model's share of young plants is
−12 percent rather than −28 percent.

| Moment | Data | Model | Source |
|:--------------------------------------|----------:|----------:|:----------------------|
| Average plant size | 8.14 | 8.14 | Census 2024 |
| Plants with 1–4 workers | 71.3% | 72.8% | Census 2024 |
| Plants with 50+ workers | 2.1% | 2.2% | Census 2024 |
| Exit rate | 6.6% | 7.4% | Statistics Korea |
| Plants aged 0–4 | 26.5% | 19.2% | Census 2024 |
| Size of plants aged 0–4 ÷ all plants | 0.60 | 0.65 | Census 2024 |
| Plants using EPS | 7.9% | 7.3% | Ministry ÷ census |
| E-9 share at EPS firms | 36.9% | 32.6% | Lee, Peri, and Yang |
| Workers at EPS firms | 20.78 | 17.56 | Lee, Peri, and Yang |
| Share of the 2019 cap used | 62.4% | 53.8% | EPS survey 2019 |
| E-9 workers per EPS plant, 2019 | 4.58 | 4.75 | Ministry |
| E-9 workers per EPS plant, 2024 | 5.39 | 5.88 | Ministry |
| *Not targeted* |  |  |  |
| New firms alive after 1 year | 69.9% | 50.6% | Statistics Korea |
| New firms alive after 5 years | 44.9% | 27.7% | Statistics Korea |
| Average plant size, 2019 | 9.25 | 8.08 | Census 2019 |
| Plants with 1–4 workers, 2019 | 62.5% | 72.8% | Census 2019 |
| Plants with 50+ workers, 2019 | 2.4% | 2.1% | Census 2019 |
| Plants using EPS, 2019 | 8.9% | 7.5% | Ministry ÷ census 2019 |
| Median use of the 2019 cap | 60% | 48% | EPS survey 2019 |
| EPS users at or above the 2019 cap | 18% | 10% | EPS survey 2019 |
| Closure response to losing E-9 workers | 0.152 | 0.006 | Lee, Peri, and Yang |

: Table 5: Targeted moments (top) and checks against data the model was not fit to (bottom).

**Untargeted checks.** The bottom of [Table 5](#tbl5) compares the model with data it was not fit to. Some it
matches roughly: the share of plants using EPS in 2019, and the survey's cap use, whose mean is targeted but
whose spread is not ([Figure 1](#fig1)). Only 1.7 percent of E-9 users are at
their 2024 cap, consistent with Fact 3. Others it misses, for reasons we can name. Too few new firms survive their first years, as explained above. It has too few firms far
below the cap, because the fixed cost of using EPS keeps very small users out. It holds technology fixed
between 2019 and 2024, so it cannot reproduce the fall in average plant size between the two censuses. And EPS users in the model almost never close, so it misses the closure response that Lee, Peri, and Yang
(2026) estimate ([Appendix G](#appG)).

# 6. Results {#sec6}

## 6.1. The size link {#sec6-1}

Replacing the size-based cap with one limit for every eligible plant, $L = 47$ E-9 workers, changes net
output by 0.021 percent and Korean households' consumption by 0.022 percent. Under
the 2019 caps the change is −0.004 percent. The reason is that caps rarely bind. A manual-intensive
plant wants about 0.51 E-9 workers per core Korean worker; the 2024 cap binds only for plants with
more than about 69 core Korean workers, and few eligible plants are that large ([Figure 4](#fig4)).

![Figure 4. E-9 workers a manual-intensive plant wants against the 2019 and 2024 legal caps, by core Korean workers.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_why_caps.png){#fig4 width=6.3in}

Reshaping the schedule does not change this conclusion ([Figure 5](#fig5)). Tilting the cap toward small plants or
toward large ones, with the same eligible plants and E-9 workforce, moves net output by between
−0.15 percent and +0.04 percent; the best tilt we tried, $S = -0.5$, gains 0.04 percent. Steep tilts toward large plants lose output because they squeeze the small plants that
gain most from E-9 workers.

![Figure 5. Change in net output against the tilt S of the cap schedule (cap = A·n^S), same eligible plants and E-9 workforce.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_tilt.png){#fig5 width=6.3in}

## 6.2. Access {#sec6-2}

Letting any plant hire E-9 workers at a permit price changes the allocation more. The price that uses
exactly the E-9 workforce ([Appendix B.4](#appB-4)) is 44 percent of the wage. Net output rises by 0.99 percent,
gross output by 0.37 percent, the number of plants by 2.2 percent, and Korean households'
consumption by 1.08 percent. E-9 workers move away from the largest plants, which can hire
Koreans at little extra cost, toward mid-sized plants where Korean manual workers are scarcest. Plants
with 10 to 29 core Korean workers employ 32 percent of E-9 workers today and
63 percent under the price. [Table 6](#tbl6) follows three eligible manual-intensive
plants: the largest replaces its E-9 workers with Korean manual workers, for whom it pays little extra.

| Eligible manual-intensive plant | E-9 workers: today → price | Korean manual workers: today → price |
|:-------------------------------|--------------------------:|------------------------------------:|
| Small (10th percentile) | 0 → 0 | 0 → 0 |
| Median | 2 → 0 | 0 → 0 |
| Top 1 percent | 40 → 0 | 0 → 39 |

: Table 6: Hiring of three eligible manual-intensive plants today and under the permit price.

The gain is the extra
cost of Korean manual workers that E-9 workers save. If that cost were higher pay rather than a real cost,
the gain would be −0.14 percent; Facts 5 and 6 are why we treat it as a real cost.

The permit price works like auctioning the licenses of an import quota: the number of E-9 workers stays
fixed, but the scarcity rent that eligible plants now receive for free goes to households as permit revenue.
Korean households' consumption rises by 1.08 percent. The returned revenue is worth
1.87 percent of their consumption; the Korean wage falls by 1.06 percent, which costs
0.82 percent, because the fee lowers the value of entering and free entry then requires a lower
wage; and profits net of the fees barely change (0.02 percent). The revenue is a transfer
within Korea and does not enter net output: the 0.99 percent gain in net output is the saved
hiring cost.

Access, not the price, does the work. [Table 7](#tbl7) opens the permit market only to a random share $a$ of new plants.
With today's eligible share ($a$ = 23 percent), replacing the caps with a price changes net output
by +0.09 percent. The gain rises with access, to +0.33 percent at 30 percent
and +0.75 percent at half of all plants, and reaches +0.99 percent when every plant may buy.
Below today's share, the plants with access do not want all E-9 workers even at a zero price, and part of
the workforce goes unused.

| Plants that may buy permits | Permit price ÷ wage | E-9 workforce used | Net output | Korean consumption |
|:------------------------------|-------------------:|------------------:|----------:|------------------:|
| 8.0% | 0.00 | 42% | −3.95% | −1.64% |
| 16.1% | 0.00 | 86% | −1.07% | −0.51% |
| 23.3% (today's eligible share) | 0.08 | 100% | +0.09% | +0.11% |
| 30.0% | 0.16 | 100% | +0.33% | +0.37% |
| 50.0% | 0.29 | 100% | +0.75% | +0.81% |
| 100.0% | 0.44 | 100% | +0.99% | +1.08% |

: Table 7: Permit price with access limited to a random share of new plants (2024 caps baseline, same E-9 workforce).

This matters for how the model is read. All targets are manufacturing data, so "any plant" means any
manufacturing plant: the model has no other sector. If it were read as a model of the whole economy, open
access should be limited to manufacturing's share of plants, 8.0 percent of
establishments or 16.1 percent of workers in 2024; but both are below the share of new plants that
are eligible today, which the manufacturing data require. We therefore read the model as one of
manufacturing, and all percentages as percent of manufacturing output. A separate non-manufacturing sector
drawing on the same Korean workers would let Korean workers leave manufacturing when its wage falls; we leave
it for future work.

## 6.3. Quantity {#sec6-3}

Under today's rules, 25 percent more E-9 workers would raise net output by 1.6 percent and Korean
households' consumption by 0.6 percent; the difference is the E-9 workers' wages. The caps are
unchanged: the extra workers are used because the eligible share rises, from 23.3 percent to
29.0 percent of new plants, so this experiment widens access rather than raising a quota. Because
the quota went unfilled in 2024 and 2025, more E-9 workers would require more plants able to use them, not
only a larger quota. [Figure 6](#fig6) puts the experiments side by side.

![Figure 6. Change in net output and Korean households' consumption under each experiment.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_summary.png){#fig6 width=6.3in}

# 7. Robustness {#sec7}

## 7.1. Parameters and targets {#sec7-1}

For each externally set parameter we take an alternative value and refit all free parameters to the same
targets, so that the result reflects the assumption rather than a worse fit ([Table 8](#tbl8)). We also refit the
model without the two Ministry targets ([Appendix F](#appF) gives the refitted parameters), at two other values of productivity persistence, and
without the two age targets. Across these alternatives the equal limit never moves net output by more than 0.06 percent, while the permit-price gain ranges from +0.04 percent to +2.93 percent. The gain is largest with a flatter premium schedule and smallest when E-9 workers are less productive.

| Alternative (all free parameters refit) | Fit loss | Equal limit | Permit price |
|:----------------------------------------|----------:|-----------:|------------:|
| Baseline | 0.172 | 0.021% | 0.99% |
| Premium slope ξ = 0.22 (firm-weighted survey slope) | 0.178 | −0.021% | 2.93% |
| Elasticity core/manual 1.4 | 0.157 | −0.004% | 0.28% |
| Elasticity core/manual 2.0 | 0.173 | 0.007% | 1.01% |
| Exogenous exit δ = 0.3% | 0.185 | 0.022% | 1.03% |
| Pareto tail from the census CCDF slope | 0.164 | 0.015% | 0.94% |
| E-9 workers 86% as productive, full cost | 0.179 | −0.012% | 0.72% |
| E-9 workers 74% as productive, full cost | 0.247 | 0.000% | 0.04% |
| Exit taste shock σε = 0.05 | 0.176 | 0.019% | 0.98% |
| Returns to scale α = 0.62 | 0.169 | 0.029% | 0.67% |
| Returns to scale α = 0.72 | 0.162 | −0.026% | 0.87% |
| Without the Ministry targets | 0.148 | 0.021% | 0.97% |
| Persistence ρs = 0.80 | 0.238 | 0.014% | 1.09% |
| Persistence ρs = 0.95 | 0.145 | −0.007% | 0.80% |
| Without the age targets, $z_0 = 0$ (loss on the other ten targets) | 0.060 | −0.064% | 0.67% |

: Table 8: Robustness with recalibration.

**Young plants.** Without the shift $z_0$, entrants draw $z$ from its stationary distribution and the model has far too few young plants (10.7 percent aged 0 to 4, against 26.5 percent in the census), and they are too small (0.37 of the average size, against 0.60). A natural fix is to have entrants start below the mean, so that $z$ rises over their first years (half-life 6.4 years at $\rho_s = 0.8975$) and young plants grow. In our model this moves both age moments the wrong way: with entrants one standard deviation below the mean, 9.0 percent of plants are aged 0 to 4 and their relative size is 0.27, because entrants that start lower exit at once and the survivors are small. Freeing $z_0$ without the age targets does not improve the fit to the other ten targets (loss 0.064 against 0.060), so those targets do not pin it down. With the age targets, $z_0 = 1.28$: entrants start above the incumbents' mean, more of them survive their first years, and young plants are more numerous and closer to the average size. The cost is a higher exit rate (7.4 percent against 6.6 percent). Without the age targets the permit price raises net output by 0.67 percent (baseline 0.99 percent) and the equal limit changes it by −0.064 percent (baseline 0.021 percent), so the ranking of the two policies does not depend on how young plants are modeled.

## 7.2. Model assumptions {#sec7-2}

[Table 9](#tbl9) relaxes assumptions of the model itself, holding the other parameters at their baseline values:
redrawing eligibility over time, imperfect substitution between Korean and E-9 manual workers, cap uplifts,
tighter caps, and a smaller or larger E-9 workforce. The equal limit never matters much; tighter caps make
more plants hit them, but caps that tight are inconsistent with the survey's cap use. The E-9 productivity
assumption matters a great deal for the access gain: with E-9 workers 74 percent as productive as Koreans at their
full cost, the gain falls to 0.27 percent with the other parameters at their
baseline values, and to 0.04 percent when the model is refit to the same targets ([Table 8](#tbl8)). In the survey,
firms rate E-9 workers at 87 to 96 percent of a Korean worker after their first year.

| Alternative model assumption | Equal limit | Permit price | Users at 2024 cap |
|:----------------------------------------|-----------:|------------:|-----------------:|
| Eligibility redrawn every three years | 0.020% | 0.90% | 2.0% |
| Imperfect substitutes, η = 0.95 | 0.010% | 0.97% | 2.0% |
| Caps × 1.2 (industry and regional uplifts) | −0.011% | 0.99% | 1.3% |
| Caps × 0.5 | 0.000% | 0.81% | 5.3% |
| E-9 workforce × 0.5 | 0.007% | 0.57% | 1.8% |
| E-9 workforce × 2 | −0.009% | 1.25% | 1.8% |

: Table 9: Alternative model assumptions (other parameters at baseline).

## 7.3. Identification and numerical accuracy {#sec7-3}

The Jacobian of the targets with respect to the free parameters ([Appendix D](#appD)) has full rank (10 of 10), but its condition number is 1,015. Almost all of this comes from one parameter, the weight of manual work in light plants, $\lambda_A$: a 1 percent change in it moves no target by more than 0.02 percent. With it held fixed, the condition number is 142. The permit-price gain itself is too uneven on the productivity grid for local sensitivity measures of the kind in Andrews, Gentzkow, and Shapiro (2017): its derivative with respect to several parameters changes sign when the step goes from 1 to 10 percent. We therefore report what larger changes do. Changing one free parameter at a time by 10 percent in either direction moves the gain between 0.78 percent and 1.29 percent, so it is a range rather than a point, as in the refitted alternatives of [Table 8](#tbl8). For the calibration without the age targets, calibrations started from random points ([Appendix D](#appD)) end at worse fits (losses 0.075 to 0.198, against 0.060) but at different parameters, and their permit-price gains range from 0.44 percent to 5.68 percent, while the equal limit stays within 0.06 percent. The targets therefore support the ranking of the two reforms more firmly than the size of the access gain. On a finer productivity grid (36 Pareto and 15 Tauchen nodes) the permit-price gain is 0.93 percent instead of 0.99 percent, and the equal limit 0.000 percent instead of 0.021 percent: the baseline grid slightly overstates the access gain, and the equal-limit effect is within numerical error of zero. At the permit price that clears the market, some plants are indifferent; we split them so that E-9 use equals $M$ exactly ([Appendix B.4](#appB-4)).

# 8. Policy Implications and Limitations {#sec8}

Four implications follow. First, raising or reshaping the size-based caps is a weak lever: few plants are
at their cap, and the 2023 reform, which more than doubled the caps of small plants, barely changed E-9
employment per workplace. Second, reforms should focus on who can use EPS: the eligibility rules, the
Korean recruitment requirement, the points system, and the paperwork of hosting foreign workers. These rules
have a purpose, protecting Korean workers' jobs ([Section 2](#sec2)), and the model shows the trade-off: under the
permit price, Korean manual employment in manufacturing falls by 8 percent,
as Korean workers move into core jobs at a 1.1 percent lower wage. Policy would need to weigh that
cost against the output gain; the returned permit revenue is one way to offset it. Third, a
priced permit, such as a levy or an auction with the revenue returned, would send workers to the plants
that value them most; in our model it raises net output by 0.99 percent with the same E-9 workforce.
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

# 9. Conclusion {#sec9}

Korea ties the number of foreign workers a manufacturer may employ to its size. The data and our model agree
that this link is not where output is lost: caps rarely bind, a large increase in caps barely changed E-9
employment, and removing the size link changes net output by 0.02 percent. What matters is access.
Allocating the same foreign workers to any plant willing to pay for them raises net output by
0.99 percent, and expanding their number helps only if more plants can use them. Debates over the
EPS should focus on who can use the program rather than on the size schedule.

**Replication package and presentations.** The code, the model results, and the steps that rebuild every table and figure are at
<https://github.com/kimmireu0921/Topics-In-Macroeconomics> (survey and census microdata are not included, under the MDIS terms of use).
The final version of our presentation is at <https://claude.ai/artifact/15ENfEoXZsK8TApxN9TK7r>, and all of our presentations in
the course, by date, are at <https://claude.ai/artifact/232yGbzBu7EdLqBGKQZ3jE>.

# References {#references}

Act on the Employment of Foreign Workers (외국인근로자의 고용 등에 관한 법률). Articles 1, 4, 6, and 8 (text of
Act No. 13908, 2016).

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

Ministry of Employment and Labor. 2022. "장기근속 숙련 외국인근로자는 더 오래 함께 일한다 (고용허가제 개편방안
발표)" [EPS reform plan]. Press release, December 29.

Ministry of Employment and Labor. 2023. "'23년도 4회차 외국인근로자 고용허가 신청부터 사업장별 고용허용 한도가
2배로 확대됩니다" [Caps doubled from the fourth round of 2023]. Press release, September 1.

Ministry of Employment and Labor. 2025. "내년도 비전문 외국인력 19.1만명 도입 추진" [191,000 non-professional foreign
workers to be admitted next year]. Press release, December 22.

Ministry of Employment and Labor. 2026. "'26년 5회차 신규 고용허가 신청 안내" [Applications for the fifth round of
2026]. Notice, Seoul Bukbu office, November 13.

Restuccia, D., and R. Rogerson. 2008. "Policy Distortions and Aggregate Productivity with Heterogeneous
Establishments." *Review of Economic Dynamics* 11 (4): 707–20.

Rust, J. 1987. "Optimal Replacement of GMC Bus Engines: An Empirical Model of Harold Zurcher."
*Econometrica* 55 (5): 999–1033.

Suwon City. n.d. "외국인 근로자 고용지원" [Support for hiring foreign workers]. Business support portal
(accessed December 8, 2026).

**Data.** MDIS business census (전국사업체조사) 2024; KDI–World Bank EPS survey 2019; Ministry of Employment
and Labor, reply to our disclosure request (November 30, 2026); Statistics Korea, business demography
(기업생멸행정통계), October 2026 release; Ministry of Employment and Labor, occupational labor force survey at
establishments (직종별사업체노동력조사), first half of 2026.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# Appendix A. Data {#appA}

This appendix lists every sample rule and every number the model takes from the data.

## A.1. Business census {#appA-1}

The 2024 business census (MDIS, 전국사업체조사) lists 509,467 manufacturing plants (KSIC section C). The public
file hides the headcount of 68,646 of them (13.5 percent) and reports only the number of digits:
1 to 9 workers (60,820 plants), 10 to 99 (7,267), 100 to 999
(538), 1,000 to 9,999 (19), and 10,000 or more
(2). We keep these plants and give each the average size, and the shares with 1 to 4 and
50 or more workers, of the plants in the same band whose headcount is shown. [Table A1](#tblA1) compares the result with
dropping them.

|  | With hidden headcounts imputed (used) | Shown headcounts only |
|:-----------------------|-------------------------------------:|---------------------:|
| Plants | 509,467 | 440,821 |
| Average size (workers) | 8.14 | 8.24 |
| Plants with 1–4 workers | 71.3% | 70.8% |
| Plants with 50+ workers | 2.10% | 2.16% |
| Workers, total | 4,147,204 | — |

: Table A1: Census 2024, manufacturing: effect of the hidden headcounts.

The census counts everyone who works at the plant, including foreign workers. The E-9 share of manufacturing
workers in the model, 5.26 percent for 2024 and 4.42 percent for 2019,
divides the Ministry's count of E-9 workers by the census total (4,147,204 and 4,077,317). Plant age is the
census year minus the founding year; the 68,646 plants with a hidden headcount also have no founding
year in the file, so the age shares use the other 440,821. The plant count rose from
440,766 in 2019 to 509,467 in 2024, mostly among plants with 1 to 4 workers (62.5 percent to
71.3 percent of plants). The model has one plant distribution, calibrated to 2024.

In the model, plants with fewer than five workers are compared with the census share of plants with 1 to 4
workers. Model labor is continuous, so this group includes plants that hire less than one worker.

## A.2. EPS survey {#appA-2}

The KDI–World Bank survey of 2019 covers 772 manufacturing firms, all of which employ at least one E-9 worker. We
use the replication file of Dong, Lee, and Yang (2024). Cap use is the number of E-9 workers at the firm divided by its 2019
base cap, which we compute from the firm's number of listed Korean workers with the schedule in [Table 1](#tbl1). No firm is dropped from
the cap-use statistics. A firm wants more E-9 workers if it reports a positive number when asked how many more it would hire
with no limit. [Table A2](#tblA2) reports cap use by size, under the 2019 caps and, for the same 2019 workforce, under the 2024 caps.

| Listed Korean workers | Firms | E-9 workers per firm | Mean use of 2019 cap | At or above 2019 cap | Want more | Mean use of 2024 cap |
|:---------------------|----------:|--------------------:|--------------------:|--------------------:|----------:|--------------------:|
| 0–5 | 298 | 3.2 | 64% | 19% | 38% | 26% |
| 6–10 | 161 | 4.1 | 59% | 12% | 48% | 23% |
| 11–30 | 227 | 6.1 | 61% | 18% | 47% | 22% |
| 31–50 | 40 | 7.2 | 60% | 15% | 48% | 24% |
| 51–100 | 30 | 11.1 | 74% | 30% | 47% | 32% |
| 101–300 | 16 | 13.9 | 58% | 25% | 56% | 29% |
| All | 772 | 5.0 | 62% | 18% | 44% | 25% |

: Table A2: EPS survey: use of the legal cap by number of Korean workers.

::: {custom-style="Table Note"}
Source: KDI–World Bank EPS survey 2019; authors' calculations.
:::

Cells above 50 Korean workers are small, so we do not build targets on them. Timing matters little: with the August count
of Korean workers instead of the listed count, 18.5 percent of firms are at or above their cap instead of
17.6 percent.

The hiring statistics (Facts 5 and 6, and the premium slope $\xi$) use the survey's question on Korean workers the firm planned to hire
and hired last year. Manual jobs are production and elementary jobs; core jobs are managers, professionals, and clerical staff. The
unfilled share of a size group is one minus total hires over total planned hires, among firms that planned at least one hire. Firms
with no Korean workers are left out, which leaves 751 of the 772 firms. Regressing the log unfilled share of the five
size groups on the group mean of $\log(1 + n)$ gives −0.50, our $\xi$. Giving each firm
equal weight within its group gives −0.22, which we use as a robustness value.
Both slopes rest on five points.

| Korean workers | Firms | Planned a manual hire | Manual hires unfilled | Same, firms weighted equally | Core hires unfilled | Korean ÷ E-9 wage, median |
|:--------------|----------:|---------------------:|---------------------:|----------------------------:|-------------------:|-------------------------:|
| 1–5 | 277 | 137 | 56% | 49% | 26% | 1.12 |
| 6–10 | 161 | 100 | 44% | 42% | 30% | 1.12 |
| 11–30 | 227 | 152 | 39% | 41% | 12% | 1.12 |
| 31–50 | 40 | 32 | 19% | 26% | 0% | 1.12 |
| 51+ | 46 | 37 | 11% | 25% | 4% | 1.07 |

: Table A3: EPS survey: planned Korean hires left unfilled, and relative wages.

::: {custom-style="Table Note"}
Source: KDI–World Bank EPS survey 2019; authors' calculations.
:::

## A.3. Ministry data {#appA-3}

The Ministry of Employment and Labor answered our disclosure request on November 30, 2026. It gave year-end E-9 workplaces and
workers by industry, the manufacturing quota, permits applied for and issued, workplace changes, the cap schedules with their
uplifts, and regional tables. Manufacturing is KSIC section C and includes the shipbuilding row the Ministry lists separately.
Workplaces with E-9 workers are tracked only from 2019. [Table A4](#tblA4) gives the series behind Figures 2 and 3.

|  | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|:----------------------|----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| E-9 workplaces | 39,343 | 36,457 | 34,457 | 36,650 | 39,049 | 40,420 | 40,910 |
| E-9 workers | 180,335 | 146,017 | 129,406 | 163,055 | 197,937 | 217,999 | 224,910 |
| Workers per workplace | 4.58 | 4.01 | 3.76 | 4.45 | 5.07 | 5.39 | 5.50 |
| Permits issued ÷ quota | 99% | 61% | 66% | 96% | 113% | 58% | 42% |

: Table A4: Manufacturing E-9 workplaces, workers, and use of the quota.

::: {custom-style="Table Note"}
Source: Ministry of Employment and Labor (November 30, 2026).
:::

The Ministry does not hold, and so could not give, E-9 data by plant size, the share of the cap that plants use, the number of
plants at their cap, applications by size, exits of plants with and without E-9 workers, recruitment of Koreans before applying, or
pay. These would be the natural tests of the model.

## A.4. Other sources and units {#appA-4}

Lee, Peri, and Yang (2026) report the mean E-9 share and size of 761 EPS firms in their descriptive statistics; the model computes both the same way,
over E-9 users under the 2019 caps. The exit rate is for enterprises, not plants, and for all manufacturing; a multi-plant enterprise
exits only when all its plants do, so the two rates can differ. A workplace in the Ministry data and a plant in the census may
also not be the same unit. The share of plants using EPS, 7.9 percent, inherits this.

![Figure A1. Workplaces with E-9 workers by region, end of 2025, all industries (Gwangju and Jeollanam-do reported together). Source: Ministry reply (November 30, 2026), annex 2.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_map.png){#figA1 width=3.6in}

# Appendix B. Model and Computation {#appB}

## B.1. Assumptions {#appB-1}

[Table A5](#tblA5) lists the model's assumptions and where each is relaxed or tested.

| Assumption | Why | Relaxed or tested |
|:----------------------------------------|:----------------------------------------|:----------------------------------------|
| Eligibility is random and permanent | Stands in for the points ranking and the eligibility rules | Redrawn over time, [Table 9](#tbl9) |
| Korean and E-9 manual workers are perfect substitutes | Same jobs at the same firm in the survey | Imperfect substitutes, [Table 9](#tbl9) |
| An E-9 worker is as productive as a Korean and costs $w$ | Survey: 87 to 96 percent after the first year | 86 and 74 percent, [Table 8](#tbl8) |
| The extra cost of Korean manual workers is a resource cost | Unfilled jobs, not higher pay (Facts 5 and 6) | Treated as pay, [Section 6.2](#sec6-2) |
| One base cap schedule; no industry or regional uplifts | The survey does not say which firms have them | Caps 1.2 times the base, [Table 9](#tbl9) |
| Permanent Pareto productivity with an AR(1) shock | Size tail of the census | Other tail, persistence, [Table 8](#tbl8) |
| Entrants' AR(1) draw is shifted by $z_0$ standard deviations | Share and size of young plants in the census | $z_0 = 0$ without the age targets, [Section 7.1](#sec7-1) |
| Korean labor supply is fixed; wages clear one market | Keeps the experiments about allocation | Limitation, [Section 8](#sec8) |
| E-9 workers do not choose plants | Workplace changes need approval | Limitation, [Section 8](#sec8) |

: Table A5: Assumptions.

## B.2. The plant's choice set {#appB-2}

A plant chooses $(h, \ell)$ from a grid of 320 log-spaced values of $h$ from 0.25 to 20,000 (plus 0, 1, every cap step, and a
point just past it) and 200 log-spaced values of $\ell$ from 0.05 to 15,000 (plus 0). For every $h$ we add the points where all
Korean workers $n = h + k$ are just past each cap step, or just under 300, with E-9 workers at the cap, so plants can sit exactly at
the steps. At each $(h, \ell)$ the largest $m$ allowed is the solution to $m \le q(h + \ell - m)$, found by bisection because giving up
one E-9 worker adds one Korean worker, which can only raise the cap. It does not depend on prices and is computed once. An E-9
worker costs less than a Korean manual worker, so a plant that uses EPS uses the largest $m$ it is allowed, up to $\ell$, and uses EPS at
all only if that saves more than $c_m$. A point can be optimal at some $s$ only if no cheaper point produces as much, and we search
only over those.

## B.3. Solution steps {#appB-3}

1. Guess the variable that clears the E-9 market: $e$ today, $L$ for the equal limit, $A$ for a cap tilt, or $p$ for the permit price.
2. Guess the wage. Solve each plant's static problem, then iterate on the value function from $\max(\pi, 0)$ until the largest change
is below $10^{-9}$.
3. Find the wage at which expected entry value equals $c_e$, by Brent's method on $\log w$ (tolerance $10^{-9}$).
4. Find the stationary measure by solving the linear system $\mu = \nu + (1 - \delta) P' (\text{stay} \cdot \mu)$ for one entrant, and set
$M_e$ so that Korean labor demand equals $N = 1$.
5. Compute E-9 use and find the clearing variable by Brent's method.

Productivity uses 24 log-spaced Pareto nodes up to the $1 - 10^{-4}$ quantile, each with its exact probability, and 11 Tauchen nodes
for $z$ over three standard deviations. Eligible and ineligible plants of each type are solved separately.

## B.4. Clearing the E-9 market {#appB-4}

Under today's rule and the equal limit a value of $e$ or $L$ uses exactly $M$ E-9 workers. Under the permit price, and
under some cap tilts, E-9 demand jumps: many grid plants share the same productivity and switch at the same price. At the clearing
price of 0.4122, E-9 use is 0.8 percent above $M$ if the indifferent plants use EPS and 4.5 percent below $M$
if they do not. In equilibrium they split so that E-9 use equals $M$. We compute both sides of the jump and mix them in the
proportion that does this. Aggregates are linear in the measure of plants and the wage is the same on both sides, so the mix is
exact.
On the finer grid of [Section 7.3](#sec7-3) the jump is close to zero.

# Appendix C. The Baseline Economy {#appC}

This appendix describes today's economy before any experiment: who hires what, who uses EPS, and who is at the cap.

## C.1. Hiring by productivity {#appC-1}

[Figure A2](#figA2) shows the hiring of manual-intensive plants. A small eligible plant does its little manual work
with Koreans. Above a threshold it uses EPS and fills all its manual work with E-9 workers until its cap binds; only then does it add Korean
manual workers. A plant without access does the manual work
with Koreans and hires a different mix. On the model's grid, the smallest eligible plant that uses EPS has 3.7
core workers: below that the saving does not cover the fixed cost $c_m$.

![Figure A2. Hiring of manual-intensive plants by productivity, 2024 caps, with and without access to EPS.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/../../paper/figA_policy.png){#figA2 width=6.3in}

## C.2. Who uses EPS {#appC-2}

Light plants do almost no manual work and never use EPS, whether eligible or not. Among eligible manual-intensive plants, 75 percent
use EPS. The eligible share of entrants, 23.3 percent, sets 7.3 percent of all plants as users; 27 percent of all
plants would use EPS today if they were eligible, so 27 percent of them have access. In the model the rest are the plants without access.

| Plants | Share of plants | Share using EPS | Average size | Exit rate |
|:------------------------------|---------------:|---------------:|------------:|----------:|
| Light, eligible | 15.4% | 0% | 4.1 | 7.8% |
| Light, not eligible | 50.5% | 0% | 4.1 | 7.8% |
| Manual-intensive, eligible | 9.7% | 75% | 16.1 | 5.4% |
| Manual-intensive, not eligible | 24.5% | 0% | 15.9 | 7.0% |

: Table A6: Plants by type and eligibility, 2024.

## C.3. Who is at the cap {#appC-3}

[Table A7](#tblA7) reports EPS use by number of Korean workers under the 2019 and 2024 caps. Under the 2024 caps no user with 50 or fewer
Korean workers is above 90 percent of its cap. Users with 51 to 100 Korean workers are at or near it, and every user with 101 to 300 is at it.
Plants with 101 to 300 Korean workers employ 10 percent of E-9 workers, so a binding cap affects few of them. In the 2019 economy the cap binds from fewer
workers, and 10 percent of users are at it, against 1.7 percent in 2024.

| Korean workers | Plants | Use EPS, 2024 | E-9 workers, 2024 | Mean cap use, 2024 | At cap, 2024 | Use EPS, 2019 | Mean cap use, 2019 | At cap, 2019 |
|:--------------|----------:|-------------:|-----------------:|------------------:|------------:|-------------:|------------------:|------------:|
| 1–5 | 64.8% | 6% | 15% | 13% | 0% | 6% | 35% | 0% |
| 6–10 | 11.2% | 14% | 15% | 22% | 0% | 15% | 56% | 0% |
| 11–30 | 9.4% | 16% | 31% | 31% | 0% | 18% | 81% | 17% |
| 31–50 | 2.0% | 13% | 12% | 64% | 0% | 12% | 100% | 100% |
| 51–100 | 1.2% | 19% | 17% | 90% | 21% | 12% | 100% | 100% |
| 101–300 | 0.6% | 12% | 10% | 100% | 100% | 15% | 100% | 100% |
| 301+ | 0.2% | 0% | 0% | — | — | 0% | — | — |

: Table A7: EPS use and caps by number of Korean workers in the model.

# Appendix D. Calibration and Identification {#appD}

## D.1. Search {#appD-1}


The calibration without the age targets ($z_0 = 0$, 9 free parameters, ten targets) comes from a local random search with
8 candidates per round, for 40 rounds, and a Nelder–Mead refinement of 120 steps; its loss is 0.060. Each candidate solves the economy twice,
under the 2024 and the 2019 rules. From those parameters, with $z_0$ free and the two age moments added, we ran the same kind of random search for
150 rounds and then until 15 rounds in a row at the smallest step brought no improvement. The loss on all 12 targets fell from
0.466 to 0.172.

We then ran the baseline through the stopping rule of the refitted alternatives ([Section 7.1](#sec7-1), [Appendix F](#appF)), starting from the reported
parameters: at least 15 rounds in a row without improvement at a step of 0.015. The loss went from 0.1721 to 0.1720 and the
permit-price gain from +0.99 percent to +0.93 percent with the equal limit at +0.006 percent.


For the calibration without the age targets, as a check that the search did not stop at a local optimum, we drew 400 random points over the parameter box (306 of them solve) and ran
the local search from the best 5. [Table A8](#tblA8) lists them. The starts end at losses between 0.075 and 0.198, against 0.060 for that
calibration, which is the best of the points we found. The other fits sit at different parameters and give permit-price gains from
+0.44 percent to +5.68 percent; the equal limit stays small in all of them. A search from more starting points might find a fit as good as ours with a different gain, which is why we read the gain as a range.

| Start | Loss at start | Loss at end | $\lambda_B$ | $c_m$ | $\psi$ | Permit price | Equal limit |
|:-----------------------|-------------:|-----------:|----------:|----------:|----------:|------------:|-----------:|
| Without the age targets |  | 0.060 | 0.64 | 1.14 | 2.65 | +0.67% | −0.064% |
| Random draw 95 | 0.25 | 0.077 | 0.66 | 0.44 | 8.89 | +5.68% | −0.060% |
| Random draw 274 | 0.31 | 0.165 | 0.75 | 0.14 | 1.28 | +0.90% | +0.008% |
| Random draw 175 | 0.39 | 0.198 | 0.80 | 0.06 | 3.60 | +2.77% | +0.017% |
| Random draw 137 | 0.54 | 0.084 | 0.66 | 0.87 | 3.72 | +1.43% | +0.041% |
| Random draw 114 | 0.76 | 0.075 | 1.03 | 0.54 | 0.71 | +0.44% | +0.008% |

: Table A8: Multistart check of the calibration without the age targets: random starting points.

| Target ↓ / Parameter → | $c_m$ | $\psi$ | $\lambda_A$ | $c_{f,A}$ | $\lambda_B$ | $c_{f,B}$ | $\pi_B$ | $\sigma_s$ | $c_e$ | $z_0$ |
|:------------------------------------|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| Average plant size | −0.02 | 0.03 | 0.00 | 0.70 | 0.18 | 0.33 | 0.30 | −0.69 | 0.42 | −0.27 |
| Plants with 1–4 workers | −0.00 | 0.01 | −0.00 | −0.22 | −0.18 | −0.01 | −0.24 | −0.04 | −0.09 | −0.07 |
| Plants with 50+ workers | 0.01 | −0.75 | 0.00 | 1.17 | 1.02 | 0.87 | −0.69 | 0.91 | 0.80 | −1.05 |
| Exit rate | −0.01 | 0.03 | 0.00 | 0.70 | 0.74 | 0.46 | 0.47 | 1.16 | −1.12 | 0.64 |
| Plants aged 0–4 | −0.01 | 0.03 | 0.00 | 0.16 | 0.16 | 0.23 | 0.14 | 0.78 | −0.39 | 0.48 |
| Size of plants aged 0–4 ÷ all plants | 0.02 | 0.00 | −0.00 | −0.21 | −0.35 | −0.11 | −0.15 | 0.12 | 0.30 | 0.32 |
| Plants using EPS | −1.29 | −0.13 | 0.00 | 0.42 | 0.81 | −0.20 | 0.61 | −1.17 | −0.11 | 0.26 |
| E-9 share at EPS firms | −0.06 | −0.04 | 0.00 | −0.06 | 0.92 | −0.08 | 0.07 | −0.05 | 0.01 | 0.05 |
| Workers at EPS firms | 1.18 | 0.16 | −0.01 | 0.09 | −1.62 | 0.45 | −0.35 | 0.61 | 0.40 | −0.41 |
| Share of the 2019 cap used | 0.89 | 0.02 | 0.00 | 0.02 | −0.09 | 0.13 | −0.20 | 0.52 | 0.08 | −0.35 |
| E-9 workers per EPS plant, 2019 | 1.36 | 0.16 | 0.00 | 0.09 | −1.02 | 0.45 | −0.35 | 0.70 | 0.44 | −0.42 |
| E-9 workers per EPS plant, 2024 | 1.51 | 0.18 | 0.00 | 0.26 | −0.77 | 0.60 | −0.40 | 0.64 | 0.59 | −0.61 |

: Table A9: Elasticity of each target with respect to each free parameter, at the calibrated point.

## D.2. What identifies the parameters {#appD-2}

[Table A9](#tblA9) is the Jacobian of the targets: the percent change in each target from a 1 percent increase in each parameter, from central
differences. Rows differ enough to have full rank, but no parameter is tied to one target. [Table 4](#tbl4) lists the target that responds
most to each parameter, which is a guide and not a one-to-one match. The column is based on a 2 percent step. For
$\lambda_A$, $\lambda_B$, and $c_{f,B}$ the target that responds most is a different one at some of the other step sizes we tried (1, 5, and 10
percent), and at 10 percent this is also true of $c_m$ and $\psi$. The share of the cap used and E-9 workers per plant respond to every parameter with the same sign and similar size.

## D.3. Fit {#appD-3}

![Figure A3. Model divided by data, minus one, for every target.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_fit.png){#figA3 width=5.6in}

Seven of the 12 targets are within 10 percent of the data. The largest gaps are the share of young plants
(−28 percent) and the size of EPS firms (−16 percent).

# Appendix E. Additional Results {#appE}

## E.1. What clears the E-9 market {#appE-1}

| Economy | Cleared by | Value | E-9 use ÷ $M$ − 1 | Wage | Net output ÷ today |
|:------------------|----------------:|----------:|---------------:|----------:|------------------:|
| Today, 2024 caps | Eligible share $e$ | 0.2334 | 0.0000% | 1.4267 | +0.0000% |
| Today, 2019 caps | Eligible share $e$ | 0.2422 | 0.0000% | 1.4254 | +0.0000% |
| Permit price, 2024 | Price $p$ | 0.6262 | 0.0000% | 1.4115 | +0.9925% |
| Permit price, 2019 | Price $p$ | 0.6473 | 0.0000% | 1.4104 | +0.6521% |
| Equal limit, 2024 | Limit $L$ | 46.9211 | 0.0000% | 1.4266 | +0.0208% |
| Equal limit, 2019 | Limit $L$ | 15.0483 | 0.0000% | 1.4253 | −0.0036% |

: Table A10: The variable that clears the E-9 market under each rule and cap schedule.

The equal limit of 46.9 E-9 workers under the 2024 rules is above what almost any plant would want: only the largest plants are near it. Net
output falls by 0.021 percent, which is close to the numerical accuracy of the grid, and the finer grid in [Section 7.3](#sec7-3) gives 0.0000 percent.

## E.2. Where the E-9 workers work {#appE-2}

| Core Korean workers | 2–4 | 5–9 | 10–29 | 30 or more |
|:---------------------------|----------:|----------:|----------:|----------:|
| Share of E-9 workers, today | 13% | 16% | 32% | 39% |
| Under the permit price | 7% | 31% | 63% | 0% |
| Under the equal limit | 13% | 16% | 32% | 39% |

: Table A11: Distribution of E-9 workers by plant size.

Plants with fewer than 5 core workers employ 13 percent of E-9 workers today and none under the price, and plants with 5 to 9 fall from
16 percent to 31 percent. Small eligible plants hire few E-9 workers each, and once they pay the price
their savings no longer cover the fixed cost of using EPS. The
number of plants rises by 2.2 percent.

## E.3. Cap tilts {#appE-3}

| Tilt $S$ | Net output | Korean households' consumption |
|:----------|----------:|------------------------------:|
| −1 | +0.025% | +0.026% |
| −0.5 | +0.036% | +0.037% |
| −0.25 | +0.028% | +0.029% |
| 0 | +0.021% | +0.022% |
| 0.15 | +0.014% | +0.014% |
| 0.32 | +0.018% | +0.018% |
| 0.5 | +0.016% | +0.017% |
| 0.75 | +0.027% | +0.028% |
| 1 | +0.003% | +0.002% |
| 1.25 | −0.033% | −0.033% |
| 1.5 | −0.079% | −0.079% |
| 2 | −0.151% | −0.152% |

: Table A12: Change from today under every cap tilt (cap $= A n^S$), same eligible plants and E-9 workforce.

## E.4. Number of E-9 workers {#appE-4}

| E-9 workforce | × 0.5 | × 0.75 | × 1.25 | × 1.5 | × 2.0 |
|:------------------------------|----------:|----------:|----------:|----------:|----------:|
| Net output vs. today | −3.32% | −1.62% | +1.64% | +3.38% | +6.75% |
| Korean households' consumption | −1.32% | −0.61% | +0.63% | +1.35% | +2.65% |

: Table A13: Net output and Korean consumption against the size of the E-9 workforce, under today's rules.

## E.5. Bunching at the cap steps {#appE-5}

[Table A14](#tblA14) reports the share of plants in the one-worker bin just at each cap step, where a plant would move to get the higher cap. The
census shows no excess at any step in 2015 to 2024. It counts total workers while the law counts Korean workers, which blurs any
bunching, so this is weak evidence. In the model, no EPS user sits at the first four steps and few sit at the others, because few plants are near their cap.
The grid of productivity makes plant sizes take few values, so the share at the step is more informative than the usual ratio to the neighboring bins.

| Count | 5 | 10 | 30 | 50 | 100 | 150 | 200 |
|:--------------------------|----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| Korean workers, EPS users | 4.30% | 1.02% | 0.67% | 0.34% | 0.65% | 0.42% | 0.19% |
| Korean workers, all plants | 1.23% | 0.75% | 0.08% | 0.05% | 0.05% | 0.04% | 0.01% |
| Total workers, EPS users | 12.93% | 4.56% | 0.39% | 0.02% | 0.00% | 0.00% | 0.42% |
| Total workers, all plants | 1.86% | 1.01% | 0.06% | 0.03% | 0.00% | 0.01% | 0.03% |

: Table A14: Share of plants at each cap step in the model.

# Appendix F. Robustness Details {#appF}

## F.1. How the refits were run {#appF-1}

Each alternative is refit from the baseline parameters by the local search of [Appendix D](#appD). The search first ran for 30 rounds per
check. We then continued each check from its 30-round solution until 15 consecutive rounds at the smallest step brought no
improvement, or 200 rounds. [Table A15](#tblA15) shows the loss at both points and the results at the settled parameters. 12 of the
13 checks improved after the first 30 rounds. Small changes in the loss can move the permit-price gain by a tenth of a point or
more, so the gain is less precise than the fit, and we read it as a range. The equal limit moves little.

| Alternative | Loss, 30 rounds | Loss, settled | Permit price | Equal limit |
|:----------------------------------------|---------------:|-------------:|------------:|-----------:|
| Baseline | 0.172 | 0.172 | +0.99% | +0.021% |
| Premium slope ξ = 0.22 (firm-weighted survey slope) | 0.185 | 0.178 | +2.93% | −0.021% |
| Elasticity core/manual 1.4 | 0.186 | 0.157 | +0.28% | −0.004% |
| Elasticity core/manual 2.0 | 0.187 | 0.173 | +1.01% | +0.007% |
| Exogenous exit δ = 0.3% | 0.193 | 0.185 | +1.03% | +0.022% |
| Pareto tail from the census CCDF slope | 0.168 | 0.164 | +0.94% | +0.015% |
| E-9 workers 86% as productive, full cost | 0.184 | 0.179 | +0.72% | −0.012% |
| E-9 workers 74% as productive, full cost | 0.254 | 0.247 | +0.04% | +0.000% |
| Exit taste shock σε = 0.05 | 0.177 | 0.176 | +0.98% | +0.019% |
| Returns to scale α = 0.62 | 0.176 | 0.169 | +0.67% | +0.029% |
| Returns to scale α = 0.72 | 0.163 | 0.162 | +0.87% | −0.026% |
| Without the Ministry targets | 0.157 | 0.148 | +0.97% | +0.021% |
| Persistence ρs = 0.80 | 0.248 | 0.238 | +1.09% | +0.014% |
| Persistence ρs = 0.95 | 0.145 | 0.145 | +0.80% | −0.007% |

: Table A15: Robustness with refitting: fit after 30 rounds and after the search settled, and results at the settled parameters.

![Figure A4. Permit-price gain and equal-limit change under every robustness check.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_robust.png){#figA4 width=6.3in}

## F.2. Refitted parameters {#appF-2}

| Alternative | $c_m$ | $\psi$ | $\lambda_A$ | $c_{f,A}$ | $\lambda_B$ | $c_{f,B}$ | $\pi_B$ | $\sigma_s$ | $c_e$ | $z_0$ |
|:----------------------------------------|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|----------:|
| Baseline | 0.954 | 2.89 | 0.031 | 0.701 | 0.638 | 2.14 | 0.303 | 0.148 | 14.24 | 1.28 |
| Premium slope ξ = 0.22 (firm-weighted survey slope) | 0.940 | 3.14 | 0.036 | 0.765 | 0.642 | 1.97 | 0.385 | 0.146 | 14.44 | 1.29 |
| Elasticity core/manual 1.4 | 0.964 | 1.64 | 0.043 | 0.599 | 0.598 | 2.30 | 0.312 | 0.140 | 16.31 | 1.48 |
| Elasticity core/manual 2.0 | 0.798 | 4.25 | 0.028 | 1.00 | 0.725 | 1.52 | 0.230 | 0.174 | 12.92 | 1.09 |
| Exogenous exit δ = 0.3% | 1.36 | 3.13 | 0.041 | 0.861 | 0.648 | 1.90 | 0.344 | 0.147 | 13.17 | 2.00 |
| Pareto tail from the census CCDF slope | 0.966 | 2.88 | 0.023 | 0.737 | 0.641 | 1.91 | 0.362 | 0.157 | 13.30 | 1.06 |
| E-9 workers 86% as productive, full cost | 1.18 | 3.21 | 0.028 | 0.627 | 0.700 | 2.18 | 0.344 | 0.133 | 15.19 | 1.59 |
| E-9 workers 74% as productive, full cost | 1.40 | 2.38 | 0.022 | 0.773 | 0.689 | 2.17 | 0.227 | 0.153 | 15.79 | 1.41 |
| Exit taste shock σε = 0.05 | 0.963 | 2.96 | 0.030 | 0.691 | 0.638 | 2.13 | 0.310 | 0.148 | 14.22 | 1.27 |
| Returns to scale α = 0.62 | 1.21 | 2.59 | 0.048 | 1.01 | 0.652 | 2.04 | 0.389 | 0.155 | 18.54 | 1.55 |
| Returns to scale α = 0.72 | 0.735 | 2.22 | 0.046 | 0.471 | 0.663 | 1.68 | 0.241 | 0.120 | 12.03 | 1.37 |
| Without the Ministry targets | 1.05 | 2.84 | 0.029 | 0.697 | 0.645 | 2.13 | 0.310 | 0.143 | 14.42 | 1.35 |
| Persistence ρs = 0.80 | 1.05 | 3.15 | 0.024 | 0.737 | 0.645 | 1.84 | 0.365 | 0.198 | 12.31 | 1.32 |
| Persistence ρs = 0.95 | 0.854 | 2.68 | 0.032 | 0.836 | 0.618 | 2.27 | 0.186 | 0.115 | 18.69 | 1.35 |

: Table A16: Free parameters in each refitted alternative.

## F.3. Model assumptions at the baseline parameters {#appF-3}

[Table A17](#tblA17) extends [Table 9](#tbl9) with the cases that are not in the main text. These change one assumption and keep the other parameters, so several fit badly.

| Assumption | Fit loss | Permit price | Equal limit | Users at 2024 cap |
|:----------------------------------------|----------:|------------:|-----------:|-----------------:|
| Eligibility redrawn every year | 0.195 | +0.90% | +0.021% | 2.0% |
| E-9 workers 86% as productive, full cost | 0.217 | +0.57% | +0.008% | 2.3% |
| E-9 workers 74% as productive, full cost | 0.477 | +0.27% | +0.000% | 0.0% |
| Caps × 0.25 | 1.157 | +0.54% | −0.025% | 7.5% |
| Premium level × 0.8 | 0.186 | +0.76% | +0.008% | 1.9% |
| Premium level × 1.2 | 0.178 | +1.24% | +0.014% | 1.8% |

: Table A17: Other model checks, other parameters at baseline.

# Appendix G. Checks Against Data We Did Not Target {#appG}

## G.1. Who uses EPS, by size {#appG-1}

| Total workers | 0–9 | 10–19 | 20–49 | 50–99 | 100–199 | 200–299 |
|:----------------------------|----------:|----------:|----------:|----------:|----------:|----------:|
| Share of EPS firms, survey | 41% | 26% | 25% | 4% | 2% | 1% |
| Share of EPS users, model | 56% | 23% | 16% | 3% | 1% | 0% |
| E-9 share of workers, survey | 52% | 34% | 26% | 17% | 11% | 6% |
| E-9 share of workers, model | 34% | 34% | 31% | 22% | 16% | 12% |

: Table A18: EPS firms by size and the E-9 share of their workforce: survey 2019 and model under the 2019 caps.

The model has more EPS users below 10 workers than the survey (56 percent against 41 percent) and gives small EPS firms
a lower E-9 share of workers (34 percent against 52 percent). It gets the decline of the E-9 share with size.

![Figure A5. EPS users by firm size and E-9 share of their workforce: survey and model.](/Users/mimi/Desktop/동규 컴퓨터 공유 폴더/2026-2/Topics in Macroeconomics/presentations/dec8/fig_size.png){#figA5 width=6.3in}

## G.2. Other untargeted checks {#appG-2}

[Table A19](#tblA19) lists the remaining checks. The change in E-9 workers per plant between 2019 and 2024 has both ends targeted; we show it because the model reaches both with one plant distribution.

| Check | Data | Model |
|:----------------------------------------|-----------------:|----------:|
| Plants using EPS, 2019 | 8.9% | 7.5% |
| E-9 workers per plant, change 2019 to 2024 | +18% | +24% |
| EPS users at the 2019 cap | 18% (at or above) | 10% |
| Median use of the 2019 cap | 60% | 48% |
| Closure response to losing E-9 workers (slope on exposure, Lee, Peri, and Yang 2026) | 0.152 | 0.006 |

: Table A19: Untargeted checks.

The closure slope is the model's clearest failure. In Lee, Peri, and Yang, firms more exposed to the stop in inflows closed more often. In the
model EPS users rarely close: an EPS user exits only with probability $\delta$ and its value is far from the exit margin, so losing E-9 workers does not push it to exit. We treat this as a limitation
([Section 8](#sec8)). It means that the model says nothing about closures, and that it likely understates how much a loss of access costs.

## G.3. Replication package {#appG-3}

All code and data we are permitted to share are at
<https://github.com/kimmireu0921/Topics-In-Macroeconomics>; `REPLICATION.md` lists the steps and the file behind
each table and figure. The repository contains the model, the calibration and every experiment, the scripts that
compute each target from the census and the survey, the Ministry's reply as data and in English translation, and the
scripts that build every table and figure in this paper. The MDIS census and the EPS survey microdata cannot be
redistributed; the repository includes the aggregates computed from them, so every step after the data step runs
without the microdata.
