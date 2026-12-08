"""Where the gain in Korean households' consumption comes from under the permit price (Dec 8, 2026; Prof. Hur's
question at the final talk). Korean consumption = Korean wages w*N + profits net of all costs and permit fees
+ the permit revenue p*M returned to households (= net output - E-9 wages). Reads results_v9.json, writes
welfare_decomp.json. Shares are of baseline Korean consumption (2024 caps and E-9 workforce)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results_v9.json")))
M = R["quota_M"]
out = {}
for name, base, exp in (("price_vs_2024", "today_2024", "price"), ("price_vs_2019", "today_2019", "price_2019")):
    a, b = R["runs"][base], R["runs"][exp]
    Mx = M if base == "today_2024" else R["quota_M_2019"]
    N = a["core"] + a["korean_manual"]
    C0 = a["welfare_korean"]
    dC = b["welfare_korean"] - C0
    wages = (b["w"] - a["w"]) * N
    revenue = b["x"] * Mx
    profits = dC - wages - revenue
    out[name] = dict(consumption=dC / C0, korean_wages=wages / C0, permit_revenue=revenue / C0, profits_net_of_fees=profits / C0,
                     wage_change=b["w"] / a["w"] - 1, permit_price_over_wage=b["x"] / b["w"], net_output=b["net_Y"] / a["net_Y"] - 1)
json.dump(out, open(os.path.join(HERE, "welfare_decomp.json"), "w"), indent=1)
for k, d in out.items():
    print(k, {a: f"{100 * v:+.3f}%" for a, v in d.items()})
