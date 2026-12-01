"""Tests of every assumption and open question in the v9 model. Each test changes one thing, holds the
other parameters at their calibrated values (v9_best.json), re-solves the economy (the eligible share e,
the permit price p and the equal limit L still clear the quota) and records:
  - the fit: the 8 calibration targets and the loss,
  - the three results: permit price, equal limit, and the cap use / binding pattern.
Writes tests_v9.json; TESTS.md reads it.

  python3 tests_v9.py [params.json]

Tests (numbers refer to TESTS.md):
  A1 eligibility redrawn over time (permits last 3 years: r = 1/3; every year: r = 1)
  A2 EPS workers less productive than Korean workers (survey Q14) and their full cost (Q13, Q21)
  A3 imperfect substitutes between Korean and EPS manual workers (eta = 0.95)
  A4 caps as actually applied (x 1.2: industry and region uplifts) and caps that bind more (x 0.5, x 0.25)
  A5 the size result at a smaller or larger EPS stock (x0.5, x2): caps bind more with more EPS workers
  A6 the fixed cost of using EPS and the cap-use tails (c_m x 0.5, x 0.25, survey money cost only)
  A7 bunching at the cap steps (model against the census)
  S  one-at-a-time sensitivity to each externally set parameter (xi, rho, delta, gamma)
"""
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

from calibrate_v9 import CFG, M, M19, FIXED, TARGETS, get, start_params
from eps_model import cap_2024
from eps_model_v8 import EPSModelV8, N_STEPS
from moments_v9 import book
from run_eps import cap_2019, SHOCK_YEARS
from run_v8 import build, lpy_design, summary, flat, KOREAN_BINS, USE_EDGES, A2_BINS

HERE = os.path.dirname(os.path.abspath(__file__))
PFILE = sys.argv[1] if len(sys.argv) > 1 else None


def params():
    if PFILE:
        d = json.load(open(PFILE))
        return {k: v for k, v in d.items() if k != "loss"}
    return dict(start_params(), **FIXED)


# ------------------------------------------------------------------ A1: redrawn eligibility
class Redraw(EPSModelV8):
    """Each year, with probability r, a plant's eligibility is redrawn (eligible with probability e).
    r = 0 is v8/v9 (permanent). The share of eligible entrants is still e, and e still clears the quota."""
    r_redraw = 0.0

    def _coupled(self, piE, piN, e):
        r, bd, sig = self.r_redraw, self.beta * (1 - self.delta), self.sig_e
        VE, VN = np.maximum(piE, 0), np.maximum(piN, 0)
        for _ in range(6000):
            mix = e * VE + (1 - e) * VN
            cE = bd * self.P @ ((1 - r) * VE + r * mix)
            cN = bd * self.P @ ((1 - r) * VN + r * mix)
            VE2 = piE + sig * np.logaddexp(0.0, cE / sig)
            VN2 = piN + sig * np.logaddexp(0.0, cN / sig)
            done = max(np.abs(VE2 - VE).max(), np.abs(VN2 - VN).max()) < 1e-9
            VE, VN = VE2, VN2
            if done:
                break
        mix = e * VE + (1 - e) * VN
        cE = bd * self.P @ ((1 - r) * VE + r * mix)
        cN = bd * self.P @ ((1 - r) * VN + r * mix)
        return VE, VN, 1 / (1 + np.exp(-cE / sig)), 1 / (1 + np.exp(-cN / sig))

    def _stationary2(self, stE, stN, e, sh):
        r, n, d = self.r_redraw, len(self.s), self.delta
        PT = self.P.T
        A = np.zeros((2 * n, 2 * n))
        A[:n, :n] = (1 - d) * (1 - r + r * e) * PT * stE[None, :]
        A[:n, n:] = (1 - d) * (r * e) * PT * stN[None, :]
        A[n:, :n] = (1 - d) * (r * (1 - e)) * PT * stE[None, :]
        A[n:, n:] = (1 - d) * (1 - r + r * (1 - e)) * PT * stN[None, :]
        b = np.concatenate([sh * e * self.nu, sh * (1 - e) * self.nu])
        mu = np.linalg.solve(np.eye(2 * n) - A, b)
        return mu[:n], mu[n:]

    def solve_given_x(self, x, regime):
        if regime not in ("current", "flat") or self.r_redraw == 0:
            return super().solve_given_x(x, regime)
        from scipy.optimize import brentq
        e = x if regime == "current" else self.e0
        nT = len(self.types)

        def entry_value(logw):
            w = np.exp(logw)
            blocks, ve = {}, 0.0
            for t in range(nT):
                bE, bN = self.blocks_def.index((t, True)), self.blocks_def.index((t, False))
                sE = self.static_block(bE, w, x, regime)
                sN = self.static_block(bN, w, x, regime)
                VE, VN, stE, stN = self._coupled(sE[0], sN[0], e)
                ve += self.types[t]["share"] * (e * self.nu @ VE + (1 - e) * self.nu @ VN)
                for b, s, V, st in ((bE, sE, VE, stE), (bN, sN, VN, stN)):
                    pi, h, k, m, y, rc = s
                    blocks[b] = dict(pi=pi, h=h, k=k, m=m, y=y, rc=rc, V=V, stay=st)
            entry_value.last = (w, blocks)
            return ve - self.ce

        logw = brentq(entry_value, np.log(1e-3), np.log(50.0), xtol=1e-9)
        entry_value(logw)
        w, blocks = entry_value.last
        kor, out_blocks = 0.0, []
        for t in range(nT):
            bE, bN = self.blocks_def.index((t, True)), self.blocks_def.index((t, False))
            sh = self.types[t]["share"]
            muE, muN = self._stationary2(blocks[bE]["stay"], blocks[bN]["stay"], e, sh)
            for b, mu1, el in ((bE, muE, True), (bN, muN, False)):
                B = blocks[b]
                B.update(block=b, type=t, eligible=el, share=sh * (e if el else 1 - e), mu1=mu1)
                kor += mu1 @ (B["h"] + B["k"])
                out_blocks.append(B)
        Me = self.N / max(kor, 1e-300)
        for B in out_blocks:
            B["mu"] = Me * B["mu1"]
        return dict(w=w, x=x, Me=Me, blocks=out_blocks, regime=regime)


