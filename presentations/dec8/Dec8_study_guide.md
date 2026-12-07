---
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

- Giving every eligible plant the same limit, instead of a size-based cap, changes net output by **−0.06%**: nothing.
- Letting any plant hire E-9 workers at a permit price, with the same number of workers, raises net output by **+0.67%**
  and Korean households' consumption by **+0.74%**.
- For comparison, 25 percent more E-9 workers under today's rules raises net output by **+1.6%**.

**Why.** Caps rarely bind. The median EPS firm uses 60% of its cap, and when the caps of small plants rose 2.2 to 3 times in 2023,
E-9 workers per workplace rose only from 4.58 to 5.39. What limits plants is getting access at all. A price sends the
workers to the plants where Korean manual workers are hardest to find.

**The honest caveat.** The ranking (access matters, the size link does not) holds in every check we ran. The *size* of the access gain
does not: it ranges from +0.24% to +2.29% across our refitted alternatives. Say "about
0.7 percent, and read it as a range."

# 2. Numbers to know


| Number | What it is | Slide |
|:----------------|:----------------------------------------------|:--------|
| 7.9% | Manufacturing plants that use EPS (Ministry ÷ census, 2024) | 83 |
| 41% | EPS firms with fewer than 10 workers (survey 2019) | 83 |
| 60% / 18% | Median cap use / share at or above the cap (survey 2019) | 84 |
| 44% | EPS firms that want more E-9 workers (survey) | 84 |
| 4.58 → 5.39 | E-9 workers per workplace, 2019 → 2024, while caps rose 2.2–3× (Ministry) | 85 |
| 58% / 42% | Manufacturing quota used in 2024 / 2025 (99% in 2019) | 86 |
| 56% / 11% | Planned Korean manual hires left unfilled: 1–5 vs 51+ Korean workers | 87 |
| 1.12 | Korean ÷ E-9 wage, the same at every size | 88 |
| 21% | Share of new plants eligible for EPS in the model | 92 |
| 0.060 | Calibration loss (10 targets, 9 free parameters) | 97 |
| 70 | Core Korean workers from which the 2024 cap binds (2019: 20) | 100 |
| −0.064% | Equal limit: change in net output | 99 |
| +0.67% / +0.74% | Permit price: net output / Korean consumption | 102 |
| 36% | Permit price as a share of the wage | 102 |
| +1.63% | 25% more E-9 workers: net output | 103 |
| +0.24% to +2.29% | Range of the price gain, 14 refitted alternatives | 105 |
| 0.08% | Largest equal-limit effect in any check | 105 |


# 3. What changed since you last saw the numbers

If you studied an earlier version of the slides, these changed this week. All are in the deck and the paper now.

- **Permit price: +0.72% → +0.67%.** On the model's grid many identical plants switch at the same price, so the
  earlier run used 0.85% too many E-9 workers. We now split the indifferent plants so that E-9 use equals the workforce exactly.
  Korean consumption went from +0.79% to +0.74%.
- **Robustness range: +0.25%–+2.29% → +0.24%–+2.29%.** Every refit now runs until the search
  stops improving, and every gain uses the exact clearing.
- **The baseline is converged.** Run through the same stopping rule, it did not improve (loss 0.0604 → 0.0604).
- **New and important for questions:** calibrations started from random points fit worse than ours (losses 0.075 to 0.198,
  against 0.060) but give price gains from +0.44% to +5.68%. The equal limit stays near zero in all of them. So the
  data support the ranking firmly and the size of the gain loosely. See the question on whether the calibration is unique, in Section 6.

# 4. The model in six lines

These are the six lines at the bottom of the model slides (89 to 95), in words.

1. **Production:** $y = s\,(h^\rho + \lambda_t \ell^\rho)^{\alpha/\rho}$, $\ell = k + m$. Output combines core Korean workers $h$ with manual work
   $\ell$, done by Korean manual workers $k$ or E-9 workers $m$, one for one. $\alpha = 0.67$ (Asturias, Hur, Kehoe, and Ruhl 2023); $\rho = 0.3333$,
   an elasticity of 1.5 between core and manual work (Ciccone and Peri 2005). Two plant types: light (A) and manual-intensive (B).
2. **The premium:** a Korean manual worker costs $w(1 + \psi(1 + h)^{-\xi})$; an E-9 worker costs $w$. Small plants pay the most extra:
   3.65 times the wage with no core staff, 1.22 with 150 core workers. $\xi = 0.5$ comes from the survey's unfilled hires.
   It is a real cost (empty jobs, recruiting), not pay.
3. **The EPS rule:** an eligible plant (a random share $e$ of entrants) may hire $m \le q(h + k)$, the legal cap counted on all its Korean workers,
   if it has fewer than 300. Using EPS at all costs a fixed $c_m$ a year.
4. **The experiments:** the permit price lets any plant hire at $w + p$; the equal limit gives every eligible plant the same limit $L$.
5. **Dynamics:** each year a plant exits with probability $\delta = 0.006$, or chooses to; new plants enter until entry is worth its cost $c_e$.
6. **Markets:** the wage clears Korean labor; $e$ (or $p$, or $L$) makes E-9 use equal the workforce $M$.

