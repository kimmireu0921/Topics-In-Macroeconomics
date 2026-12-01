"""Plant age in the MDIS business census (전국사업체조사), manufacturing: share of plants by age and
average size by age. Age = census year - founding year (column 5, 창업연도). Run from ~/MDIS_data;
only aggregates are printed and saved (census_age.json in this folder).
  python3 census_age.py 2024 2019
Masked headcounts ('*' = 1-9 workers, '**' = 10-99, ...) get the mean of unmasked plants of the same age group
and band, as in census_targets.py."""
import glob
import json
import os
import sys
import zipfile

import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "census_age.json")
BANDS = {"*": (1, 9), "**": (10, 99), "***": (100, 999), "****": (1000, 9999), "*****": (10000, 10 ** 7)}
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for YEAR in sys.argv[1:]:
    rows = []
    for z in sorted(glob.glob("연간자료_2026*_데이터.zip")):
        with zipfile.ZipFile(z) as zf:
            for name in zf.namelist():
                if not name.startswith(YEAR):
                    continue
                for ch in pd.read_csv(zf.open(name), header=None, dtype=str, encoding="utf-8-sig", chunksize=500_000):
                    ch = ch[ch[9].str.strip() == "C"]
                    rows.append(pd.DataFrame({"fy": pd.to_numeric(ch[5], errors="coerce"), "n": ch[13].str.strip()}))
    d = pd.concat(rows)
    d["age"] = int(YEAR) - d["fy"]
    d["num"] = pd.to_numeric(d["n"], errors="coerce")
    ok = d["age"].between(0, 150)
    out = dict(plants=int(len(d)), founding_year_missing_or_bad=int((~ok).sum()),
               founding_year_1900_or_earlier=int((d["fy"] <= 1900).sum()))
    d = d[ok & (d["fy"] > 1900)]
    # impute masked headcounts by band within age group
    groups = {"0-4": (0, 4), "5-9": (5, 9), "10+": (10, 999)}
    tot_workers, by = 0.0, {}
    for g, (lo, hi) in groups.items():
        dg = d[d["age"].between(lo, hi)]
        v = dg["num"].dropna().to_numpy()
        workers = v.sum()
        for code, (blo, bhi) in BANDS.items():
            c = int((dg["n"] == code).sum())
            u = v[(v >= blo) & (v <= bhi)]
            if c and len(u):
                workers += c * u.mean()
        by[g] = dict(plants=int(len(dg)), workers=float(workers))
        tot_workers += workers
    P = sum(b["plants"] for b in by.values())
    for g, b in by.items():
        b["share_plants"] = b["plants"] / P
        b["avg_size"] = b["workers"] / b["plants"]
        b["size_rel_all"] = b["avg_size"] / (tot_workers / P)
    out.update(by_age=by, share_age_0_4=by["0-4"]["share_plants"], share_age_0=float((d["age"] == 0).sum() / P),
               mean_age=float(d["age"].mean()), median_age=float(d["age"].median()),
               rel_size_age_0_4=by["0-4"]["size_rel_all"],
               age_hist_0_10={int(a): float((d["age"] == a).sum() / P) for a in range(11)})
    res[YEAR] = out
    print(YEAR, json.dumps(out, indent=1))
json.dump(res, open(OUT, "w"), indent=1)