def lpy_redraw(mod, res, kappa=0.2, periods=SHOCK_YEARS):
    """Lee-Peri-Yang closure design when eligibility is redrawn: the shocked plant's continuation keeps
    the chance of losing or regaining access."""
    out = res["out"]
    bd, r, e = mod.beta * (1 - mod.delta), mod.r_redraw, out["x"]
    Vs = {(B["type"], B["eligible"]): B["V"] for B in out["blocks"]}
    rows = []
    for B in out["blocks"]:
        u = B["m"] > 0
        if not u.any():
            continue
        t = B["type"]
        mix = e * Vs[(t, True)] + (1 - e) * Vs[(t, False)]
        pi_sh, *_ = mod.static_block(B["block"], out["w"], out["x"], "current", m_limit_by_s=(1 - kappa) * B["m"] + 1e-12)
        Vsh = B["V"]
        for _ in range(periods):
            c = bd * mod.P @ ((1 - r) * Vsh + r * mix)
            Vsh_new = pi_sh + mod.sig_e * np.logaddexp(0.0, c / mod.sig_e)
            Vsh = Vsh_new
        c = bd * mod.P @ ((1 - r) * Vsh + r * mix)
        p_sh = 1 / (1 + np.exp(-c / mod.sig_e))
        rows.append((B["mu"][u], (B["h"] + B["k"])[u], B["m"][u], (1 - mod.delta) * (B["stay"] - p_sh)[u]))
    wgt, n, m, extra = (np.concatenate(c) for c in zip(*rows))
    wgt = wgt / wgt.sum()
    tot = n + m
    q = mod.cap(n)
    exposure = q / (n + q)
    bins = np.eye(len(KOREAN_BINS) + 1)[np.digitize(n, KOREAN_BINS, right=True)]
    bins = bins[:, bins.sum(0) > 0]
    z = (tot - wgt @ tot) / np.sqrt(wgt @ (tot - wgt @ tot) ** 2)
    cubic = np.column_stack([np.ones_like(z), z, z ** 2, z ** 3])

    def coef(y, controls):
        X = np.column_stack([exposure, controls])
        return float(np.linalg.lstsq(X * np.sqrt(wgt)[:, None], y * np.sqrt(wgt), rcond=None)[0][0])

    use = m / q
    return dict(mean_share=float(wgt @ (m / tot)), workers=float(wgt @ tot), slope_bins=coef(extra, bins),
                slope_cubic=coef(extra, cubic), use_of_cap=float(wgt @ use), at_cap=float(wgt[use >= 1 - 1e-6].sum()),
                use_hist=np.histogram(use, bins=USE_EDGES, weights=wgt)[0].tolist())