**Net output** is output minus the resources used up: the extra cost of Korean manual workers, the EPS fixed cost, operating costs, and
entry. Wages are transfers and are not subtracted. **Korean households' consumption** is net output minus E-9 workers' wages.

# 5. Slide by slide

## Part 1 (Julian): slides 76 to 81, the question and the answer

**76, cover.** Title and team. Set the question in one sentence: who should get Korea's guest workers?

**77, answer.** Three cards: equal limit −0.06%, permit price about 0.7%, 25% more workers about 1.6%.
Say the answer first so the audience can follow the logic.

**78, shortage.** Small plants cannot hire Koreans for manual jobs: 56% of planned hires unfilled at 1–5 Korean
workers, 11% at 51 or more. The Ministry's survey of all plants agrees: a shortage rate of
4% under 5 workers, 2% at 100–299.

**79, EPS.** 217,999 E-9 workers in manufacturing at the end of 2024, about 5% of manufacturing workers.
Quota, points ranking, matched to a first employer, moves need approval.

**80, caps.** The 2023 schedule: $n + 10$ up to 10 Korean workers, then steps up to 60. Small plants may hire 3 E-9 workers per Korean;
large ones 1 per 4. This is the size-dependent rule we test.

**81, question.** Three questions, and the gap: the literature shows that EPS matters for survival (Lee, Peri, and Yang 2026), but no model
compares allocation rules for the same workers.

**Q. Why not just estimate the effect from the 2023 reform?**

A. We use it as evidence (slide 85), but it changed the caps of all small plants at once and the stock adjusts slowly. A model lets us hold the number of workers fixed and change only the rule, which no reform does.

**Q. Is 0.7 percent large?**

A. For a reallocation of 5 percent of the workforce with no new workers, yes. For scale, removing EPS entirely lowers net output by 6.2% in the model, and 25 percent more workers adds 1.6%.

## Part 2 (Mimi): slides 82 to 88, data and six facts

**82, data.** Census 2024 (all 509,467 manufacturing plants), the KDI–World Bank survey of 772 EPS firms (2019), Lee, Peri, and Yang (2026),
Statistics Korea exit rates, the Ministry's shortage survey, and the Ministry's reply to our disclosure request (November 30, 2026).
The map: Gyeonggi has more than a third of workplaces with E-9 workers.

**83, Fact 1.** Few plants use EPS (7.9%), mostly small ones (41% under 10 workers),
and they rely on it: E-9 workers are 52% of the workforce at firms under 10 workers, 6% at 200–299.

**84, Fact 2.** Most firms are below their cap: median use 60%, 18% at or above. Yet 44% want more,
and firms below half their cap want more almost as often (41%) as firms at it (50%).
**This is the heart of the talk:** something other than the cap limits firms.

**85, Fact 3.** Caps for plants with up to 50 Korean workers rose 2.2–3 times in September 2023; E-9 workers per workplace rose only
18% (4.58 → 5.39). Caveat: permits last about three years, so the stock adjusts slowly.

**86, Fact 4.** The quota was used in full until 2019 (99%), but only 58% in 2024 and 42% in 2025.
Today the limit is who can and does apply. In the model, the eligible share stands for this.

**87, Fact 5.** Korean manual jobs are hard to fill at small plants; core jobs are easy at every size. 49% of firms with
difficulty name no applicants, 21% labor costs.

**88, Fact 6.** Small plants do not pay Koreans more: the Korean-to-E-9 wage ratio is 1.12 at 1–5 Korean workers and
1.07 above 50. So the difficulty is empty jobs, not higher pay, and in the model it is a real cost.

**Q. The survey is from 2019. Is it still relevant?**

A. It is the only data on cap use: the Ministry told us it does not hold cap use by plant. We compute the survey moments under the 2019 caps, the rules those firms faced, and use the Ministry's 2024 numbers for today. The 2023 reform (slide 85) is our evidence that caps still do not bind.

**Q. 18% are at or above the cap. Doesn't that mean caps bind for them?**

A. Most of those above the cap are legal: caps are 20 percent higher in listed industries and outside the capital area, and the two stack. 78% of the firms above their base cap are within those uplifts. And firms at or above the cap want more workers only somewhat more often (50%) than firms below half of it (41%).

**Q. Does the census show bunching at the cap steps?**

A. No, at no step from 2015 to 2024. It counts total workers while the law counts Korean workers, so this is weak evidence, but it agrees with caps rarely binding. The model shows no bunching either (Appendix E.5 of the paper).

**Q. Why do you call the difficulty a cost and not a wage?**

A. Because the survey shows empty jobs, not higher pay: the unfilled share falls steeply with size while the wage ratio is flat. If it were pay, the price gain would be about zero; we say this on slide 102.

**Q. Workplace versus plant?**

A. The Ministry counts workplaces, the census counts plants; they may not be the same unit. The share of plants using EPS inherits this, and we say so.

## Part 3 (Benjamin): slides 89 to 95, the model and the experiments

**89, map.** Four steps: a plant draws its type, productivity, and eligibility; hires within the rules; produces; stays or exits. Two prices
close the model: the wage and the eligible share.

