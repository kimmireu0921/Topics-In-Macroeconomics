"""Writes TESTS.md from tests_v9.json (model tests) and the survey evidence (data tests).
  python3 tests_report.py"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "tests_v9.json")))
R, META = T["runs"], T["meta"]
EV = json.load(open(os.path.join(HERE, "tests_data.json")))
B = R["base"]
VP = os.path.join(HERE, "tests_verdicts.json")
VERD = json.load(open(VP)) if os.path.exists(VP) else {}
verdict = lambda k: f"**Verdict.** {VERD[k]}\n" if k in VERD else "**Verdict.** (to be written after the runs)\n"
TG = META["targets"]
LAB = dict(avg_size="Average plant size", share_small="Plants with 1-4 workers", share_50plus="Plants with 50+ workers",
           exit_rate="Exit rate", share_age_0_4="Plants aged 0-4 years", users="Plants using EPS", eps_share_users="EPS share at EPS firms",
           users_size="Workers at EPS firms", use_of_cap="Share of the cap used (2019)",
           eps_per_user_2019="E-9 workers per EPS plant (2019)", eps_per_user="E-9 workers per EPS plant (2024)")


def pc(x, d=2):
    return "—" if x is None else f"{100 * x:+.{d}f}%"


def pl(x, d=1):
    return "—" if x is None else f"{100 * x:.{d}f}%"


def row(name, label):
    v = R.get(name, {})
    if "error" in v or not v:
        return f"| {label} | error: {v.get('error', 'not run')} | | | | |"
    return (f"| {label} | {v['loss']:.3f} | {pc(v.get('price'))} | {pc(v.get('equal'), 3)} | "
            f"{pl(v.get('at_cap_2024'))} | {v['slope_lpy']:.3f} |")


HEAD = "| Variant | Fit loss | Permit price | Equal limit | Users at 2024 cap | Closure slope |\n|---|---|---|---|---|---|"
L = []
w = L.append
w("# Tests of every assumption (v9)\n")
w("Every assumption and open question in the project, with the test we ran and what it showed. "
  "Model tests change one thing, keep the other calibrated parameters (`v9_best.json`), and re-solve the economy; "
  "the eligible share, the permit price and the equal limit still clear the quota. "
  "Built by `tests_v9.py` (model) and `tests_data.py` (survey and public data); this file is written by `tests_report.py`.\n")
w(f"**Columns.** *Fit loss*: the calibration loss on the {len(TG)} targets (baseline below). *Permit price* and *Equal limit*: "
  "change in net output against today under the 2024 caps. *Users at 2024 cap*: share of EPS users at or above their cap. "
  "*Closure slope*: Lee–Peri–Yang design (data 0.152).\n")
w("## Baseline\n")
w(HEAD)
w(row("base", "v9 as calibrated"))
w("")
w("| Target | Data | Model |\n|---|---|---|")
for k, lab in LAB.items():
    if k in B["fit"]:
        val = B["fit"][k]
        f = (lambda x: f"{x:.2f}") if k in ("avg_size", "users_size", "eps_per_user", "eps_per_user_2019") else (lambda x: pl(x))
        w(f"| {lab} | {f(TG[k])} | {f(val)} |")
w("")

SECTIONS = [
    ("A1. Eligibility is permanent", "Real permits last three years, so access can be lost and regained. "
     "We let each plant's eligibility be redrawn every year with probability r (r = 1/3: three-year permits; r = 1: every year).",
     [("A1_redraw_3yr", "Redrawn, 3-year permits"), ("A1_redraw_1yr", "Redrawn every year")]),
    ("A2. EPS and Korean workers are equally productive and equally costly",
     f"Survey Q14: EPS productivity is 74, 87 and 96 (Korean = 100) under one year, 1–2 and 3–5 years of experience; "
     f"we use the average {META['pi_mid']} and the lowest {META['pi_low']}. Full cost of an EPS worker relative to a Korean worker "
     f"(survey medians: wage 220 vs 250만원 a month, plus 20만원 dorm and meals) is {META['phi0']}. Caps and the quota stay in heads.",
     [("A2_productivity_mid", f"Productivity {META['pi_mid']}"), ("A2_productivity_low", f"Productivity {META['pi_low']}")]),
    ("A3. Perfect substitutes", "Korean and EPS manual workers combine as l = (k^η + m^η)^(1/η). η = 0.95 is a small step away from perfect substitutes.",
     [("A3_eta_095", "η = 0.95")]),
    ("A4. Caps rarely bind", "Actual caps are about 1.2 times the base schedule once industry and regional uplifts are counted (D8); "
     "we rerun the model with them. The main result (the size link does not matter) could also come from caps that are too generous "
     "in the model, so we cut every cap by half and to a quarter, which puts many more plants at their cap.",
     [("A4_caps_x1.2_uplifts", "Caps × 1.2 (uplifts)"), ("A4_caps_x0.5", "Caps × 0.5"), ("A4_caps_x0.25", "Caps × 0.25")]),
    ("A5. The size result at a different E-9 workforce", "More EPS workers mean caps bind more often.",
     [("A5_quota_x0.5", "E-9 workforce × 0.5"), ("A5_quota_x2", "E-9 workforce × 2")]),
    ("S. Externally set parameters", "One at a time, the alternative value named, others fixed (not recalibrated).",
     [("S_xi_0.22", "ξ = 0.22 (survey, firms weighted equally)"), ("S_sigma_1.4", "σ = 1.4 (ρ = 0.286)"),
      ("S_sigma_2.0", "σ = 2.0 (ρ = 0.5)"), ("S_delta_0.003", "δ = 0.3% (2023 exit rate, 50+)"),
      ("S_gamma_ccdf", "γ from the census CCDF slope (ζ = 1.56)"),
      ("S_psi_x0.8", "ψ × 0.8 (smaller extra cost of Korean manual workers)"), ("S_psi_x1.2", "ψ × 1.2 (larger extra cost)")]),
]
for title, text, rows in SECTIONS:
    w(f"## {title}\n")
    w(text + "\n")
    w(HEAD)
    w(row("base", "Baseline"))
    for n, lab in rows:
        w(row(n, lab))
    w("")
    w(verdict(title.split(".")[0]))

# R: refitted robustness (recal_v10.py)
RCP = os.path.join(HERE, "recal_v10.json")
if os.path.exists(RCP):
    RC = json.load(open(RCP))
    RLAB = {"R_xi_0.22": "ξ = 0.22", "R_sigma_1.4": "σ = 1.4", "R_sigma_2.0": "σ = 2.0", "R_delta_0.003": "δ = 0.3%",
            "R_gamma_ccdf": "γ from the census CCDF slope", "R_productivity_mid": "E-9 workers 86% as productive, full cost",
            "R_productivity_low": "E-9 workers 74% as productive, full cost", "R_sig_e_0.05": "σ_ε = 0.05", "R_alpha_0.62": "α = 0.62",
            "R_alpha_0.72": "α = 0.72", "R_no_ministry_targets": "Without the two Ministry targets", "R_rho_s_0.80": "ρ_s = 0.80",
            "R_rho_s_0.95": "ρ_s = 0.95", "R_age_target": "Age share 0-4 targeted, ρ_s free"}
    w("## R. Robustness with refitting\n")
    w("Each row changes one outside parameter, target set or assumption and refits all free parameters to the same targets "
      "(`recal_v10.py`), so the result reflects the change rather than a worse fit. These rows supersede section S.\n")
    w("| Check | Fit loss (before refit) | Fit loss | Equal limit | Permit price | Users at 2024 cap |\n|---|---|---|---|---|---|")
    w(f"| Baseline | | {B['loss']:.3f} | {100 * B['equal']:+.3f}% | {100 * B['price']:+.2f}% | {100 * B['at_cap_2024']:.1f}% |")
    for k, v in RC.items():
        w(f"| {RLAB.get(k, k)} | {v.get('loss_before_recal', float('nan')):.3f} | {v['loss']:.3f} | {100 * v['equal']:+.3f}% | "
          f"{100 * v['price']:+.2f}% | {100 * v.get('at_cap_2024', float('nan')):.1f}% |")
    w("\n" + verdict("R"))

# A6: fixed cost and the cap-use tails
w("## A6. The fixed cost of using EPS, and why no plant uses under 30% of its cap\n")
w("Share of EPS users by share of the 2019 cap used (survey: 21% below 30%, 11% above 100%).\n")
w("| Variant | Fit loss | Below 30% | 100% | Above 100% | Workers at EPS firms |\n|---|---|---|---|---|---|")
for n, lab in (("base", "Baseline c_m"), ("A6_cm_x0.5", "c_m × 0.5"), ("A6_cm_x0.25", "c_m × 0.25"),
               ("A6_cm_survey_money", "c_m = survey money cost only")):
    v = R.get(n, {})
    if "error" in v or not v:
        w(f"| {lab} | error | | | | |")
        continue
    h = v["use_hist_2019"]
    w(f"| {lab} | {v['loss']:.3f} | {pl(sum(h[:3]))} | {pl(h[10])} | {pl(h[11])} | {v['fit']['users_size']:.1f} |")
w("\n" + verdict("A6"))

# A7: bunching
w("## A7. Bunching at the cap steps\n")
w("Share of each group in the one-worker bin just at each cap step (the bin a plant would move into to get the higher cap). "
  "The census counts total workers; the law counts Korean workers. Census (2015–24, total workers): no excess at any step "
  "(`bunching/RESULTS.md`). The model's productivity grid is discrete, so plant sizes take a fixed set of values and the usual "
  "ratio to neighboring bins is mostly 0 or undefined; the share at the step is the informative number.\n")
bu = B.get("bunching", {})
steps = ["5", "10", "30", "50", "100", "150", "200"]
w("| Count | " + " | ".join(steps) + " |\n|---|" + "---|" * len(steps))
for key, lab in (("korean_users", "Korean workers, EPS users"), ("korean_all", "Korean workers, all plants"),
                 ("total_users", "Total workers, EPS users"), ("total_all", "Total workers, all plants")):
    if key in bu:
        w(f"| {lab} | " + " | ".join(pl(bu[key][s]["share_of_group"], 2) for s in steps) + " |")
w("\n" + verdict("A7"))

# data tests
w("## D. Tests against survey and public data\n")
for d in EV["items"]:
    w(f"### {d['title']}\n")
    w(d["text"] + "\n")
    if d.get("table"):
        w(d["table"] + "\n")
    w(f"**Verdict.** {d['verdict']}\n")

w("## Not held by the Ministry (reply of November 30, 2026)\n")
for d in EV["pending"]:
    w(f"- **{d['what']}** — {d['item']}. {d['why']}")
w("")
open(os.path.join(HERE, "TESTS.md"), "w").write("\n".join(L))
print("wrote TESTS.md")