# ------------------------------------------------------------------ building variants
def make(p, cap, Mx, v, e0=None):
    """One economy for variant v (dict): redraw r, productivity pi with cost phi0, eta, cap scale, quota scale."""
    pi_ = v.get("pi", 1.0)
    capscale = v.get("cap_scale", 1.0) * pi_                       # caps in efficiency units
    capf = (lambda n, c=cap, s=capscale: s * c(n)) if capscale != 1.0 else cap
    pp = dict(p, **v.get("params", {}))
    if "eta" in v:
        pp["eta"] = v["eta"]
    if v.get("redraw"):
        base = build(pp, Mx * v.get("quota_use", 1.0) * pi_, cap=capf, e0=e0)
        mod = Redraw.__new__(Redraw)
        mod.__dict__.update(base.__dict__)
        mod.r_redraw = v["redraw"]
    else:
        mod = build(pp, Mx * v.get("quota_use", 1.0) * pi_, cap=capf, e0=e0)
    if "phi0" in v:
        mod.phi = v["phi0"] / pi_
    return mod


def run_variant(item):
    name, v = item
    p = params()
    try:
        m24 = make(p, cap_2024, M, v)
        r24 = m24.solve("current")
        e0 = float(r24["out"]["x"])
        m19 = make(p, cap_2019, M19, v)
        r19 = m19.solve("current")
        b24, b19 = book(m24, r24), book(m19, r19)
        lp = lpy_redraw(m19, r19) if v.get("redraw") else lpy_design(m19, r19)
        b19["lpy"] = lp
        b19["slope_lpy"] = (lp["slope_bins"] + lp["slope_cubic"]) / 2
        mo = {2024: b24, 2019: b19}
        pi_ = v.get("pi", 1.0)
        fit = {}
        for t in TARGETS:
            val = get(mo[t["caps"]], t["moment"])
            if t["name"] in ("users_size",) and pi_ != 1.0:
                pass
            fit[t["name"]] = float(val)
        loss = float(sum(t["weight"] * ((fit[t["name"]] - t["value"]) / t["value"]) ** 2 for t in TARGETS))
        out = dict(fit=fit, loss=loss, e=e0, e_2019=float(r19["out"]["x"]), eq_error=float(max(r24["eq_error"], r19["eq_error"])),
                   at_cap_2024=b24.get("at_or_above_cap"), at_cap_2019=lp["at_cap"], cap_use_2024=b24.get("cap_use_mean"),
                   use_hist_2019=lp["use_hist"], slope_lpy=b19["slope_lpy"], exit_users=b24["exit_users"], exit_nonusers=b24["exit_nonusers"],
                   eps_per_user=b24["eps_per_user"], groups=b24["groups"])
        if v.get("results", True):
            mp = make(p, cap_2024, M, v)
            rp = mp.solve("neutral")
            mf = make(p, cap_2024, M, v, e0=e0)
            rf = mf.solve("flat")
            s0, sp, sf = summary(r24), summary(rp), summary(rf)
            Mx = M * v.get("quota_use", 1.0) * pi_
            phi_eff = getattr(m24, "phi", 1.0)
            kw = lambda s: s["net_Y"] - s["w"] * Mx * phi_eff
            out.update(price=float(sp["net_Y"] / s0["net_Y"] - 1), equal=float(sf["net_Y"] / s0["net_Y"] - 1),
                       price_korean=float(kw(sp) / kw(s0) - 1), equal_korean=float(kw(sf) / kw(s0) - 1),
                       price_as_pay=float((sp["net_Y"] + sp["cost_premium"]) / (s0["net_Y"] + s0["cost_premium"]) - 1),
                       p=float(rp["out"]["x"]), L=float(rf["out"]["x"]))
        if v.get("bunching"):
            out["bunching"] = bunching(m24, r24)
        return name, out
    except Exception as ex:                       # report, do not hide
        return name, dict(error=repr(ex))