**90, production.** Line 1 of Section 4. Productivity = a permanent Pareto part (tail $\gamma = 4.221$, from the census size tail) × a shock
(persistence 0.8975).

**91, premium.** Line 2: 3.65 times the wage at a plant with no core staff, about 1.2 at 150.

**92, rules.** Line 3. Eligibility is random: about 21% of new plants. The share is not our choice: it adjusts until E-9 use equals the workforce.

**93, plant.** Each year: choose $h, k, m$ to maximize profit under the rule; stay if the discounted future beats closing. The logit term only smooths the choice.

**94, equilibrium.** Free entry, a stationary distribution, two markets. Net output defined as in Section 4.

**95, experiments.** Equal limit and tilt keep the same eligible plants (the direct test of the question). The price changes access. More
workers is for comparison; since the quota is not full, it means wider access, not only a bigger quota.

**Q. Why is eligibility random?**

A. It stands in for everything that decides who can use EPS: eligibility rules, the recruitment requirement, the points ranking. This was Professor Hur's suggestion on November 17. Redrawing eligibility every three years instead of keeping it fixed changes the price gain from +0.67% to +0.68%.

**Q. Why perfect substitutes between Korean and E-9 manual workers?**

A. In the survey they do the same jobs at the same firm. With an elasticity a step below perfect ($\eta = 0.95$), the equal limit is −0.033% and the price gain +0.68%.

**Q. Why is the cap counted on all Korean workers?**

A. Because the law counts insured Korean workers, core and manual. Hiring a Korean manual worker can raise a plant's cap.

**Q. What is the EPS fixed cost?**

A. Management time, the housing obligation, and paperwork. The survey's money costs are far smaller, so most of it is non-money. It is calibrated, mainly to the size of EPS firms.

**Q. Why net output and not GDP?**

A. Because the premium, the EPS fixed cost, and entry use up resources. Wages are transfers, so they are not subtracted.

## Part 4 (Sara): slides 96 to 101, calibration and why the size rule barely matters

**96, parameters.** 8 set from outside with sources; 9 chosen to match 10 targets.
Persistence is held at 0.8975; refitting at 0.80 and 0.95 gives +0.78% and +0.86%.

**97, fit.** Loss 0.060. Sizes, exit, EPS use, and E-9 workers per plant in both years match well; workers at EPS firms
(17.3 vs 20.8) and the E-9 share there (33% vs 37%) are too low.

**98, cap use.** Model median 51% against 60% in the survey; the mean (58% vs 62%) is targeted.
No tiny users in the model because of the fixed cost; no users above the cap because uplifts are not in the model.

**99, equal limit.** Same eligible plants, one limit $L = 51$ for all: net output −0.064%. On a finer grid −0.003%: zero.

**100, why.** A manual-intensive plant wants about 0.51 E-9 workers per core Korean; the 2024 cap binds only above about
70 core Koreans (2019: 20). Only 1.1% of users are at the 2024 cap.

**101, tilt.** Reshape the schedule as $A n^S$. No tilt beats today's: the closest, $S = 1$, gives −0.01%; the worst, $S = 2$, −0.18%.

**Q. Is −0.06 percent really zero?**

A. Yes. It is the size of the grid's numerical error: on a finer productivity grid it is −0.003%. Across every check the equal limit never moves net output by more than 0.08%.

**Q. Which target pins down which parameter?**

A. No parameter is tied to one target; Table 4 and Appendix D of the paper show the target that responds most. The weight of manual work in light plants is barely identified, but it does not affect the results.

**Q. The model misses the age distribution badly. Why?**

A. Plants aged 0 to 4 are 11% in the model against 26% in the census, because productivity does not grow with age. Fitting the model to the age share gives a worse overall fit and a price gain of +0.66%, close to ours.

**Q. What does the tilt chart's zigzag mean?**

A. Noise at the 0.1 percent level from the grid. The point is that no tilt gets anywhere near the price gain.

## Part 5 (Donny): slides 102 to 108, what matters, robustness, policy, limits

**102, price.** Permit price 36% of the wage. Net output +0.67%, gross output +0.31%,
plants +2.5%, Korean consumption +0.74%. Under the 2019 caps +0.66%.
If the premium were pay: −0.08%.

**103, quantity.** 25% more workers: +1.63% net output, +0.65% Korean consumption (the rest is E-9 wages).
The quota was only 58% used in 2024, so more workers need wider access.

**104, summary.** Caps nothing; price about 0.7%; quantity about 1.6%. For Korean households the comparison is closer:
0.74% against 0.65%.

**105, robustness.** 14 refitted alternatives and 6 model checks. Equal limit never above 0.08%. Price gain from +0.24%
(E-9 workers 74% as productive) to +2.29% (flatter premium slope).

**106, policy.** Caps are a weak lever; reform who can use EPS; a priced permit (levy or auction, revenue returned) sends workers where they
save most; the smallest plants lose E-9 workers, so the distribution matters.

**107, limits.** The two key inputs (premium level, E-9 productivity); EPS users rarely close in the model; eligibility is random; E-9
workers' welfare is outside the model; the data that would settle these is employment-insurance records by plant.

**Q. Where do the workers go under the price?**

A. Away from the largest plants, which find Koreans easily, to mid-sized ones: plants with 10 to 29 core Koreans hold 34% of E-9 workers today and 91% under the price (backup slide 112).

**Q. Who loses under the price?**

A. The smallest eligible plants: plants with fewer than 5 core workers hold 15% of E-9 workers today and none under the price. Each needs only a few workers, and after paying the price the saving no longer covers the fixed cost of using EPS.

**Q. Why does the gain depend so much on E-9 productivity?**

A. The gain is the premium E-9 workers save. If an E-9 worker produces only 74 percent of a Korean worker at full cost, each unit of work costs more and the saving shrinks: the refitted gain is +0.24%. Firms in the survey rate E-9 workers at 87 to 96 percent after the first year; at 86 percent the gain is +0.44%.

**Q. What about the E-9 workers themselves?**

A. They are outside our welfare measure; we count their wages but not their wider welfare. A price would change where they work, not how many there are.

**Q. Is a permit price realistic?**

A. It is one way to allocate by value: a levy or an auction with the revenue returned. Our point is about access in general; reforms of eligibility rules, the recruitment requirement, or the points system move in the same direction.

## Backup slides 109 to 113

**109, approach:** facts → model → calibrate and check → change the rule. **110, size:** the model has too many EPS users under 10 workers
(57% vs 41%), but gets the decline of the E-9 share with size. **111, who:** only eligible
manual-intensive plants use EPS (76% of them). **112, mechanism:** where the workers go. **113, numbers:** the refits.

# 6. The hardest questions

**Q. If the cap does not bind, why does the price help at all?**

A. Because the price changes *who* has access, not how many each plant may hire. Today eligibility is effectively random (21% of new plants). A price lets the plants with the highest premium, mid-sized manual-intensive plants, outbid the others.

**Q. Isn't the gain just an assumption, since you assume the premium is a real cost?**

A. It rests on that, and we say so. The data support it: small plants leave 56% of manual hires unfilled while paying Koreans the same relative wage. If the premium were pay, the gain would be −0.08%.

**Q. Your quota is not full. Isn't EPS demand just low?**

A. In 2024 and 2025, yes, at today's rules: 58% and 42% of the quota was used. Plants that would gain are not applying or not eligible. That is our point: access, not the quota or the cap, is the margin.

**Q. Why did the number change from 0.72 to 0.67?**

A. A numerical fix. Many identical grid plants switch at the same price, so the old run used 0.85 percent too many E-9 workers. We now let the indifferent plants split so that E-9 use is exactly the workforce.

**Q. How sure are you about the equal-limit result?**

A. Very: it is within 0.08% in every check, zero on a finer grid, and consistent with the 2023 reform, when caps more than doubled and use per workplace rose only 18%.

**Q. Why does the model say EPS users rarely close, when Lee, Peri, and Yang find they do?**

A. This is our clearest failure. In the model an EPS user exits mostly by chance, and losing some E-9 workers does not push it to close; the closure slope is 0.000 against 0.152 in their data. The model likely understates how much losing access costs.

**Q. You change one parameter at a time. What if several are wrong?**

A. That is why we refit all free parameters for each alternative (14 of them), and why we report the gain as a range: +0.24% to +2.29%.

**Q. Is your calibration unique?**

A. Not necessarily. Starting from 400 random points, the best fits we found from them are worse than ours (losses 0.075 to 0.198 against 0.060), but they sit at different parameters and give price gains from +0.44% to +5.68%, with the equal limit near zero in all. So the ranking of the two reforms is robust; the size of the gain is loosely pinned down. Changing one parameter by 10 percent moves the gain between 0.48% and 0.90%.

**Q. What data would settle it?**

A. Employment-insurance records linking E-9 and Korean workers by plant: cap use by size, exits by EPS status, and recruitment. The Ministry does not keep these as tables.

**Q. What did you get from the Ministry?**

A. E-9 workplaces and workers by industry (2015–2025), the quota and permits, applications, workplace changes, the cap schedules with uplifts, and regional tables. Not held: anything by plant size, cap use, exits by EPS status.

# 7. Questions Professor Hur raised in earlier classes

He asked these on October 27, November 3, November 17, and November 24. Expect him to check that we can now answer them.

**Q. With a size-based cap, plants should bunch at the cap steps. Do they in the model?**

A. Only plants that want more E-9 workers than their cap allows gain from crossing a step, and few plants are near their cap (1.1% of users at the 2024 cap). The model can show bunching: its grid has points just past every step. Counting Korean workers, as the law does, no EPS user sits at the 5, 10, 30, or 50 step and 0.4% sit at 100. So little bunching is what the model predicts, and the census shows none either (Appendix E.5 of the paper).

**Q. Why does a plant use EPS or not?**

A. Three reasons a plant does not: it is a light plant with almost no manual work (light plants never use EPS); it is not eligible; or it is eligible but too small, because the saving does not cover the fixed cost $c_m$ (on the grid, the smallest user has about 3.7 core workers). 76% of eligible manual-intensive plants use EPS (backup slide 111).