# ------------------------------------------------------------------ A7: bunching at cap steps
def bunching(mod, r):
    """Plant mass in the bin just at/above each cap step against the average of the 4 neighboring bins
    (2 below, 2 above), for Korean workers n = h + k (the legal count) and total workers h + k + m
    (the census count). Ratio 1 = no bunching. All plants and EPS users."""
    out = r["out"]
    mu, h, k, m = flat(out, "mu"), flat(out, "h"), flat(out, "k"), flat(out, "m")
    res = {}
    for lab, size in (("korean", h + k), ("total", h + k + m)):
        for who, sel in (("all", np.ones_like(mu, bool)), ("users", m > 0)):
            row = {}
            for st in N_STEPS:
                b = lambda a: float(mu[sel & (size >= a) & (size < a + 1)].sum())
                at = b(st)
                nb = np.mean([b(st - 2), b(st - 1), b(st + 1), b(st + 2)])
                row[str(st)] = dict(at=at, neighbors=nb, ratio=at / nb if nb > 0 else None,
                                    share_of_group=at / max(float(mu[sel].sum()), 1e-300))
            res[f"{lab}_{who}"] = row
    return res


# ------------------------------------------------------------------ the list
PI_MID = round((73.7 + 87.3 + 95.9) / 3 / 100, 3)       # survey Q14 means by tenure (<1, 1-2, 3-5 years), Korean = 100
PI_LOW = 0.737
PHI0 = round(220 / 250 * (1 + 20 / 220), 3)              # EPS wage + dorm/meal, over the Korean wage (survey medians Q13, Q21)
VARIANTS = {
    "base": dict(bunching=True),
    "A1_redraw_3yr": dict(redraw=1 / 3),
    "A1_redraw_1yr": dict(redraw=1.0),
    "A2_productivity_mid": dict(pi=PI_MID, phi0=PHI0),
    "A2_productivity_low": dict(pi=PI_LOW, phi0=PHI0),
    "A3_eta_095": dict(eta=0.95),
    "A4_caps_x1.2_uplifts": dict(cap_scale=1.2),
    "A4_caps_x0.5": dict(cap_scale=0.5),
    "A4_caps_x0.25": dict(cap_scale=0.25),
    "A5_quota_x0.5": dict(quota_use=0.5),
    "A5_quota_x2": dict(quota_use=2.0),
    "A6_cm_x0.5": dict(params_scale=dict(cm=0.5), results=False),
    "A6_cm_x0.25": dict(params_scale=dict(cm=0.25), results=False),
    "A6_cm_survey_money": dict(params=dict(cm=CFG["q21_cost_lower_bound"]["cm_money_only"]), results=False),
    "S_xi_0.22": dict(params=dict(xi=0.22)),
    "S_sigma_1.4": dict(params=dict(rho=round(1 - 1 / 1.4, 4))),
    "S_sigma_2.0": dict(params=dict(rho=0.5)),
    "S_delta_0.003": dict(params=dict(delta=0.003)),
    "S_gamma_ccdf": dict(params=dict(gamma=round(1.556 / (1 - FIXED["alpha"]), 3))),
    "S_psi_x0.8": dict(params_scale=dict(psi=0.8)),
    "S_psi_x1.2": dict(params_scale=dict(psi=1.2)),
}


def resolve(v, p):
    v = dict(v)
    if "params_scale" in v:
        v["params"] = {k: p[k] * s for k, s in v.pop("params_scale").items()}
    return v


if __name__ == "__main__":
    p = params()
    items = [(k, resolve(v, p)) for k, v in VARIANTS.items()]
    only = os.environ.get("ONLY")
    if only:
        items = [it for it in items if it[0] in only.split(",")]
    with Pool(int(os.environ.get("PROCS", 8))) as pool:
        res = dict(pool.map(run_variant, items, chunksize=1))
    meta = dict(params=p, pi_mid=PI_MID, pi_low=PI_LOW, phi0=PHI0,
                targets={t["name"]: t["value"] for t in TARGETS}, variants={k: v for k, v in items})
    path = os.path.join(HERE, os.environ.get("OUT", "tests_v9.json"))
    old = json.load(open(path)) if (only and os.path.exists(path)) else {}
    old.setdefault("runs", {}).update(res)
    old["meta"] = meta
    json.dump(old, open(path, "w"), indent=1, default=float)
    for k, v in res.items():
        if "error" in v:
            print(k, "ERROR", v["error"])
        else:
            print(f"{k:<24} loss {v['loss']:.3f} e {v['e']:.3f} price {100 * v.get('price', np.nan):+.3f}% "
                  f"equal {100 * v.get('equal', np.nan):+.4f}% at-cap24 {v['at_cap_2024']} slope {v['slope_lpy']:.3f}")
    print("DONE")