**Q. Who is constrained by the cap, and is it binding?**

A. Only plants with more than about 70 core Koreans under the 2024 caps (20 under 2019), so 1.1% of users in 2024 and 9% in 2019. Without the cap, plants would hire almost the same: the equal limit changes net output by −0.064%.

**Q. Why a Pareto tail?**

A. So the model can have a few very large plants without raising average size. We set the tail from the census: plants with 50 or more workers have a size tail of 1.39, and $\gamma = \zeta / (1 - \alpha) = 4.221$. With the other tail estimate (from the census CCDF), the refitted gain is +0.53%.

**Q. The premium is the most important ingredient. How is it disciplined?**

A. Its slope $\xi = 0.5$ comes from the survey: the share of planned Korean manual hires left unfilled falls with size with an elasticity of about one half. Its level $\psi$ is calibrated, mainly to the size of EPS firms and their E-9 share. Fact 6 (the same wage ratio at every size) is why it is a cost, not pay. It is the main reason the gain is a range: with the flatter firm-weighted slope (0.22) the refitted gain is +2.29%; changing the level by ±20 percent gives +0.49% and +0.97%.

**Q. How many parameters, how many targets?**

A. 9 free parameters for 10 targets. The other 8 are set from outside with sources (slide 96). We cut the free parameters from 13 after the November 24 class.

**Q. Are wages solved in equilibrium? Does the policy change the number of plants?**

A. Yes to both. The Korean wage clears the Korean labor market and free entry pins down the number of plants. Under the price the wage changes by −0.94% and the number of plants by +2.5%.

**Q. How does the Korean labor market clear? Are core and manual Korean workers separate pools?**

A. One pool with one wage, supplied inelastically. A Korean manual worker costs that wage plus the premium, which is a resource cost of finding one, not a separate manual wage. Separate pools would be a different model; we state this upfront.

**Q. Why do some firms hire only one or two E-9 workers in the data but not in the model?**

A. In the model the fixed cost of using EPS keeps very small users out, so the model has too few firms far below their cap. Lowering the fixed cost fills that tail but makes EPS firms too small. Taste shocks could fix it, but that would be a bigger change to the model than we wanted at this stage.

**Q. Doesn't the top plant swap all its Korean workers for E-9 workers, because they are perfect substitutes?**

A. Not any more. Today the top eligible plant fills its manual work with E-9 workers up to its cap. Under the price it gives them up and hires Korean manual workers, because at its size the premium is small and the price is not worth paying (backup slide 112).

**Q. Why compare steady states and not the transition?**

A. Because the question is which allocation rule is better in the long run, with the same workers. The transition would add the cost of moving workers between plants; permits last about three years, so workers would move over several years.

**Q. Is your Lee, Peri, and Yang experiment reproduced in the model?**

A. We run their design in the model: cut E-9 workers at EPS users for two years and regress closure on exposure. The model gives 0.000 against their 0.152, so we report it as a check that fails, not as a target (see the closure question in Section 6).

# 8. Glossary

| Term | Meaning |
|:----------------|:----------------------------------------------|
| EPS, E-9 | Employment Permit System; E-9 is the visa for its low-skilled workers |
| Legal cap | Most E-9 workers a plant may employ, by its number of insured Korean workers |
| Uplift | Cap 20% higher in listed industries and outside the capital area; the two stack |
| Eligible share e | Share of new plants that may use EPS; adjusts so E-9 use equals the workforce |
| Premium ψ, ξ | Extra cost of a Korean manual worker; level ψ, how fast it falls with size ξ |
| Equal limit | Same eligible plants, one limit for all instead of the size-based cap |
| Cap tilt S | Cap schedule A·n^S; S > 0 favors large plants |
| Permit price p | Any plant may hire E-9 workers at the wage plus p; p clears the market |
| Net output | Output minus resources used up (premium, EPS fixed cost, operating costs, entry) |
| Refit | Re-choose all free parameters to the same targets after changing an assumption |
| Loss | Sum of squared percentage gaps between model and data targets |

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# 9. The speaker script

What each presenter says, slide by slide. It is the same text as the speaker notes in the deck. The cue in italics says which part of the slide you are talking about. Use it as a guide, not word for word.

## Julian: slides 76 to 81

### 76. Who should get Korea's guest workers?

*Title.* Good afternoon, everyone. I'm Julian, and I'm presenting today with Mimi, Benjamin, Sara and Donny. Korea brings in low-skilled foreign workers through what's called the Employment Permit System, or EPS. Our question is simple: who should get those workers? The law ties how many a plant can hire to its size, and we ask whether that costs the economy output.

### 77. The size rule barely matters; access and the number of EPS workers do

*Why start here.* Let me give you the answer up front, so you know where we're going. There are three numbers on this slide.

*Cards.* First, if we cut the link between plant size and the cap, output basically doesn't change. Second, if we let any plant buy permits at a price, with the same number of workers, output goes up by about 0.7%. And third, if 25 percent more EPS workers were actually in use, output would go up by about 1.6%.

*Box.* So the size rule isn't really the problem. The caps rarely bind. What holds plants back is whether they can use EPS at all. The rest of the talk shows you why. Let me start with the problem EPS is meant to solve.

### 78. Korean manufacturers, especially small ones, cannot find manual workers

*Left.* Korean manufacturers have a hard time finding manual workers, and small ones most of all. In our firm survey we can compare how many Korean production workers a firm planned to hire last year with how many it actually hired. The smallest firms left 56% of those jobs unfilled. For firms with more than 50 Korean workers, it's only 11%.

*Right.* And it's not just our survey. Official data for all manufacturing plants show the same pattern. The share of jobs plants need but can't fill goes from 4 percent at the smallest plants down to 2 percent at plants with 100 to 299 workers.

*Box.* When you ask firms why, most of them don't say pay. They say nobody applies. That's the gap EPS is supposed to fill.

### 79. The Employment Permit System (EPS) fills that gap with foreign workers

*Left.* So what is EPS? It's Korea's main way of bringing in low-skilled foreign workers, on what's called the E-9 visa. Most of them work in manufacturing, about 5% of all manufacturing workers. Workers don't pick their first employer. The government does the matching, and moving later needs approval. Every year there's a quota, and firms apply and get ranked by points. Two rules matter for us. A firm has to be eligible, and even then it can only hire up to a legal cap that grows with its number of Korean workers. That cap is what our project is about.

*Chart.* On the right is the number of E-9 workers in manufacturing, from the Ministry. It was flat at around 180 thousand before COVID. It dropped to 129 thousand when entry stopped in 2020 and 2021. And now it's at a record, 224 thousand.

### 80. The legal cap rises with plant size, but much more slowly than the plant

*Chart.* Here's what that cap looks like. The orange line is the schedule until 2022, which is what our 2019 survey firms faced. The blue line is today's, since September 2023. A plant with up to 10 Korean workers can hire its number of Koreans plus 10. Above that, the cap goes up in steps, to a maximum of 60.

*Box.* Now look at the ratio. A small plant can hire three EPS workers for every Korean worker. A large one gets only one for every four. Economists tend to worry about rules like this, because rules that favor small firms can keep unproductive firms alive. That's exactly the worry we want to test.

### 81. Does the size rule cost output, and would another allocation do better?

*Left.* So here's what we ask. First, does the size rule actually distort plants? Second, if we handed out the same workers differently, how much would output change? And third, how does that compare with simply having more workers?

*Right.* From the literature we know two things. Rules tied to size can be costly, and EPS matters for whether firms survive. What's missing is the counterfactual: keep the workers the same and change the rule.

*Box.* That's our contribution. Same E-9 workers, a different rule for who gets them. Now I'll hand over to Mimi, who'll walk you through the data.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Mimi: slides 82 to 88

### 82. Our data

*Table.* Thanks, Julian. Before the model, let me show you what the data say. We put several sources together. The business census gives us plant sizes. A survey of EPS firms tells us how they use the program. Lee, Peri and Yang give us evidence on closures. And we have exit rates, an official survey on labor shortages, and the tables the Ministry sent us after our disclosure request.

*Map.* The map comes from those Ministry tables. More than a third of all workplaces with E-9 workers are in Gyeonggi, around Seoul.

*Footnote.* One thing to flag. We asked the Ministry for EPS data by plant size, but it doesn't have most of it. So the survey is still our main source on how much of the cap firms use, and the Ministry gives us the totals over time. Okay, so we have six facts.

### 83. Fact 1. Few plants use EPS, mostly small ones, and they rely on it heavily

*Cards.* Fact one: very few plants use EPS, only 8% of manufacturing plants. The ones that do are mostly small. 41% have fewer than 10 workers. And those small firms really depend on it. About 52% of their workers are EPS workers, compared with 6% at firms with 200 to 299 workers.

### 84. Fact 2. Most EPS firms are below their legal cap, yet many want more workers

*Cards.* So small firms rely on EPS a lot, and you'd expect them to be pushing against the cap. They're not. The median EPS firm uses only 60% of its legal cap, and only 18% are at or above it. And yet 44% say they'd hire more EPS workers if they could.

*Box.* If the cap were the problem, the firms at the cap would be the ones asking for more. But firms well below the cap ask for more almost as often. So what holds them back isn't the cap. It's getting permits in the first place. Please keep this one in mind, because it's really the heart of our results.

### 85. Fact 3. When caps more than doubled in 2023, EPS firms barely grew their EPS workforce

*Chart.* Fact three is the cleanest test we have of whether caps bind. In September 2023 the government raised the caps a lot. The blue line is the cap for plants with up to 50 Korean workers, as an index. It went up to between 2.2 and 3 times its 2019 level. The orange line is E-9 workers per workplace, from the Ministry. It went from 4.6 in 2019 to just 5.4 in 2024.

*Box.* If caps were binding for most firms, that orange line should have jumped. It went up by less than a fifth. To be fair, the number adjusts slowly, because permits last about three years. But it's still a small move for such a big change in the rules.

### 86. Fact 4. Access was rationed in 2019; in 2024–25 the quota was not even filled

*Chart.* So if it's not the cap, is it the quota? The Ministry also sent us the manufacturing quota, the light blue bars, and the permits actually issued, in dark blue. Up to 2019 the quota was used in full, so permits were rationed. That's the world our survey firms were in. But in 2024 and 2025 the quota wasn't even close to full.

*Box.* So today the limit isn't the quota, and it isn't the cap either. It's which plants can apply, and actually do. In our model, that's what the eligible share captures.

### 87. Fact 5. The smaller the plant, the harder it is to hire Korean manual workers

*Chart.* The last two facts are about why EPS workers matter so much to small plants. Our survey splits planned hiring by type of job. Small firms leave 56% of their planned Korean manual hires unfilled. For firms with more than 50 Korean workers, it's about 11%. Core jobs, the light bars, are much easier to fill at every size.

*Box.* So an EPS worker is worth the most to a small plant, because it fills a job that would otherwise stay empty. This difficulty is one of the key pieces of our model.

### 88. Fact 6. Small plants do not pay Koreans more; the difficulty shows up as empty jobs

*Chart.* And it's not that small plants have to pay Koreans more. Korean workers earn about 12 percent more than EPS workers, and that gap is the same at every firm size.

*Box.* That matters for how we model it. The problem for small plants isn't higher pay, it's empty jobs. So in the model we treat it as a real cost to the plant, not money that goes to the worker. We'll come back to this at the end, because a lot rides on it. Now Benjamin will show you how we turn these facts into a model.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Benjamin: slides 89 to 95

### 89. The model in one picture

*Steps.* Thanks, Mimi. Here's the model in four steps. A new plant enters and learns three things: its type, its productivity, and whether it can use EPS. Then it hires workers within the rules, produces, pays its costs, and decides whether to stay open. Plants that close are replaced by new ones.

*Box.* Two things adjust to close the model. The wage clears the Korean labor market. And the share of eligible plants adjusts so that the model uses all the E-9 workers Korea has. When we change a policy, we compare the long run before and after.

### 90. Environment and technology

*Equations.* Let's start with production. A plant combines core Korean workers with manual work. Manual work can be done by a Korean or by an EPS worker, one for one. Productivity has a permanent part, with a Pareto tail so that a few plants get very large, and a part that changes every year. When it enters, a plant also learns its type and whether it's eligible for EPS.

### 91. Korean manual workers cost more at small plants

*Equation.* This is where Fact 5 comes in. Hiring a Korean manual worker costs a plant more than the wage, and the smaller the plant, the more it costs. At a plant with no core staff it's 3.6 times the wage. At a plant with 150 core workers it's about 1.2.

*Why.* And following Fact 6, that extra cost is empty jobs and recruiting, not higher pay. An EPS worker costs just the wage, so hiring one saves exactly this extra cost.

### 92. The EPS rules in the model

*Equation.* Next, the EPS rules. An eligible plant can hire EPS workers up to its legal cap, counted on all its Korean workers, the way the law does it. A plant that isn't eligible can't hire any.

*Eligibility.* Who's eligible is random, about 21% of new plants. That's how we capture Facts 2 to 4: access, not the cap, is what limits firms. And we don't pick that share ourselves. It adjusts until the model uses all the E-9 workers Korea has.

### 93. The plant's problem

*Equations.* Now the plant's problem. Every year a plant chooses its core workers, Korean manual workers and EPS workers to maximize profit, within the EPS rule. Its value is today's profit plus the option to keep going. It stays open if the future is worth more than closing. The logit term here just smooths that choice.

### 94. Stationary equilibrium

*Definition.* Last, how it all fits together. This is the standard stationary equilibrium, with four conditions on top of the plant's problem. One, free entry: new plants keep coming in until entering is just worth what it costs. Two, the mix of plants doesn't change over time: entrants plus survivors. Three, the wage clears the Korean labor market. And four, the eligible share adjusts until all E-9 workers are used.

*Net output.* What we compare across rules is net output: what plants produce, minus the resources used up. That means the extra cost of Korean manual workers, the cost of using EPS, operating costs and entry. Wages aren't subtracted, because they go to households.

### 95. Four ways to allocate EPS workers

*Table.* With the model, we run four kinds of experiments. The equal limit and the tilt keep the same eligible plants and only change how the cap depends on size. That's the direct test of our question. The permit price lets any plant buy permits, so it changes access instead. And for comparison, we change how many EPS workers are in use. Since the quota wasn't filled in 2024, more workers really means wider access, not just a bigger quota. Before the results, Sara will show you how we set the numbers in the model.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Sara: slides 96 to 101

### 96. Parameters: set from outside, or chosen to match the data

*Table.* Thanks, Benjamin. To get numbers out of the model, we need parameters. Some we take from outside sources. The rest we choose together, so that the model matches Korean data.

*Box.* We kept the freely chosen ones to a minimum, so each one is pinned down by a target or a source. For example, returns to scale come from Asturias, Hur, Kehoe and Ruhl, who estimate one technology for the US, Chile and Korea. Persistence we hold fixed, and we'll show later that the results don't depend on it.

### 97. The model matches Korean manufacturing

*Table.* Here are the 10 targets. Plant sizes and exit come from the census and Statistics Korea. How many plants use EPS, and how many E-9 workers each one has, come from the Ministry. And what EPS firms look like, and how much of their cap they use, come from the survey and from Lee, Peri and Yang. We choose 9 parameters to match all of them.

### 98. Check 1: how much of its cap each EPS firm uses

*Chart.* One check that matters a lot for our story is cap use. Orange is the survey, blue is the model, both under the 2019 caps. The model matches the average, which we target, and it comes close to the median.

*Tails.* The tails look different, and here's why. Some survey firms are above their cap, because the law raises caps by 20 percent in many industries and outside the capital area, and the two can stack. 78% of the firms above their base cap are within those raises, and their median is exactly 1.2 times the cap. At the low end, the model has a fixed cost of using EPS, so very small users just don't exist in it. With that, let's go to the results.

### 99. Removing the link to size barely changes output

*Table.* Okay, the results. The first experiment answers our research question directly. We keep the same eligible plants and the same E-9 workers, but give every plant the same limit instead of a cap that depends on size. And output barely changes.

*Box.* The reason is simple: almost no plant is held back by its cap. The next slide shows why.

### 100. The caps rarely bind: most plants want fewer EPS workers than they may hire

*Chart.* The black line is how many EPS workers a manual-intensive plant wants, about 0.51 per core Korean worker. The blue steps are the 2024 cap. The cap stays above the line until a plant has about 70 core Koreans, and very few plants are that big. Under the lower 2019 caps, it starts to bind at about 20.

### 101. Reshaping the cap schedule moves output very little

*Chart.* You might say the equal limit is just one particular change. So we also tilt the whole schedule. Moving left, small plants get bigger caps. Moving right, large plants do. Output barely moves. No tilt we tried beats today's schedule. The closest, S = 1, changes output by −0.01%. The worst, which squeezes small plants hard, loses 0.18%. Now compare that with the dashed line: a permit price adds 0.67%. So reshaping the schedule isn't where the gains are. Donny will take it from here.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## Donny: slides 102 to 108

### 102. Opening access with a permit price raises output

*Table.* Thanks, Sara. So instead of changing the cap, let's change access. Any plant can hire EPS workers if it pays a permit price. The price settles at about 36% of the wage. Net output goes up by 0.67%, and Korean households gain 0.74%.

*Caveat.* The last row is the big caveat. The gain comes from the extra cost of Korean manual workers that EPS workers save. If that cost were just higher pay, the gain would be about zero. That's why Facts 5 and 6 matter: they tell us it's a real cost, empty jobs, not higher wages.

### 103. The number of EPS workers in use matters far more than how caps depend on size

*Chart.* For comparison, what if there were simply more EPS workers? 25 percent more raises net output by about 1.6%. Korean households gain less, 0.6%, because a lot of the extra output goes to the EPS workers as wages.

*Caveat.* But remember, in 2024 the manufacturing quota was only 58% used. So this isn't a case for raising the quota. More workers would only come if more plants could use EPS.

### 104. Where the gains are: access and quantity, not the size rule

*Chart.* Here's everything side by side. Reshaping the caps gives almost nothing. A permit price gives about 0.7% of net output, and 25 percent more workers about 1.6%. For Korean households it's closer, 0.74% against 0.65%, because with a price there are no extra wages to pay out.

### 105. Robustness: the size link never matters; the price gain is a range

*Chart.* The obvious next question is how much to trust these numbers. So we changed every parameter we set from outside, refitting the model each time, and we relaxed the main assumptions. The equal limit never moves net output by more than 0.08%. So the size result holds everywhere.

*Price.* The price gain is positive in every check, but its size moves around, from 0.24% to 2.29%. So read 0.7% as a middle value, not a precise number. What moves it most is the premium slope and how productive EPS workers are. If they're only 74 percent as productive as a Korean worker, at full cost, the gain drops to 0.24%. But in the survey that's only the first year. After that, firms rate them at 87 to 96 percent.

### 106. What we learn, and what it means for policy

*Left.* So what do we take from all this? Three things. First, the size rule, which looked like the obvious distortion, isn't where output is lost, and the 2023 cap increase is a real-world check that agrees. Second, access is what matters. Third, more workers help, but only if more plants can actually use EPS, because the quota isn't full anymore.

*Right.* For policy, that means changing the caps won't do much. Reform should focus on who can use EPS. A permit price is one way to send workers where they save the most. But it also moves workers away from the smallest plants, and we think that has to be said openly.

*Box.* And how big the gain is depends on two things we've talked about: that the hiring difficulty is a real cost, and that EPS workers are nearly as productive as Koreans.

### 107. Limitations, and the data that would settle them

*Bullets.* Before we finish, we want to be upfront about what the model leaves out. For the numbers, the key inputs are the extra cost of hiring Korean manual workers and how productive EPS workers are. For interpretation, the model probably understates how fragile EPS firms are. Employment-insurance records by plant would settle most of this. The Ministry doesn't keep them as tables, so that's the natural next step.

### 108. References

*Close.* That's our talk. Thank you, and we're happy to take questions.
