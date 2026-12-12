"""Dec 8 final presentation (draft): writes the slides into a deck folder from the v9 results and data files.
Usage: build.py <deck root> <first page number>. Image URLs come from blobs.json. Every number is read from a file.
Audience: people who do not know the topic. Presenters by part: PARTS below."""
import json, os, sys

ROOT, FIRST = sys.argv[1], int(sys.argv[2])
FINAL = os.environ.get("FINAL") == "1"   # the standalone final deck: the Dec 8 talk plus the changes made after it
SL = os.path.join(ROOT, "project/slides")
HERE = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(HERE, "../../hopenhayn_project/eps_model/")
R = json.load(open(E + "results_v9.json"))
CFG = json.load(open(E + "targets_v9.json"))
H = json.load(open(os.path.join(HERE, "../../bunching/cap_use_hist.json")))
PE = json.load(open(os.path.join(HERE, "../../bunching/premium_evidence.json")))
SB = json.load(open(E + "baseline/survey_binding.json"))
ML = json.load(open(os.path.join(HERE, "mlfs_2026h1.json")))
RV = json.load(open(E + "v8_review.json"))
BLOB = json.load(open(os.path.join(HERE, "blobs_final.json" if FINAL else "blobs.json")))   # image addresses differ by deck
MIN = json.load(open(os.path.join(HERE, "../../data_requests/ministry_response_2026-11-30.json")))
TD = {d["title"].split(".")[0]: d for d in json.load(open(E + "tests_data.json"))["items"]}
TG = {t["name"]: t for t in CFG["targets"]}
WP, WK = MIN["e9_workplaces_mfg"], MIN["e9_workers_mfg"]
PER = lambda y: WK[y] / WP[y]
FF = json.load(open(os.path.join(HERE, "figs_v9_facts.json")))
TP = E + "tests_v9.json"
TR = json.load(open(TP))["runs"] if os.path.exists(TP) else {}
RCP = E + "recal_v10.json"
RC = json.load(open(RCP)) if os.path.exists(RCP) else {}
RC_LAB = {"R_xi_0.22": "Premium slope ξ = 0.22", "R_sigma_1.4": "Elasticity core/manual 1.4", "R_sigma_2.0": "Elasticity core/manual 2.0",
          "R_delta_0.003": "Exogenous exit δ = 0.3%", "R_gamma_ccdf": "Pareto tail, census CCDF slope",
          "R_productivity_mid": "E-9 workers 86% as productive, full cost", "R_productivity_low": "E-9 workers 74% as productive, full cost",
          "R_sig_e_0.05": "Exit taste shock 0.05", "R_alpha_0.62": "Returns to scale 0.62", "R_alpha_0.72": "Returns to scale 0.72",
          "R_no_ministry_targets": "Without the two Ministry targets", "R_rho_s_0.80": "Persistence ρ<sub>s</sub> = 0.80",
          "R_rho_s_0.95": "Persistence ρ<sub>s</sub> = 0.95"}
D8N = [d for d in json.load(open(E + "tests_data.json"))["items"] if d.get("numbers")][0]["numbers"]
P, C = R["params"], R["changes"]
B24, B19 = R["moments_2024"], R["moments_2019"]
RUNS = R["runs"]
AP = json.load(open(E + "access_price.json"))                       # permit price with restricted access (after Dec 8)
WD = json.load(open(E + "welfare_decomp.json"))["price_vs_2024"]    # where the consumption gain comes from
MSH = json.load(open(os.path.join(HERE, "../../bunching/manufacturing_share_2024.json")))
C19 = json.load(open(os.path.join(HERE, "../../bunching/census_targets_2019.json")))
YSC = {r["z0"]: r for r in json.load(open(E + "young_scan.json"))}
YV = json.load(open(E + "young_v11.json"))
SV = json.load(open(E + "survival_v11.json"))                          # Statistics Korea survival of new firms (Dec 12)
R0 = json.load(open(E + "results_v9_noage.json"))                   # v10 baseline: z0 = 0, age moments not targeted
L0 = json.load(open(E + "v9_best_noage.json"))["loss"]
M0, C0 = R0["moments_2024"], R0["changes"]

ORDER = ["dec8-cover", "dec8-answer", "dec8-shortage", "dec8-eps", "dec8-caps", "dec8-question",
         "dec8-data", "dec8-fact-users", "dec8-fact-capuse", "dec8-fact-2023", "dec8-fact-access", "dec8-fact-hiring", "dec8-fact-wages",
         "dec8-model-map", "dec8-model-prod", "dec8-model-premium", "dec8-model-rules", "dec8-model-plant", "dec8-model-eq", "dec8-experiments",
         "dec8-params", "dec8-fit", "dec8-valid-hist", "dec8-res-equal", "dec8-res-why", "dec8-res-tilt",
         "dec8-res-price", "dec8-res-quota", "dec8-res-summary", "dec8-robust-a", "dec8-policy", "dec8-limits", "dec8-refs",
         # backup slides, for questions
         "dec8-approach", "dec8-valid-size", "dec8-valid-who", "dec8-res-mech", "dec8-robust-b"]
if FINAL:
    ORDER = ["dec8-cover", "dec8-answer", "dec8-shortage", "dec8-eps", "dec8-caps", "dec8-eligibility", "dec8-question",
             "dec8-data", "dec8-fact-users", "dec8-fact-capuse", "dec8-fact-2023", "dec8-fact-access", "dec8-fact-hiring", "dec8-fact-wages",
             "dec8-model-map", "dec8-model-prod", "dec8-model-premium", "dec8-model-rules", "dec8-model-plant", "dec8-model-eq", "dec8-model-why", "dec8-experiments",
             "dec8-params", "dec8-fit", "dec8-untargeted", "dec8-valid-hist", "dec8-res-equal", "dec8-res-why", "dec8-res-tilt",
             "dec8-res-price", "dec8-res-access", "dec8-res-decomp", "dec8-res-quota", "dec8-res-summary", "dec8-robust-a", "dec8-young",
             "dec8-policy", "dec8-limits", "dec8-advice", "dec8-links", "dec8-refs",
             "dec8-approach", "dec8-valid-size", "dec8-valid-who", "dec8-res-mech", "dec8-robust-b"]
BACKUP = ORDER[ORDER.index("dec8-refs") + 1:]
TOTAL = FIRST - 1 + len(ORDER)
NUMBERED = ORDER[:ORDER.index("dec8-links" if FINAL else "dec8-limits") + 1]       # references and backup slides carry no page number
LAST = FIRST - 1 + len(NUMBERED)
PG = {k: FIRST + i for i, k in enumerate(ORDER)}
SERIF, SANS = "'Source Serif 4', Georgia, serif", "'IBM Plex Sans', Arial, sans-serif"
NAVY, INK, BODY, MUTED, RUST, STEEL = "#000000", "#000000", "#000000", "#6b6b6b", "#a8432c", "#2f5d8a"
COURSE = "ISA6327 Topics in Macroeconomics · Prof. Sewon Hur · " + ("December 15, 2026" if FINAL else "December 8, 2026")
LOGO = BLOB.get("_logo", "/_blob/921ccfeb3c9f6d9c3ed1cc4a5be8bdd4")
REPO = "https://github.com/kimmireu0921/Topics-In-Macroeconomics"
DECK_ALL = "https://claude.ai/artifact/232yGbzBu7EdLqBGKQZ3jE"         # every talk of the semester
DECK_FINAL = "https://claude.ai/artifact/15ENfEoXZsK8TApxN9TK7r"       # this final version only
EQS = ["(1) y = s·(h^ρ + λₜ ℓ^ρ)^(α/ρ), ℓ = k + m", "(2) cost of k = w·(1 + ψ(1 + h)^−ξ); of m = w", "(3) Eligible (share e): m ≤ q(h + k), h + k &lt; 300",
       "(4) Price: m at w + p; equal limit: m ≤ L", "(5) Stay with Pr(stay | s); entry: ∫V dν = cₑ", "(6) Σμ(h + k) = N, Σμ m = M"]
if FINAL:   # notation after Dec 8: j for the plant type (t read as time), the productivity argument written out, E-9 summed over eligible plants
    EQS = [e.replace("λₜ", "λ<sub>j</sub>") for e in EQS]
    EQS[4] = "(5) Stay with Pr(stay | s); entry: ∫V(s) dν(s) = cₑ"
    EQS[5] = "(6) Σ∫(h + k) dμ = N, Σ<sub>j</sub>∫m dμ<sub>j,1</sub> = M"


def pct(x, d=0, sign=False):
    v = round(100 * x, d) + 0.0
    if v == 0:
        return f"{0:.{d}f}%"
    return f"{v:{'+' if sign else ''}.{d}f}%".replace("-", "−")


def page(i, dark=False):
    if i not in NUMBERED:
        return ""
    return (f'<p style="position:absolute; right:128px; bottom:40px; width:160px; font-family:{SANS}; font-size:24px; '
            f'text-align:right; color:{"#c9d1de" if dark else MUTED}">{PG[i]} / {LAST}</p>')


def course():
    return (f'<p style="position:absolute; bottom:12px; left:128px; width:1400px; font-family:{SANS}; font-size:17px; '
            f'color:{MUTED}">{COURSE}</p>')


def logo():
    return f'<img src="{LOGO}" alt="Logo" style="position:absolute; right:8px; bottom:952.01px; width:112.01px; height:114.78px">'


def foot(t):
    return f'<p style="position:absolute; bottom:40px; left:128px; width:1440px; font-family:{SANS}; font-size:22px; color:{MUTED}">{t}</p>'


def h2(t):
    return f'<h2 style="font-family:{SERIF}; font-size:50px; font-weight:600; line-height:1.15; color:{NAVY}">{t}</h2>'


def h3(t):
    return f'<h3 style="font-family:{SERIF}; font-size:32px; font-weight:600; color:{NAVY}">{t}</h3>'


def kicker(t):
    return ""                     # no eyebrow labels above titles (deck rule)


def eqs(on):
    cells = "".join(f'<p style="font-family:{SERIF}; font-size:24px; font-weight:{600 if i + 1 in on else 400}; line-height:1.4; '
                    f'color:{"#000000" if i + 1 in on else "#9a9a9a"}">{e}</p>' for i, e in enumerate(EQS))
    return (f'<div style="position:absolute; top:880px; left:128px; width:1664px; height:108px; display:grid; '
            f'grid-template-columns:1fr 1fr 1fr; padding:12px 24px; background:#f4f7fb; border-top:2px solid #d8dee8">{cells}</div>')


def table(rows, widths, size=24, hi=()):
    head = "".join(f'<th style="width:{w}%">{c}</th>' for c, w in zip(rows[0], widths))
    out = [f"<tr>{head}</tr>"]
    for i, r in enumerate(rows[1:]):
        bg = ' style="background:#fbefea"' if i in hi else (' style="background:#f4f7fb"' if i % 2 else "")
        out.append(f"<tr{bg}>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
    return f'<table style="font-family:{SANS}; font-size:{size}px; color:{INK}">{"".join(out)}</table>'


def box(t, size=25):
    return (f'<p style="padding:20px 28px; font-family:{SANS}; font-size:{size}px; line-height:1.4; color:{INK}; '
            f'background:#e8eef6; border-left:6px solid {STEEL}; border-radius:12px">{t}</p>')


def card(big, small, hi=False):
    st = f"background:#fbefea; border:3px solid {RUST}" if hi else "background:#f4f7fb; border:1px solid #d8dee8"
    return (f'<div style="display:flex; flex-direction:column; gap:8px; padding:24px 28px; {st}; border-radius:12px">'
            f'<p style="font-family:{SERIF}; font-size:58px; font-weight:600; line-height:1.1; color:{RUST if hi else NAVY}">{big}</p>'
            f'<p style="font-family:{SANS}; font-size:25px; line-height:1.3; color:{BODY}">{small}</p></div>')


def cards(items):
    return f'<div style="display:grid; gap:24px; grid-template-columns:{" ".join(["1fr"] * len(items))}">{"".join(items)}</div>'


def row(*parts):
    return f'<div style="display:flex; flex-direction:row; gap:32px">{"".join(parts)}</div>'


def col(html, flex=1):
    return f'<div style="display:flex; flex-direction:column; gap:20px; flex:{flex}">{html}</div>'


def fig(name, w, h, alt):
    return f'<img src="{BLOB[name]}" alt="{alt}" style="width:{w}px; height:{h}px; object-fit:contain">'


def bullets(items, size=26):
    return f'<ul style="font-family:{SANS}; font-size:{size}px; line-height:1.4; color:{BODY}">{"".join(f"<li>{i}</li>" for i in items)}</ul>'


def eqbox(e, size=30):
    return f'<p style="font-family:{SERIF}; font-size:{size}px; line-height:1.35; color:{NAVY}; padding:14px 24px; background:#f4f7fb; border-radius:12px">{e}</p>'



def eqrows(rows, size=26):
    """Labeled equations: a bold label and a short gloss on the left, the equation on the right."""
    cells = "".join(f'<div style="font-family:{SANS}; font-size:{size - 2}px; line-height:1.3; color:{INK}"><b>{a}</b><br>'
                    f'<span style="color:{MUTED}">{g}</span></div><p style="font-family:{SERIF}; font-size:{size}px; line-height:1.35; color:{NAVY}">{e}</p>'
                    for a, g, e in rows)
    return (f'<div style="display:grid; grid-template-columns:400px 1fr; column-gap:28px; row-gap:18px; align-items:center; '
            f'padding:20px 24px; background:#f4f7fb; border-radius:12px">{cells}</div>')


def photo(name, h, alt, pos="center"):
    return (f'<div style="height:{h}px; border-radius:12px; overflow:hidden"><img src="{BLOB[name]}" alt="{alt}" '
            f'style="width:100%; height:100%; object-fit:cover; object-position:{pos}"></div>')


ICON = {
    "entry": '<path d="M8 52V28l14 8V28l14 8V20h8v32z" fill="none" stroke-width="3"/><path d="M52 10v16M44 18h16" stroke-width="3"/>',
    "hire": '<circle cx="22" cy="20" r="7" fill="none" stroke-width="3"/><circle cx="42" cy="20" r="7" fill="none" stroke-width="3"/>'
            '<path d="M10 50c0-9 5-15 12-15s12 6 12 15M30 50c0-9 5-15 12-15s12 6 12 15" fill="none" stroke-width="3"/>',
    "make": '<circle cx="32" cy="32" r="9" fill="none" stroke-width="3"/><path d="M32 8v8M32 48v8M8 32h8M48 32h8M15 15l6 6M43 43l6 6'
            'M15 49l6-6M43 21l6-6" stroke-width="3"/>',
    "exit": '<path d="M10 8h26v48H10z" fill="none" stroke-width="3"/><path d="M30 32h26M46 22l10 10-10 10" fill="none" stroke-width="3"/>',
}


def icon(k):
    return (f'<svg width="64" height="64" viewBox="0 0 64 64" stroke="{STEEL}" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICON[k]}</svg>')

SCRIPT = {}


def notes(blocks, sid=None):
    if sid:
        SCRIPT[sid] = blocks
    text = "<br><br>".join(f"[{a}]<br>{b}" for a, b in blocks)
    assert len(text) <= 4000, len(text)
    return f"<aside>{text}</aside>"


import re as _re
_FS = os.path.join(HERE, "font_scale_final.json" if FINAL else "font_scale.json")
SCALE = json.load(open(_FS)) if os.path.exists(_FS) else {}


def scale_fonts(body, k):
    """Scale the body text of one slide by k (set per slide in font_scale.json by fit_fonts.py, so text fills the
    slide without overflowing). Titles (h2) and absolutely placed elements (footnotes, page numbers) keep their size."""
    if abs(k - 1) < 1e-9:
        return body
    def tag(m):
        name, style = m.group(1), m.group(3)
        if name == "h2" or "position:absolute" in style:
            return m.group(0)
        style = _re.sub(r"font-size:(\d+(?:\.\d+)?)px", lambda f: f"font-size:{round(float(f.group(1)) * k)}px", style)
        return f'<{name}{m.group(2)}style="{style}"'
    return _re.sub(r'<(\w+)([^>]*?)style="([^"]*)"', tag, body)


PARTS = [("Julian", "dec8-cover"), ("Mimi", "dec8-data"), ("Benjamin", "dec8-model-map"), ("Sara", "dec8-params"),
         ("Donny", "dec8-res-price")]                  # presenter of each part, from the slide where the part starts
PRESENTER = {}
for _n, (_name, _start) in enumerate(PARTS):
    _end = ORDER.index(PARTS[_n + 1][1]) if _n + 1 < len(PARTS) else ORDER.index("dec8-refs") + 1
    for _k in ORDER[ORDER.index(_start):_end]:
        PRESENTER[_k] = _name
for _k in BACKUP:
    PRESENTER[_k] = None


J_FIX = [("Σ<sub>t,ι</sub> ∫m dμ<sub>t,ι</sub> = M", "Σ<sub>j</sub> ∫m dμ<sub>j,1</sub> = M"),
         ("<sub>t,1</sub> dν", "<sub>j,1</sub>(s) dν(s)"), ("<sub>t,0</sub> dν", "<sub>j,0</sub>(s) dν(s)"),
         ("<sub>t,ι</sub>", "<sub>j,ι</sub>"), ("<sub>f,t</sub>", "<sub>f,j</sub>"), ("f<sub>t</sub>", "f<sub>j</sub>"), ("λ<sub>t</sub>", "λ<sub>j</sub>"),
         ("Σ<sub>t</sub>", "Σ<sub>j</sub>"), ("μ<sub>t</sub>", "μ<sub>j</sub>"), ("Pr(t)", "Pr(j)"), ("type t ∈", "type j ∈")]


def presenter(i, dark=False):
    if FINAL or i not in PRESENTER:
        return ""
    return (f'<p style="position:absolute; top:56px; right:136px; width:480px; font-family:{SANS}; font-size:24px; font-weight:600; '
            f'text-align:right; color:{"#c9d1de" if dark else MUTED}">{"Presenter: " + PRESENTER[i] if PRESENTER[i] else "Backup slide"}</p>')


def write(i, body, blocks, on=None):
    band = on is not None
    body = scale_fonts(body, SCALE.get(i, SCALE.get("*", 1.0))) + presenter(i)
    if FINAL:
        for a, b in J_FIX:
            body = body.replace(a, b)
    html = (f'<section id="{i}" data-transition="fade" style="display:flex; flex-direction:column; gap:24px; padding:120px 128px {220 if band else 140}px; background:#ffffff">\n'
            f'{body}{eqs(on) if band else ""}{page(i)}{course()}{logo()}{notes(blocks, i)}\n</section>\n')
    open(os.path.join(SL, i + ".html"), "w").write(html)


def get(d, key):
    for part in key.split("."):
        d = d[part]
    return d


# ------------------------------------------------------------------ numbers
e24, e19 = R["e_2024"], R["e_2019"]
price, eq24, eq19, noeps = C["price_vs_2024"], C["equal_vs_2024"], C["equal_vs_2019"], C["no_eps_vs_2024"]
q125 = C["quota"]["1.25"]
TILT = {float(k): v["net_Y"] for k, v in C["tilt"].items()}
tilt_best_S = max(TILT, key=TILT.get)
tilt_best, tilt_worst = TILT[tilt_best_S], min(TILT.values())
eq_main = max(abs(eq24["net_Y"]), abs(eq19["net_Y"]))
pr_run = RUNS["price"]
p_price, w_price = pr_run["x"], pr_run["w"]
L24 = RUNS["equal_2024"]["x"]
PREM = lambda h: 1 + P["psi"] * (1 + h) ** -P["xi"]
manual_ratio = P["lamB"] ** (1 / (1 - P["rho"]))
hist = RUNS["hist_2019"]
plans = RUNS["plans"]
byh_t, byh_p = RUNS["today_2024"]["by_h"], RUNS["price"]["by_h"]
G = B24["groups"]
CAP24 = [["Korean workers", "1–10", "11–50", "51–100", "101–150", "151–200", "201–299", "300+"],
         ["2024 cap", "n + 10", "min(30, 2n)", "35", "40", "50", "60", "not eligible"]]
CAP19 = [["Korean workers", "1–5", "6–10", "11–30", "31–50", "51–100", "101–150", "151–200", "201–299"],
         ["2019 cap", "5", "7", "10", "12", "15", "20", "25", "30"]]
surv_tot = SB["by_total_workers"]
pe = PE["by_korean_workers"]

# ------------------------------------------------------------------ 1. cover
open(os.path.join(SL, "dec8-cover.html"), "w").write(f'''<section id="dec8-cover" data-transition="fade" style="background:#14213d">
<img src="{BLOB['banwol_1979.jpg']}" alt="Factories of the Banwol industrial complex, Ansan, 1979" style="position:absolute; left:0; top:0; width:1920px; height:1080px; object-fit:cover">
<div style="position:absolute; left:0; top:0; width:1920px; height:1080px; background:rgba(20,33,61,0.84)"></div>
<p style="position:absolute; top:120px; left:128px; width:1600px; font-family:{SANS}; font-size:30px; color:#c9d1de">{COURSE}</p>
<h1 style="position:absolute; top:200px; left:128px; width:1664px; font-family:{SERIF}; font-size:84px; font-weight:600; line-height:1.1; color:#f7f5f0">Who should get Korea's<br>guest workers?</h1>
<p style="position:absolute; top:420px; left:128px; width:1664px; font-family:{SANS}; font-size:36px; line-height:1.4; color:#c9d1de">Plant size, access and output under the Employment Permit System</p>
{'<p style="position:absolute; top:470px; left:128px; width:1664px; font-family:' + SANS + '; font-size:26px; color:#e9c46a">Final version, with the changes made after the December 8 talk</p>' if FINAL else ''}
<p style="position:absolute; top:{560 if FINAL else 520}px; left:128px; width:1600px; padding-left:28px; border-left:6px solid #e07a5f; font-family:{SERIF}; font-size:38px; line-height:1.3; color:#f7f5f0">Does tying EPS workers to plant size distort which plants operate and grow, and how much would output change if the same workers were allocated differently?</p>
<p style="position:absolute; bottom:96px; left:128px; width:1664px; font-family:{SANS}; font-size:26px; line-height:1.5; color:#f7f5f0">Sara Ambre Chekroune · Yitang Donny Chen · Kim Mireu (Mimi) · Julian Henry Raymundo · Zachary Benjamin Yoo<br><span style="color:#c9d1de">Yonsei University GSIS</span></p>
<p style="position:absolute; bottom:40px; left:128px; width:1300px; font-family:{SANS}; font-size:16px; color:#9aa6b8">Photo: Banwol industrial complex, Ansan, December 1979 (KOGL Type 1, via Wikimedia Commons)</p>{presenter("dec8-cover", dark=True)}{page("dec8-cover", dark=True)}{logo()}{notes(sid="dec8-cover", blocks=[("Title", '''"This is the final version of our project. Korea brings in low-skilled foreign workers through the Employment Permit System, or EPS, and the law ties how many a plant can hire to its size. We ask whether that costs output, and what a different allocation of the same workers would do. Compared with the December 8 talk, it adds the changes we made after the professor's comments."''')] if FINAL else [("Title", '''"Good afternoon, everyone. I'm Julian, and I'm presenting today with Mimi, Benjamin, Sara and Donny. Korea brings in low-skilled foreign workers through what's called the Employment Permit System, or EPS. Our question is simple: who should get those workers? The law ties how many a plant can hire to its size, and we ask whether that costs the economy output."''')])}
</section>
''')

# ------------------------------------------------------------------ 2. the answer first
write("dec8-answer", f"""{kicker("Our answer, in one slide")}{h2("The size rule barely matters; access and the number of EPS workers do")}
{cards([card(pct(eq24['net_Y'], 2), "change in net output if every eligible plant got the <b>same cap</b>, with no link to size"),
        card(pct(price['net_Y'], 2, True), "if the same EPS workers went to <b>any plant willing to pay a permit price</b>", True),
        card(pct(q125['net_Y'], 1, True), "if <b>wider eligibility</b> put 25% more EPS workers to use" if FINAL else "if there were <b>25% more EPS workers</b>, through wider access")])}
{box("Why: the legal caps rarely bind, in our model and in the data (when caps more than doubled in 2023, EPS firms barely grew their EPS workforce). What holds plants back is whether they can use EPS at all. The price gain depends on how costly it is for small plants to hire Korean manual workers, and on how productive EPS workers are.")}
{foot("Model of Korean manufacturing calibrated to 2024 and 2019 data; same total EPS workers in the first two experiments.")}""",
      [("Why start here", f'''"Let me give you the answer up front, so you know where we're going. There are three numbers on this slide."'''),
       ("Cards", f'''"First, if we cut the link between plant size and the cap, output basically doesn't change. Second, if we let any plant buy permits at a price, with the same number of workers, output goes up by about {pct(price["net_Y"], 1)}. And third, if 25 percent more EPS workers were actually in use, output would go up by about {pct(q125["net_Y"], 1)}."'''),
       ("Box", f'''"So the size rule isn't really the problem. The caps rarely bind. What holds plants back is whether they can use EPS at all. The rest of the talk shows you why. Let me start with the problem EPS is meant to solve."''')])

# ------------------------------------------------------------------ 3. background: shortage
write("dec8-shortage", f"""{kicker("Background")}{h2("Korean manufacturers, especially small ones, cannot find manual workers")}
{fig("fig_hiring.png", 1664, 540, "Hiring difficulty by size: survey and Ministry establishment survey")}
{box(f"Among EPS firms that tried to hire Koreans, {pct(PE['share_with_difficulty'])} had difficulty, and {pct(PE['reason_no_applicants'])} of those said the main reason was <b>no applicants</b>; only {pct(PE['reason_labor_cost'])} said labor costs.", 24)}
{foot("Left: KDI–World Bank EPS survey 2019 (772 manufacturers), Q4 and Q6. Right: 고용노동부, 직종별사업체노동력조사 2026 상반기, table 1-1, manufacturing.")}""",
      [("Left", f'''"Korean manufacturers have a hard time finding manual workers, and small ones most of all. In our firm survey we can compare how many Korean production workers a firm planned to hire last year with how many it actually hired. The smallest firms left {pct(pe["1-5"]["unfilled_manual_aggregate"])} of those jobs unfilled. For firms with more than 50 Korean workers, it's only {pct(pe["51-plus"]["unfilled_manual_aggregate"])}."'''),
       ("Right", f'''"And it's not just our survey. Official data for all manufacturing plants show the same pattern. The share of jobs plants need but can't fill goes from 4 percent at the smallest plants down to 2 percent at plants with 100 to 299 workers."'''),
       ("Box", f'''"When you ask firms why, most of them don't say pay. They say nobody applies. That's the gap EPS is supposed to fill."''')])

# ------------------------------------------------------------------ 4. EPS
write("dec8-eps", f"""{kicker("Background")}{h2("The Employment Permit System (EPS) fills that gap with foreign workers")}
{row(col(bullets([
    "Since 2004, Korea admits low-skilled foreign workers on <b>E-9 visas</b> for fixed-term contracts",
    f"Manufacturing employs most of them: <b>{WK['2024']:,}</b> E-9 workers at the end of 2024, <b>{pct(CFG['quota']['eps_share_of_workers'], 1)}</b> of manufacturing workers",
    f"Workers cannot choose their first employer; they may change workplaces with approval ({MIN['workplace_changes_approved_all']['2024']:,} changes in 2024)",
    "The government sets a yearly <b>quota</b>; firms apply and are ranked by points",
    "A firm may hire E-9 workers only if it is <b>eligible</b>, and only up to a <b>legal cap</b> that depends on its number of insured Korean workers",
    f"{pct(TG['users']['value'])} of manufacturing plants ({WP['2024']:,}) employ E-9 workers"], 24), 1.1),
     col(fig("fig_e9_trend.png", 720, 519, "E-9 workers in manufacturing, 2015 to 2025"), 0.9))}
{foot("Ministry of Employment and Labor, reply to our disclosure request (Nov 30, 2026): E-9 workers and workplaces by industry, year-end; MDIS business census 2024.")}""",
      [("Left", f'''"So what is EPS? It's Korea's main way of bringing in low-skilled foreign workers, on what's called the E-9 visa. Most of them work in manufacturing, about {pct(CFG["quota"]["eps_share_of_workers"])} of all manufacturing workers. Workers don't pick their first employer. The government does the matching, and moving later needs approval. Every year there's a quota, and firms apply and get ranked by points. Two rules matter for us. A firm has to be eligible, and even then it can only hire up to a legal cap that grows with its number of Korean workers. That cap is what our project is about."'''),
       ("Chart", f'''"On the right is the number of E-9 workers in manufacturing, from the Ministry. It was flat at around 180 thousand before COVID. It dropped to {WK["2021"] // 1000} thousand when entry stopped in 2020 and 2021. And now it's at a record, {WK["2025"] // 1000} thousand."''')])

# ------------------------------------------------------------------ 5. caps
write("dec8-caps", f"""{kicker("The rule we study")}{h2("The legal cap rises with plant size, but much more slowly than the plant")}
{fig("fig_caps.png", 1664, 520, "Legal cap on E-9 workers by insured Korean workers: three schedules, 2015 to 2025")}
{box("A plant with 5 Korean workers may hire up to 15 EPS workers (3 for every Korean worker); a plant with 200 may hire only 50 (1 for every 4). <b>The rule favors small plants.</b> If small plants are less productive, tying permits to size could keep weak plants alive and hold strong plants back.", 24)}
{foot("Base caps by insured Korean workers, Ministry reply (Nov 30, 2026), annex 1. Plants with 300 or more workers are not eligible. Caps are 20% higher in listed industries and outside the capital area; the two stack.")}""",
      [("Chart", f'''"Here's what that cap looks like. The orange line is the schedule until 2022, which is what our 2019 survey firms faced. The blue line is today's, since September 2023. A plant with up to 10 Korean workers can hire its number of Koreans plus 10. Above that, the cap goes up in steps, to a maximum of 60."'''),
       ("Box", f'''"Now look at the ratio. A small plant can hire three EPS workers for every Korean worker. A large one gets only one for every four. Economists tend to worry about rules like this, because rules that favor small firms can keep unproductive firms alive. That's exactly the worry we want to test."''')])

# ------------------------------------------------------------------ 6. question and literature
write("dec8-question", f"""{kicker("Research question")}{h2("Does the size rule cost output, and would another allocation do better?")}
{row(col(h3("What we ask") + bullets([
    "Does tying EPS workers to plant size distort which plants operate and how large they grow?",
    "With the <b>same number</b> of EPS workers, how much would output change if they were allocated differently?",
    "How does that compare with simply having more EPS workers?"], 25)),
     col(h3("What is known") + bullets([
    "Size-dependent rules can lower output by distorting firm size: Guner, Ventura and Xu (2008); Garicano, Lelarge and Van Reenen (2016)",
    "EPS firms more exposed to the 2020–21 stop in inflows closed more often: Lee, Peri and Yang (2026)",
    "<b>Missing:</b> a model of the whole manufacturing sector to ask what a different allocation would do"], 25)))}
{box(f"<b>Our contribution:</b> a model of all manufacturing plants with the EPS rules, calibrated to Korean data, that keeps the number of E-9 workers fixed and changes only who gets them (slides {PG['dec8-res-equal']}–{PG['dec8-res-summary']}).", 25)}""",
      [("Left", f'''"So here's what we ask. First, does the size rule actually distort plants? Second, if we handed out the same workers differently, how much would output change? And third, how does that compare with simply having more workers?"'''),
       ("Right", f'''"From the literature we know two things. Rules tied to size can be costly, and EPS matters for whether firms survive. What's missing is the counterfactual: keep the workers the same and change the rule."'''),
       ("Box", f'''"That's our contribution. Same E-9 workers, a different rule for who gets them. Now I'll hand over to Mimi, who'll walk you through the data."''')])

# ------------------------------------------------------------------ 7. approach
write("dec8-approach", f"""{kicker("Approach")}{h2("Four steps: facts, a model, calibration, experiments")}
{table([["Step", "What we do", "Slides"],
        ["1. Facts", "Document who uses EPS, how much of their cap they use, what happened when caps rose, and how hard it is to hire Koreans", f"{PG['dec8-data']}–{PG['dec8-fact-wages']}"],
        ["2. Model", "Build a model of manufacturing plants that enter, hire, grow and exit, with the EPS rules", f"{PG['dec8-model-map']}–{PG['dec8-experiments']}"],
        ["3. Calibration", "Choose parameters so the model matches Korean data, then check it on data it was not fitted to", f"{PG['dec8-params']}–{PG['dec8-valid-hist']}"],
        ["4. Experiments", "Keep the same EPS workers, change the rule; compare output and welfare", f"{PG['dec8-res-equal']}–{PG['dec8-robust-a']}"]], [16, 70, 14], 25)}""",
      [("Table", '"We proceed in four steps. First, facts from the data. Second, a model built to match those facts. Third, we calibrate it to Korea and check it against things it was not fitted to. Fourth, we change the rule and compare."')])

# ------------------------------------------------------------------ 8. data
write("dec8-data", f"""{kicker("Facts")}{h2("Our data")}
{row(col(table([["Source", "What it covers", "What we use it for"],
        ["MDIS business census 2024", "All 509,467 manufacturing plants", "Plant sizes"],
        ["KDI–World Bank EPS survey 2019", "772 manufacturers that use EPS (Dong, Lee and Yang 2024)", "Cap use, EPS share by size, hiring difficulty, wages, costs"],
        ["Lee, Peri and Yang (2026)", "761 EPS firms, 2020–21", "EPS share and size of EPS firms; closures"],
        ["Ministry of Employment and Labor: reply to our disclosure request (Nov 30, 2026)", "E-9 workplaces and workers by industry, 2015–2025; quota, applications and permits; cap rules", "Size of the EPS workforce; plants using EPS; E-9 workers per plant; how rationed access is"],
        ["Statistics Korea, business demography", "Manufacturing enterprises, 2024", "Exit rate"],
        ["Ministry establishment survey (직종별사업체노동력조사)", "All establishments, 2026 H1", "Labor shortages by plant size"],
        ], [32, 34, 34], 20), 1), col(fig("fig_map.png", 600, 700, "Workplaces with E-9 workers by region, end of 2025"), "0 0 600px"))}
{foot("The Ministry does not hold EPS data by plant size, cap use, exits by E-9 status or wages (reply, items 1, 3, 7–12). Map: annex 2 (all industries). Survey and census microdata stay outside our repository.")}""",
      [("Table", f'''"Thanks, Julian. Before the model, let me show you what the data say. We put several sources together. The business census gives us plant sizes. A survey of EPS firms tells us how they use the program. Lee, Peri and Yang give us evidence on closures. And we have exit rates, an official survey on labor shortages, and the tables the Ministry sent us after our disclosure request."'''),
       ("Map", f'''"The map comes from those Ministry tables. More than a third of all workplaces with E-9 workers are in Gyeonggi, around Seoul."'''),
       ("Footnote", f'''"One thing to flag. We asked the Ministry for EPS data by plant size, but it doesn't have most of it. So the survey is still our main source on how much of the cap firms use, and the Ministry gives us the totals over time. Okay, so we have six facts."''')])

# ------------------------------------------------------------------ 9. fact: users
st = surv_tot
write("dec8-fact-users", f"""{kicker("Fact 1")}{h2("Fact 1. Few plants use EPS, mostly small ones, and they rely on it heavily")}
{cards([card(pct(TG['users']['value']), "of manufacturing plants employ E-9 workers"),
        card(pct(st['0-10']['share_of_firms']), "of EPS firms have fewer than 10 workers"),
        card(f"{pct(st['0-10']['eps_share'])} → {pct(st['200-300']['eps_share'])}", "EPS share of workers, from firms under 10 to firms of 200–299")])}
{box("EPS matters most at the small end of manufacturing: small EPS firms rely on foreign workers for about half their workforce.", 25)}
{foot(f"{WP['2024']:,} manufacturing workplaces with E-9 workers (Ministry reply) / 509,467 census plants (2024); KDI–World Bank EPS survey 2019 (total workers = Korean + EPS).")}""",
      [("Cards", f'''"Fact one: very few plants use EPS, only {pct(TG["users"]["value"])} of manufacturing plants. The ones that do are mostly small. {pct(st["0-10"]["share_of_firms"])} have fewer than 10 workers. And those small firms really depend on it. About {pct(st["0-10"]["eps_share"])} of their workers are EPS workers, compared with {pct(st["200-300"]["eps_share"])} at firms with 200 to 299 workers."''')])

# ------------------------------------------------------------------ 10. fact: cap use
write("dec8-fact-capuse", f"""{kicker("Fact 2")}{h2("Fact 2. Most EPS firms are below their legal cap, yet many want more workers")}
{cards([card(pct(H['median']), "of its legal cap: what the median EPS firm uses"),
        card(pct(H['at_or_above_cap']), "of EPS firms are at or above their cap"),
        card(pct(SB['all']['want_more']), "of EPS firms would hire more EPS workers if they could", True)])}
{box("If the cap held firms back, firms at the cap would want more and firms below it would not. Instead, firms far below their cap want more almost as often: " + f"{pct(SB['by_cap_use']['under_half']['want_more'])} of firms below half their cap, against {pct(SB['by_cap_use']['at_or_above']['want_more'])} of firms at or above it. <b>Something other than the cap limits most firms: access to permits.</b>", 24)}
{foot("KDI–World Bank EPS survey 2019, 772 firms; caps from listed Korean workers (2019 schedule). Wanting more: Q9.")}""",
      [("Cards", f'''"So small firms rely on EPS a lot, and you'd expect them to be pushing against the cap. They're not. The median EPS firm uses only {pct(H["median"])} of its legal cap, and only {pct(H["at_or_above_cap"])} are at or above it. And yet {pct(SB["all"]["want_more"])} say they'd hire more EPS workers if they could."'''),
       ("Box", f'''"If the cap were the problem, the firms at the cap would be the ones asking for more. But firms well below the cap ask for more almost as often. So what holds them back isn't the cap. It's getting permits in the first place. Please keep this one in mind, because it's really the heart of our results."''')])

# ------------------------------------------------------------------ fact: the 2023 cap increase (Ministry)
YS = [y for y in sorted(WP)]
write("dec8-fact-2023", f"""{h2("Fact 3. When caps more than doubled in 2023, EPS firms barely grew their EPS workforce")}
{fig("fig_cap_rise.png", 1664, 520, "Legal cap for plants with 5, 10 and 20 Korean workers (left) and E-9 workers per manufacturing workplace (right), 2019 to 2025")}
{box(f"Caps for plants with up to 50 Korean workers rose 2.2 to 3 times, the per-plant limit on new permits was abolished, and the 2024 quota was not filled. Yet E-9 workers per workplace rose only from {PER('2019'):.2f} to {PER('2024'):.2f} (+{pct(PER('2024') / PER('2019') - 1)}). <b>For most firms the cap was not what held them back.</b>", 23)}
{foot("Ministry reply (Nov 30, 2026): E-9 workplaces and workers by industry, summed over manufacturing (KSIC C, incl. shipbuilding); cap rules, annex 1. Year-end; the 2022 schedule applied from September 2022.")}""",
      [("Chart", f'''"Fact three is the cleanest test we have of whether caps bind. In September 2023 the government raised the caps a lot. On the left, a plant with 5 Korean workers could hire 5 EPS workers in 2019 and 15 after 2023; a plant with 20 went from 10 to 30. On the right is E-9 workers per workplace, from the Ministry. It went from {PER("2019"):.2f} in 2019 to just {PER("2024"):.2f} in 2024."'''),
       ("Box", f'''"If caps were binding for most firms, that line should have jumped. It went up by less than a fifth. To be fair, the number adjusts slowly, because permits last about three years. But it's still a small move for such a big change in the rules."''')])

# ------------------------------------------------------------------ fact: access and the quota (Ministry)
QY = ["2015", "2016", "2017", "2018", "2019", "2022", "2023", "2024", "2025"]
qfill = lambda y: MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y]
grant = lambda y: MIN["new_permits_all"]["issued"][y] / MIN["new_permits_all"]["applied"][y]
write("dec8-fact-access", f"""{h2("Fact 4. Access was rationed in 2019; in 2024–25 the quota was not even filled")}
{fig("fig_quota_fill.png", 1664, 505, "Manufacturing quota against new permits issued, 2015 to 2025")}
{box(f"Up to 2019 the manufacturing quota was used in full: access was rationed. In 2024 and 2025 only {pct(qfill('2024'))} and {pct(qfill('2025'))} of it was used, and about {pct(grant('2024'))} of applications were granted. <b>What limits EPS use today is who can and does apply</b> (eligibility rules, the Korean recruitment test, the effort of hosting foreign workers), not the quota or the cap.", 22)}
{foot("Ministry reply (Nov 30, 2026), items 4 and 5. Applications cover only plants that applied.")}""",
      [("Chart", f'''"So if it's not the cap, is it the quota? The Ministry also sent us the manufacturing quota, the light blue bars, and the permits actually issued, in dark blue. Up to 2019 the quota was used in full, so permits were rationed. That's the world our survey firms were in. But in 2024 and 2025 the quota wasn't even close to full."'''),
       ("Box", f'''"So today the limit isn't the quota, and it isn't the cap either. It's which plants can apply, and actually do. In our model, that's what the eligible share captures."''')])

# ------------------------------------------------------------------ 11. fact: hiring
write("dec8-fact-hiring", f"""{h2("Fact 5. The smaller the plant, the harder it is to hire Korean manual workers")}
{fig("fig_hiring_bars.png", 1664, 515, "Planned Korean hires left unfilled, by firm size, manual and core jobs")}
{box("Manual jobs are much harder to fill than core jobs (managers, office staff), and much harder at small plants. This is the main reason a foreign worker is worth more to a small plant than to a large one.", 25)}
{foot("KDI–World Bank EPS survey 2019, Q4: Korean workers planned vs hired last year; manual = production + elementary jobs, core = managers, professionals, clerical.")}""",
      [("Chart", f'''"The last two facts are about why EPS workers matter so much to small plants. Our survey splits planned hiring by type of job. Small firms leave {pct(pe["1-5"]["unfilled_manual_aggregate"])} of their planned Korean manual hires unfilled. For firms with more than 50 Korean workers, it's about {pct(pe["51-plus"]["unfilled_manual_aggregate"])}. Core jobs, the light bars, are much easier to fill at every size."'''),
       ("Box", f'''"So an EPS worker is worth the most to a small plant, because it fills a job that would otherwise stay empty. This difficulty is one of the key pieces of our model."''')])

# ------------------------------------------------------------------ 12. fact: wages
write("dec8-fact-wages", f"""{h2("Fact 6. Small plants do not pay Koreans more; the difficulty shows up as empty jobs")}
{fig("fig_wage_ratio.png", 1664, 500, "Korean wage relative to EPS wage, by firm size")}
{box("If small plants paid Koreans a premium, the ratio would be higher at small plants. It is flat. So the extra cost of a Korean manual worker at a small plant is not higher pay but <b>unfilled positions, recruiting effort and lost output</b>. We model it as a real cost.", 25)}
{foot("KDI–World Bank EPS survey 2019, Q13: average monthly wage of Korean and EPS workers at each firm; median of the ratio within each size band.")}""",
      [("Chart", f'''"And it's not that small plants have to pay Koreans more. Korean workers earn about 12 percent more than EPS workers, and that gap is the same at every firm size."'''),
       ("Box", f'''"That matters for how we model it. The problem for small plants isn't higher pay, it's empty jobs. So in the model we treat it as a real cost to the plant, not money that goes to the worker. We'll come back to this at the end, because a lot rides on it. Now Benjamin will show you how we turn these facts into a model."''')])

# ------------------------------------------------------------------ 13. model map
step = lambda t, d, k: (f'<div style="flex:1; display:flex; flex-direction:column; gap:10px; padding:24px; background:#f4f7fb; border:1px solid #d8dee8; border-radius:12px">'
                     f'{icon(k)}<p style="font-family:{SERIF}; font-size:30px; font-weight:600; color:{NAVY}">{t}</p>'
                     f'<p style="font-family:{SANS}; font-size:22px; line-height:1.35; color:{BODY}">{d}</p></div>')
arrow = f'<p style="font-family:{SANS}; font-size:44px; color:{STEEL}; align-self:center">→</p>'
write("dec8-model-map", f"""{kicker("Model")}{h2("The model in one picture")}
<div style="display:flex; flex-direction:row; gap:12px">{step("1. Entry", "A new plant draws its type (light or manual-intensive), its productivity, and whether it is EPS-eligible", "entry")}{arrow}{step("2. Hiring", "It hires core Korean workers, and does manual work with Korean or EPS workers, within the EPS rules", "hire")}{arrow}{step("3. Production", "It produces and pays wages, the extra cost of Korean manual workers, and fixed costs", "make")}{arrow}{step("4. Exit", "It stays if the future is worth it; otherwise it closes and new plants enter", "exit")}</div>
{box("<b>Markets close the model:</b> the Korean wage adjusts so all Korean workers are employed; the share of eligible plants adjusts so the model uses exactly the E-9 workers Korea has. We compare long-run (steady-state) economies.", 25)}
{foot("Hopenhayn (1992) model of plant dynamics, extended with two plant types, a Pareto productivity tail and the EPS rules.")}""",
      [("Steps", f'''"Thanks, Mimi. Here's the model in four steps. A new plant enters and learns three things: its type, its productivity, and whether it can use EPS. Then it hires workers within the rules, produces, pays its costs, and decides whether to stay open. Plants that close are replaced by new ones."'''),
       ("Box", f'''"Two things adjust to close the model. The wage clears the Korean labor market. And the share of eligible plants adjusts so that the model uses all the E-9 workers Korea has. When we change a policy, we compare the long run before and after."''')], on=())

# ------------------------------------------------------------------ 14. production
write("dec8-model-prod", f"""{kicker("Model")}{h2("Environment and technology")}
{eqbox("y = s·(h<sup>ρ</sup> + λ<sub>t</sub> ℓ<sup>ρ</sup>)<sup>α/ρ</sup>, &nbsp;ℓ = k + m, &nbsp;α &lt; 1", 30)}
{eqbox("s = x·z, &nbsp;&nbsp;x ~ Pareto(1, γ) for good; &nbsp;&nbsp;log z′ = ρ<sub>s</sub> log z + σ<sub>s</sub> ε′, &nbsp;ε′ ~ N(0, 1)", 30)}
{eqbox("At entry: type t ∈ {A light, B manual-intensive}, Pr(B) = π<sub>B</sub>; &nbsp;eligibility ι ∈ {0, 1}, Pr(ι = 1) = e", 30)}
{bullets([
    "<b>h</b>: core Korean workers; <b>ℓ</b>: manual work, done by Korean manual workers <b>k</b> or EPS workers <b>m</b>, one for one",
    f"<b>λ<sub>t</sub></b>: weight on manual work, {P['lamA']:.3f} for light plants and {P['lamB']:.2f} for manual-intensive plants; ρ = 1 − 1/1.5",
    "Korean labor N is fixed and supplied at wage w; the E-9 workforce M is fixed. One good; annual periods; stationary equilibrium"]
    + ([f"<b>ι</b> is the plant's EPS status (1 = may hire EPS workers), drawn once at entry; e is the probability that ι = 1",
        f"<b>Why z:</b> it makes incumbents shrink and close. The exit rate is {pct(TG['exit_rate']['value'], 1)} but the exogenous shock δ only {pct(P['delta'], 1)}; with z, {pct(RUNS['today_2024']['endo_exit_share'])} of exits are plants' choices",
        f"<b>Entrants</b> draw log z with mean z<sub>0</sub> = {P['z0']:.2f} s.d. above incumbents', chosen to match the census share and size of young plants"] if FINAL else []), 24)}""",
      [("Equations", f'''"Let's start with production. A plant combines core Korean workers with manual work. Manual work can be done by a Korean or by an EPS worker, one for one. Productivity has a permanent part, with a Pareto tail so that a few plants get very large, and a part that changes every year. When it enters, a plant also learns its type and whether it's eligible for EPS."''')], on=(1,))

# ------------------------------------------------------------------ 15. premium
write("dec8-model-premium", f"""{kicker("Model")}{h2("Korean manual workers cost more at small plants")}
{eqbox("cost of a Korean manual worker = w·(1 + ψ(1 + h)<sup>−ξ</sup>); &nbsp;cost of an EPS worker = w, plus a fixed c<sub>m</sub>", 30)}
{table([["Core Korean workers h", "0", "7", "28", "150"], ["Cost of a Korean manual worker ÷ wage"] + [f"{PREM(x):.2f}" for x in (0, 7, 28, 150)]], [44, 14, 14, 14, 14], 26)}
{bullets(["The extra cost captures Fact 5: small plants cannot fill manual jobs with Koreans",
          ("It is a <b>hiring cost</b> (empty jobs, recruiting) that no worker receives: all Korean workers earn the same wage w (Fact 6)" if FINAL else "It is a <b>real cost</b> (empty jobs, recruiting), not pay (Fact 6)"),
          f"Calibrated: ψ = {P['psi']:.2f}, ξ = {P['xi']:.2f}. An EPS worker saves this extra cost, so EPS is worth most to small plants"], 25)}""",
      [("Equation", f'''"This is where Fact 5 comes in. Hiring a Korean manual worker costs a plant more than the wage, and the smaller the plant, the more it costs. At a plant with no core staff it's {PREM(0):.1f} times the wage. At a plant with 150 core workers it's about {PREM(150):.1f}."'''),
       ("Why", f'''"And following Fact 6, that extra cost is empty jobs and recruiting, not higher pay. An EPS worker costs just the wage, so hiring one saves exactly this extra cost."''')], on=(2,))

# ------------------------------------------------------------------ 16. rules
write("dec8-model-rules", f"""{kicker("Model")}{h2("The EPS rules in the model")}
{eqbox("ι = 1: &nbsp;0 ≤ m ≤ q(h + k) &nbsp;if h ≥ 1 and h + k &lt; 300; &nbsp;&nbsp;ι = 0: &nbsp;m = 0", 30)}
{eqbox("q(n), 2024: &nbsp;n + 10 (n ≤ 10), &nbsp;min(30, 2n) (11–50), &nbsp;35, &nbsp;40, &nbsp;50, &nbsp;60 (201–299); &nbsp;&nbsp;2019: 5, 7, 10, 12, 15, 20, 25, 30", 26)}
{bullets([
    f"<b>Who is eligible:</b> a random share e of new plants, regardless of type or productivity. It stands in for everything that decides which plants can and do use EPS: eligibility rules, the recruitment test, the points ranking, and in 2019 the rationed quota (Facts 2–4)",
    f"<b>The share adjusts</b> until total EPS use equals the E-9 workforce: e = {pct(e24)} of entrants with the 2024 caps and workforce, {pct(e19)} with 2019's",
    "<b>The cap</b> follows the law, counted on all insured Korean workers n = h + k"], 25)}
{foot("2024 caps and E-9 workforce for today's economy; 2019 caps and workforce when we compare with the 2019 survey and the 2020–21 shock. Cap uplifts (+20%) are left out; test A4 adds them.")}""",
      [("Equation", f'''"Next, the EPS rules. An eligible plant can hire EPS workers up to its legal cap, counted on all its Korean workers, the way the law does it. A plant that isn't eligible can't hire any."'''),
       ("Eligibility", f'''"Who's eligible is random, about {pct(e24)} of new plants. That's how we capture Facts 2 to 4: access, not the cap, is what limits firms. And we don't pick that share ourselves. It adjusts until the model uses all the E-9 workers Korea has."''')], on=(3, 6))

# ------------------------------------------------------------------ 17. plant problem
write("dec8-model-plant", f"""{kicker("Model")}{h2("The plant's problem")}
{eqbox("π<sub>t,ι</sub>(s) = max<sub>h, k, m</sub> &nbsp;s·f<sub>t</sub>(h, k + m) − wh − w(1 + ψ(1 + h)<sup>−ξ</sup>)k − wm − c<sub>m</sub>·1[m &gt; 0] − c<sub>f,t</sub> &nbsp;&nbsp;s.t. the EPS rule", 27)}
{eqbox("V<sub>t,ι</sub>(s) = π<sub>t,ι</sub>(s) + σ<sub>ε</sub> log(1 + e<sup>C(s)/σ<sub>ε</sub></sup>), &nbsp;&nbsp;C(s) = β(1 − δ)·E[V<sub>t,ι</sub>(s′) | s]", 27)}
{eqbox("Pr(stay | s) = 1 / (1 + e<sup>−C(s)/σ<sub>ε</sub></sup>); &nbsp;&nbsp;exit probability = 1 − (1 − δ)·Pr(stay | s)", 27)}
{bullets(["An EPS worker costs w and a Korean manual worker more, so an eligible plant that uses EPS fills its manual work with EPS workers, up to its cap",
          (f"Exit: an exogenous shock δ, then a choice to stay with Type I extreme-value (logit) shocks, a numerical device that only smooths the choice: as σ<sub>ε</sub> → 0 it becomes Hopenhayn's cutoff rule. Refit at σ<sub>ε</sub> = 0.05: price {pct(RC['R_sig_e_0.05']['price'], 2, True)}, equal limit {pct(RC['R_sig_e_0.05']['equal'], 3, True)}" if FINAL else "Exit: an exogenous shock δ, then a logit choice to stay (σ<sub>ε</sub> = 0.1 only smooths the choice)")], 24)}""",
      [("Equations", f'''"Now the plant's problem. Every year a plant chooses its core workers, Korean manual workers and EPS workers to maximize profit, within the EPS rule. Its value is today's profit plus the option to keep going. It stays open if the future is worth more than closing. The logit term here just smooths that choice."''')], on=(5,))

# ------------------------------------------------------------------ 18. equilibrium
write("dec8-model-eq", f"""{kicker("Model")}{h2("Stationary equilibrium")}
<p style="font-family:{SANS}; font-size:24px; line-height:1.4; color:{BODY}">A wage w, an eligible share e, an entry mass M<sub>e</sub> and a plant distribution μ such that plants solve their problem (previous slide) and:</p>
{eqrows([("1. Free entry", "entering is worth its cost", "Σ<sub>t</sub> Pr(t)·[e·∫V<sub>t,1</sub> dν + (1 − e)·∫V<sub>t,0</sub> dν] = c<sub>e</sub>"),
         ("2. Stationary distribution", "entrants + survivors", "μ<sub>t,ι</sub>(s′) = M<sub>e</sub> Pr(t) Pr(ι) ν(s′) + (1 − δ)·Σ<sub>s</sub> Pr(stay | s) P(s′ | s) μ<sub>t,ι</sub>(s)"),
         ("3. Korean labor market clears", "sets the wage w", "Σ<sub>t,ι</sub> ∫(h + k) dμ<sub>t,ι</sub> = N"),
         ("4. All E-9 workers are used", "sets the eligible share e", "Σ<sub>t,ι</sub> ∫m dμ<sub>t,ι</sub> = M")])}
{box(f"<b>What we compare across rules:</b> net output, with the same N and M ({pct(CFG['quota']['eps_share_of_workers'], 1)} of workers)<br><span style=\"font-family:{SERIF}\">Y<sup>net</sup> = ∫y dμ − ∫[wψ(1 + h)<sup>−ξ</sup>k + c<sub>m</sub>1[m &gt; 0]] dμ − Σ<sub>t</sub> c<sub>f,t</sub> μ<sub>t</sub> − c<sub>e</sub>M<sub>e</sub></span><br>Wages are transfers to households, so they are not subtracted.", 22)}""",
      [("Definition", f'''"Last, how it all fits together. This is the standard stationary equilibrium, with four conditions on top of the plant's problem. One, free entry: new plants keep coming in until entering is just worth what it costs. Two, the mix of plants doesn't change over time: entrants plus survivors. Three, the wage clears the Korean labor market. And four, the eligible share adjusts until all E-9 workers are used."'''),
       ("Net output", f'''"What we compare across rules is net output: what plants produce, minus the resources used up. That means the extra cost of Korean manual workers, the cost of using EPS, operating costs and entry. Wages aren't subtracted, because they go to households."''')], on=(5, 6))

# ------------------------------------------------------------------ 19. experiments
write("dec8-experiments", f"""{kicker("Experiments")}{h2("Four ways to allocate EPS workers")}
{table([["", "Who may hire EPS", "How many", "What adjusts to use the E-9 workforce"],
        ["<b>Today</b>", "Eligible plants (random share e)", "Up to the legal cap q(h + k)", "e"],
        ["<b>Equal limit</b>", "The same eligible plants", "Up to the same limit L for all", "L"],
        ["<b>Cap tilt</b>", "The same eligible plants", "Up to A·(Korean workers)<sup>S</sup>, for many tilts S", "A"],
        ["<b>Permit price</b>", "Any plant", "Any number, paying p per worker", "p"],
        ["<b>More or fewer EPS workers</b>", "Eligible plants (a larger or smaller share)", "Up to the legal cap", "e"]], [22, 28, 30, 20], 24)}
{box("The equal limit and the tilt change only the link to size; the price changes who has access; the last row changes how many EPS workers are in use.", 25)}""",
      [("Table", f'''"With the model, we run four kinds of experiments. The equal limit and the tilt keep the same eligible plants and only change how the cap depends on size. That's the direct test of our question. The permit price lets any plant buy permits, so it changes access instead. And for comparison, we change how many EPS workers are in use. Since the quota wasn't filled in 2024, more workers really means wider access, not just a bigger quota. Before the results, Sara will show you how we set the numbers in the model."''')], on=(3, 4))

# ------------------------------------------------------------------ 20. parameters
ext = CFG["external"]
rows = [["Parameter", "Value", "How it is set"]]
EXT_LAB = dict(alpha=("α (returns to scale)", "Asturias, Hur, Kehoe and Ruhl (2023): one technology for the US, Chile and Korea"),
               rho_s=("ρ<sub>s</sub> (productivity persistence)", "Held at our first calibration to Korean plant sizes; refit at 0.80 and 0.95"),
               beta=("β (discount factor)", "Standard annual value"), sig_e=("σ<sub>ε</sub>", "Smoothing of exit choices only"),
               rho=("ρ (core vs manual work)", "Elasticity of substitution 1.5: Ciccone and Peri (2005)"),
               xi=("ξ (extra cost falls with size)", "Survey: unfilled Korean manual hires fall with size (slope −0.50)"),
               delta=("δ (exit of large plants)", "Statistics Korea: 0.6% of firms with 50+ workers closed in 2024"),
               gamma=("γ (productivity tail)", "Census 2024: size tail of plants with 50+ workers"))
FREE_LAB = dict(cm="c<sub>m</sub>", psi="ψ", lamA="λ<sub>A</sub>", lamB="λ<sub>B</sub>", cfA="c<sub>f,A</sub>", cfB="c<sub>f,B</sub>",
                shB="π<sub>B</sub>", sigma_s="σ<sub>s</sub>", ce="c<sub>e</sub>", z0="z<sub>0</sub>", rho="ρ", xi="ξ", gamma="γ", delta="δ")
ORDER_EXT = ["rho", "xi", "delta", "gamma", "alpha", "rho_s", "beta", "sig_e"]
rows += [[EXT_LAB.get(k, (k, ""))[0], f"{ext[k]['value']:g}", EXT_LAB.get(k, ("", ext[k]["source"]))[1]] for k in ORDER_EXT if k in ext]
NT = sum(1 for t in CFG["targets"] if t.get("weight", 0) > 0 and t.get("value") is not None)
rows += [[", ".join(FREE_LAB.get(k, k) for k in CFG["free"]), f"{len(CFG['free'])} values", f"Chosen together to match the {NT} targets (next slide)"]]
write("dec8-params", f"""{kicker("Calibration")}{h2("Parameters: set from outside, or chosen to match the data")}
{table(rows, [26, 14, 60], 23)}
{box(f"Since v8, ρ, ξ, δ and γ are set from data or the literature instead of chosen, and ρ<sub>s</sub> is held fixed and varied in the robustness checks. The fixed cost of using EPS stays chosen: the survey's money costs are far too small to explain why the smallest plants do not use EPS, so we read most of it as management time and paperwork.", 23)}""",
      [("Table", f'''"Thanks, Benjamin. To get numbers out of the model, we need parameters. Some we take from outside sources. The rest we choose together, so that the model matches Korean data."'''),
       ("Box", f'''"We kept the freely chosen ones to a minimum, so each one is pinned down by a target or a source. For example, returns to scale come from Asturias, Hur, Kehoe and Ruhl, who estimate one technology for the US, Chile and Korea. Persistence we hold fixed, and we'll show later that the results don't depend on it."''')])

# ------------------------------------------------------------------ 21. fit
lab = dict(avg_size=("Average plant size", 2), share_small=("Plants with 1–4 workers", "p"), share_50plus=("Plants with 50+ workers", "p"),
           exit_rate=("Exit rate", "p"), users=("Plants using EPS", "p"), eps_share_users=("EPS share at EPS firms", "p"),
           users_size=("Workers at EPS firms", 1), use_of_cap=("Share of the cap used", "p"),
           eps_per_user=("E-9 workers per EPS plant, 2024", 2), eps_per_user_2019=("E-9 workers per EPS plant, 2019", 2),
           share_age_0_4=("Plants aged 0–4", "p"), rel_size_age_0_4=("Size of plants aged 0–4 ÷ average", 2))
SRC_LAB = dict(avg_size="MDIS business census 2024", share_small="MDIS business census 2024", share_50plus="MDIS business census 2024",
               exit_rate="Statistics Korea business demography", users="Ministry reply ÷ census plants", eps_share_users="Lee, Peri and Yang (2026)",
               eps_per_user="Ministry reply (Nov 30, 2026)", eps_per_user_2019="Ministry reply (Nov 30, 2026)",
               users_size="Lee, Peri and Yang (2026)", use_of_cap="KDI–World Bank EPS survey 2019",
               share_age_0_4="MDIS business census 2024", rel_size_age_0_4="MDIS business census 2024")
fmt = lambda v, d: pct(v, 1) if d == "p" else f"{v:.{d}f}"
GAP_SIZE = get(B19, "lpy.workers") / TG["users_size"]["value"] - 1          # largest targeted gaps (Prof. Hur, Dec 8: fit closer to zero)
GAP_SHARE = get(B19, "lpy.mean_share") / TG["eps_share_users"]["value"] - 1
_BS = E + "baseline_settle.json"
FT = json.load(open(E + "fit_trial.json"))                               # reweighted fit trial (Dec 9)
_BSD = json.load(open(_BS)) if os.path.exists(_BS) else None
SETTLED = os.path.exists(_BS) and json.load(open(_BS))["loss"] >= json.load(open(E + "v9_best.json"))["loss"] - 1e-6
GAPS = {t["name"]: get(B24 if t["caps"] == 2024 else B19, t["moment"]) / t["value"] - 1
        for t in CFG["targets"] if t.get("weight", 0) > 0 and t.get("value") is not None}
TOP = sorted(GAPS, key=lambda k: -abs(GAPS[k]))
GNAME = dict(share_age_0_4="the share of young plants", users_size="the size of EPS firms", eps_share_users="their E-9 share",
             use_of_cap="the share of the cap used", exit_rate="the exit rate", users="plants using EPS",
             eps_per_user="E-9 workers per EPS plant (2024)", eps_per_user_2019="E-9 workers per EPS plant (2019)")
FT3 = max((k for k in FT["gaps"] if k not in FT.get("weighted", TOP[:2])), key=lambda k: abs(FT["gaps"][k]))
rows = [["Target", "Data", "Model", "Source"]]
for t in CFG["targets"]:
    if t["name"] in lab and t["weight"] > 0:
        mv = get(B24 if t["caps"] == 2024 else B19, t["moment"])
        rows.append([lab[t["name"]][0], fmt(t["value"], lab[t["name"]][1]), fmt(mv, lab[t["name"]][1]), SRC_LAB.get(t["name"], t["source"].split(",")[0])])
FIT_BODY = (row(col(fig("fig_fit.png", 1150, 644, "Model against data for every target"), "0 0 1150px"),
                col(box(f"Blue: the {len(rows) - 1} targets, fitted together by {len(CFG['free'])} parameters. Gray: the share of young plants, "
                        "not targeted: the model has no growth with age, so it has too few young plants.", 23) if not FINAL else
                    box(f"Blue: the {len(rows) - 1} targets, fitted together by {len(CFG['free'])} parameters. The two age moments are now targets, with entrants' productivity z<sub>0</sub> free: before, young plants were {pct(M0['share_age_0_4'] / TG['share_age_0_4']['value'] - 1, 0, True)}.<br><br>"
                        f"Largest gaps: {GNAME[TOP[0]]} ({pct(GAPS[TOP[0]], 0, True)}) and {GNAME[TOP[1]]} ({pct(GAPS[TOP[1]], 0, True)}). "
                        + ("Searching further from our solution does not lower the loss. " if SETTLED else f"Searching further barely lowers the loss ({_BSD['loss_start']:.4f} to {_BSD['loss']:.4f}); the price gain is then {pct(_BSD['price'], 2, True)}. ")
                        + f"Weighting those two 4× brings them to {pct(FT['gaps'][TOP[0]], 0, True)} and {pct(FT['gaps'][TOP[1]], 0, True)}, but {GNAME.get(FT3, FT3)} moves to {pct(FT['gaps'][FT3], 0, True)}, and the price gain barely moves ({pct(FT['price'], 2, True)}).", 22)))
            if "fig_fit.png" in BLOB else table(rows, [34, 11, 11, 44], 21))
write("dec8-fit", f"""{kicker("Calibration")}{h2("The model matches Korean manufacturing")}
{FIT_BODY}
{foot("Census, exit and 2024 EPS targets under the 2024 caps and E-9 workforce; survey, Lee–Peri–Yang and 2019 EPS targets under the 2019 caps and workforce.")}""",
      ([("Gaps", f'''"With {len(CFG["free"])} parameters for {len(rows) - 1} targets the fit can\u2019t be exact. After the talk we added the two young-plant numbers as targets, and let new plants start at a different productivity, because the model had far too few young plants. Now the biggest misses are {GNAME[TOP[0]]} and {GNAME[TOP[1]]}. Weighting them more just moves the error to other targets, and the results barely change."''')] if FINAL else []) +
      [("Table", f'''"Here are the {len(rows) - 1} targets. Plant sizes and exit come from the census and Statistics Korea. How many plants use EPS, and how many E-9 workers each one has, come from the Ministry. And what EPS firms look like, and how much of their cap they use, come from the survey and from Lee, Peri and Yang. We choose {len(CFG["free"])} parameters to match all of them."''')])

# ------------------------------------------------------------------ 22-24 validation
write("dec8-valid-hist", f"""{kicker("Validation")}{h2("Check 1: how much of its cap each EPS firm uses")}
{fig("fig_capuse.png", 1664, 560, "Share of the 2019 legal cap used, survey against the model")}
{box(f"<b>Average</b> {pct(H['mean'])} in the survey (targeted), {pct(hist['mean'])} in the model; median {pct(H['median'])} vs {pct(hist['median'])}. The survey's firms above 100% are mostly legal: {pct(D8N['over_within_1_44'])} are within the 20–44% cap uplifts for listed industries and regions, which the model leaves out. The model has too few firms far below their cap.", 23)}""",
      [("Chart", f'''"One check that matters a lot for our story is cap use. Orange is the survey, blue is the model, both under the 2019 caps. The model matches the average, which we target, and it comes close to the median."'''),
       ("Tails", f'''"The tails look different, and here's why. Some survey firms are above their cap, because the law raises caps by 20 percent in many industries and outside the capital area, and the two can stack. {pct(D8N["over_within_1_44"])} of the firms above their base cap are within those raises, and their median is exactly 1.2 times the cap. At the low end, the model has a fixed cost of using EPS, so very small users just don't exist in it. With that, let's go to the results."''')])
write("dec8-valid-size", f"""{kicker("Validation")}{h2("Check 2: which plants use EPS, and how much")}
{fig("fig_size.png", 1664, 562, "EPS firms by total workers, model against the survey, 2019 caps")}
{foot("Not targeted: only the averages are. The model's EPS share is flat among small plants because their manual share is the same at every size.")}""",
      [("Left", '"Where EPS firms are by size: the model gets the order right, but it has too many EPS firms under 10 workers and too few with 20 to 49."'),
       ("Right", '"Their EPS share falls with size in both. The model is too flat among the smallest firms, because in the model every manual-intensive plant has the same manual share at any size."')])
rows = [["Group", "% of plants", "% using EPS", "Workers per plant"]]
for k, nm in [("manual_eligible", "Manual-intensive, eligible"), ("manual_not", "Manual-intensive, not eligible"), ("light_eligible", "Light, eligible"), ("light_not", "Light, not eligible")]:
    g = G[k]
    rows.append([nm, pct(g["plants"], 1), pct(g["user_rate"]), f"{g['size']:.1f}"])
write("dec8-valid-who", f"""{kicker("Validation")}{h2(f"Check 3: who uses EPS in the model ({pct(B24['users'], 1)} of plants; data {pct(TG['users']['value'], 1)})")}
{table(rows, [40, 20, 20, 20], 26, hi=(0,))}
{box("Only eligible manual-intensive plants use EPS. Light plants need little manual work; manual-intensive plants that are not eligible do their manual work with Korean workers at the extra cost.", 24)}""",
      [("Table", '"In the model, only the highlighted group uses EPS. That matches the fact that few plants use EPS, and explains why: many plants do not need it, and of those that do, only some get access."')])

# ------------------------------------------------------------------ 25-32 results
write("dec8-res-equal", f"""{kicker("Result 1")}{h2("Removing the link to size barely changes output")}
{table([["Same E-9 workforce, same eligible plants", "Net output", "Korean households' consumption"],
        [f"Equal limit, 2024 caps (L = {L24:.0f} per plant)", pct(eq24['net_Y'], 3, True), pct(eq24['welfare_korean'], 3, True)],
        [f"Equal limit, 2019 caps (L = {RUNS['equal_2019']['x']:.0f} per plant)", pct(eq19['net_Y'], 3, True), pct(RUNS['equal_2019']['welfare_korean'] / RUNS['today_2019']['welfare_korean'] - 1, 3, True)]], [50, 25, 25], 27)}
{box(f"Replacing the size-based caps with one limit for every eligible plant changes net output by {pct(eq_main, 2)} or less. Only {pct(B24['at_or_above_cap'], 1)} of EPS users are at their 2024 cap ({pct(B19['at_or_above_cap'], 1)} under 2019).", 25)}""",
      [("Table", f'''"Okay, the results. The first experiment answers our research question directly. We keep the same eligible plants and the same E-9 workers, but give every plant the same limit instead of a cap that depends on size. And output barely changes."'''),
       ("Box", f'''"The reason is simple: almost no plant is held back by its cap. The next slide shows why."''')], on=(4,))
write("dec8-res-why", f"""{kicker("Why")}{h2("The caps rarely bind: most plants want fewer EPS workers than they may hire")}
{fig("fig_why_caps.png", 1664, 540, "EPS workers a plant wants against its legal cap")}
{foot(f"A manual-intensive plant with access fills its manual work with EPS workers: about {manual_ratio:.2f} per core Korean worker. Few plants are large enough to reach the cap.")}""",
      [("Chart", f'''"The black line is how many EPS workers a manual-intensive plant wants, about {manual_ratio:.2f} per core Korean worker. The blue steps are the 2024 cap. The cap stays above the line until a plant has about {FF["bind_from_2024"]} core Koreans, and very few plants are that big. Under the lower 2019 caps, it starts to bind at about {FF["bind_from_2019"]}."''')], on=(1, 3))
write("dec8-res-tilt", f"""{kicker("Result 2")}{h2("Reshaping the cap schedule moves output very little")}
{fig("fig_tilt.png", 1664, 600, "Change in net output against the tilt of the cap schedule")}
{foot(f"cap = A·(Korean workers)^S; today's 2024 schedule ≈ {FF['tilt_today_A']:.1f}·n^{FF['tilt_today_S']:.2f}. Same eligible plants and E-9 workforce; A adjusts.")}""",
      [("Chart", f'''"You might say the equal limit is just one particular change. So we also tilt the whole schedule. Moving left, small plants get bigger caps. Moving right, large plants do. Output barely moves. {f"The best tilt we tried, S = {tilt_best_S:g}, adds {pct(tilt_best, 2)}." if tilt_best > 0 else f"No tilt we tried beats today's schedule. The closest, S = {tilt_best_S:g}, changes output by {pct(tilt_best, 2)}."} The worst, which squeezes small plants hard, loses {pct(-tilt_worst, 2)}. Now compare that with the dashed line: a permit price adds {pct(price["net_Y"], 2)}. So reshaping the schedule isn't where the gains are. Donny will take it from here."''')], on=(3, 4))
write("dec8-res-price", f"""{kicker("Result 3")}{h2("Opening access with a permit price raises output")}
{table([["Same E-9 workforce, any plant may buy permits", "Change vs today"],
        [f"Permit price p (uses exactly the E-9 workforce)", f"{p_price:.2f} ({pct(p_price / w_price)} of the wage)"],
        ["Net output, 2024 baseline", pct(price['net_Y'], 2, True)], ["Net output, 2019 baseline", pct(C['price_vs_2019']['net_Y'], 2, True)],
        ["Gross output", pct(price['Y'], 2, True)], ["Plants", pct(price['firms'], 1, True)],
        ["Korean households' consumption", pct(price['welfare_korean'], 2, True)],
        ["Net output if the extra Korean cost were only pay", pct(C['price_premium_as_pay_vs_2024'], 2, True)]], [60, 40], 25, hi=(1, 5))}""",
      [("Table", f'''"Thanks, Sara. So instead of changing the cap, let's change access. Any plant can hire EPS workers if it pays a permit price. The price settles at about {pct(p_price / w_price)} of the wage. Net output goes up by {pct(price["net_Y"], 2)}, and Korean households gain {pct(price["welfare_korean"], 2)}."'''),
       ("Caveat", f'''"The last row is the big caveat. The gain comes from the extra cost of Korean manual workers that EPS workers save. If that cost were just higher pay, the gain would be about zero. That's why Facts 5 and 6 matter: they tell us it's a real cost, empty jobs, not higher wages."''')], on=(4,))
rows = [["Core Korean workers", "2–4", "5–9", "10–29", "30+"],
        ["Share of EPS workers, today"] + [pct(byh_t[k]) for k in ("2-5", "5-10", "10-30", "30-1e+09")],
        ["Share of EPS workers, price"] + [pct(byh_p[k]) for k in ("2-5", "5-10", "10-30", "30-1e+09")]]
pl = lambda lab, i: [lab, f"{plans['today']['m'][i]:.0f} → {plans['price']['m'][i]:.0f}", f"{plans['today']['k'][i]:.0f} → {plans['price']['k'][i]:.0f}"]
write("dec8-res-mech", f"""{kicker("Mechanism")}{h2("With a price, EPS workers move to the plants that need them most")}
{table(rows, [36, 16, 16, 16, 16], 25, hi=(1,))}
{table([["Eligible manual-intensive plant", "EPS workers: today → price", "Korean manual workers: today → price"], pl("Small (10th percentile)", 0), pl("Median", 1), pl("Top 1%", 2)], [40, 30, 30], 24)}
{box("Large plants find Koreans easily, so an EPS worker saves them little; with a price they switch to Korean workers. The workers move to mid-sized plants, where Korean manual workers are scarcest.", 23)}""",
      [("Top table", f'"Where EPS workers go. Today {pct(byh_t['30-1e+09'])} are at plants with 30 or more core Koreans, where Korean workers are easy to find. With a price, {pct(byh_p['10-30'])} of them are at plants with 10 to 29 core Koreans."'),
       ("Bottom table", '"Individual plants: the top plant gives up its EPS workers and hires Koreans instead; the workers go where they save the most."')], on=(2, 4))
write("dec8-res-quota", f"""{kicker("Result 4")}{h2("Wider eligibility, which puts more EPS workers to use, matters far more than the size rule" if FINAL else "The number of EPS workers in use matters far more than how caps depend on size")}
{fig("fig_quota.png", 1664, 600, "Change in net output and Korean consumption against the number of EPS workers")}
{foot("The E-9 workforce in use changes and the eligible share rises or falls to absorb it: wider or narrower eligibility, not a larger quota (the 2024 quota was not filled). Korean consumption = net output minus EPS workers' wages." if FINAL else "Same rules; the eligible share adjusts. Korean households' consumption = net output minus EPS workers' wages. The 2024 quota was not filled, so more EPS workers would need wider access, not only a larger quota.")}""",
      [("Chart", f'''"For comparison, what if there were simply more EPS workers? 25 percent more raises net output by about {pct(q125["net_Y"], 1)}. Korean households gain less, {pct(q125["welfare_korean"], 1)}, because a lot of the extra output goes to the EPS workers as wages."'''),
       ("Caveat", f'''"But remember, in 2024 the manufacturing quota was only {pct(MIN["mfg_new_permits_issued"]["2024"] / MIN["mfg_quota"]["2024"])} used. So this isn't a case for raising the quota. More workers would only come if more plants could use EPS."''')])
write("dec8-res-summary", f"""{kicker("Putting it together")}{h2("Where the gains are: access and quantity, not the size rule")}
{fig("fig_summary.png", 1664, 600, "Gains from each change")}
{foot(f"Korean households' consumption: permit price {pct(price['welfare_korean'], 2, True)}, " + ("wider eligibility with 25% more EPS workers " if FINAL else "25% more EPS workers ") + f"{pct(q125['welfare_korean'], 2, True)}.")}""",
      [("Chart", f'''"Here's everything side by side. Reshaping the caps gives almost nothing. A permit price gives about {pct(price["net_Y"], 1)} of net output, and 25 percent more workers about {pct(q125["net_Y"], 1)}. For Korean households it's closer, {pct(price["welfare_korean"], 2)} against {pct(q125["welfare_korean"], 2)}, because with a price there are no extra wages to pay out."''')])
def trow(lab, k):
    v = TR.get(k, {})
    if not v or "error" in v:
        return [lab, "not run", "", ""]
    return [lab, pct(v["price"], 2, True), pct(v["equal"], 3, True), pct(v["at_cap_2024"], 1)]
A_ROWS = [("Baseline", "base"), ("Eligibility redrawn: 3-year permits", "A1_redraw_3yr"), ("Eligibility redrawn every year", "A1_redraw_1yr"),
          ("EPS workers 86% as productive, at their full cost", "A2_productivity_mid"), ("EPS workers 74% as productive, at their full cost", "A2_productivity_low"),
          ("Imperfect substitutes (η = 0.95)", "A3_eta_095"), ("Caps × 1.2 (industry and regional uplifts)", "A4_caps_x1.2_uplifts"),
          ("Caps × 0.5", "A4_caps_x0.5"), ("Caps × 0.25", "A4_caps_x0.25"), ("E-9 workforce × 0.5", "A5_quota_x0.5"), ("E-9 workforce × 2", "A5_quota_x2")]
B_ROWS = [("Baseline", "base"), ("ξ = 0.22 (survey, firms weighted equally)", "S_xi_0.22"), ("σ = 1.4 (ρ = 0.29)", "S_sigma_1.4"),
          ("σ = 2.0 (ρ = 0.5)", "S_sigma_2.0"), ("δ = 0.3% (2023 exit rate, 50+ workers)", "S_delta_0.003"), ("γ = 5.05 (census tail, other method)", "S_gamma_5.05"),
          ("ψ × 0.8 (smaller extra cost of Korean manual workers)", "S_psi_x0.8"), ("ψ × 1.2 (larger extra cost)", "S_psi_x1.2")]
ok = [v for v in TR.values() if v and "error" not in v and v.get("equal") == v.get("equal") and v.get("price") == v.get("price") and "equal" in v]
eq_max = max((abs(v["equal"]) for v in ok), default=float("nan"))
pr_lo, pr_hi = min((v["price"] for v in ok), default=float("nan")), max((v["price"] for v in ok), default=float("nan"))
if RC:   # with the refits in, the ranges cover exactly what the robustness chart shows: every refit, the six model checks and the baseline
    _TLK = ["A1_redraw_3yr", "A3_eta_095", "A4_caps_x1.2_uplifts", "A4_caps_x0.5", "A5_quota_x0.5", "A5_quota_x2"]
    ok = list(RC.values()) + [TR[k] for k in _TLK if k in TR and "price" in TR[k]] + [dict(price=price["net_Y"], equal=eq24["net_Y"])]
    eq_max = max(abs(v["equal"]) for v in ok)
    pr_lo, pr_hi = min(v["price"] for v in ok), max(v["price"] for v in ok)
PROD_LOW = (RC.get("R_productivity_low") or TR["A2_productivity_low"])["price"]
HEAD = ["Change (one at a time, others fixed)", "Permit price", "Equal limit", "Users at 2024 cap"]
if RC and "fig_robust.png" in BLOB:
    _na = dict(price=C0["price_vs_2024"]["net_Y"], equal=C0["equal_vs_2024"]["net_Y"])   # the calibration without the age targets
    rc_lo = min([v["price"] for v in RC.values()] + [_na["price"]])
    rc_hi = max([v["price"] for v in RC.values()] + [_na["price"]])
    rc_eq = max([abs(v["equal"]) for v in RC.values()] + [abs(_na["equal"])])
    write("dec8-robust-a", f"""{h2("Robustness: the size link never matters; the price gain is a range")}
{row(col(fig("fig_robust.png", 900, 690, "Price gain and equal-limit change under every robustness check"), "0 0 920px"),
     col(box(f"<b>Equal limit:</b> never more than {pct(max(rc_eq, eq_max), 2)} of net output.<br><br><b>Permit price:</b> positive in every check, from {pct(min(rc_lo, pr_lo), 2, True)} to {pct(max(rc_hi, pr_hi), 2, True)}. It depends most on the premium slope and on how productive E-9 workers are.", 24)
         + h3("Largest changes in the price gain") + bullets([f"{RC_LAB.get(k, k)}: {pct(RC[k]['price'], 2, True)}" for k in sorted(RC, key=lambda k: -abs(RC[k]['price'] - price['net_Y']))[:3]], 24)))}
{foot("Blue: an outside parameter changed and all free parameters refit to the same targets. Orange: a model assumption changed, other parameters at baseline. Details: TESTS.md.")}""",
          [("Chart", f'''"The obvious next question is how much to trust these numbers. So we changed every parameter we set from outside, refitting the model each time, and we relaxed the main assumptions. The equal limit never moves net output by more than {pct(max(rc_eq, eq_max), 2)}. So the size result holds everywhere."'''),
           ("Price", f'''"The price gain is positive in every check, but its size moves around, from {pct(min(rc_lo, pr_lo), 2)} to {pct(max(rc_hi, pr_hi), 2)}. So read {pct(price["net_Y"], 1)} as a middle value, not a precise number. What moves it most is the premium slope and how productive EPS workers are. If they're only 74 percent as productive as a Korean worker, at full cost, the gain drops to {pct(PROD_LOW, 2)}. But in the survey that's only the first year. After that, firms rate them at 87 to 96 percent."''')])
    rc_rows = [["Check (all free parameters refit)", "Fit loss", "Permit price", "Equal limit"]] + [
        [RC_LAB.get(n, n), f"{v['loss']:.3f}", pct(v["price"], 2, True), pct(v["equal"], 3, True)] for n, v in RC.items()] + [
        ["Without the age targets, z<sub>0</sub> = 0 (loss on the other ten targets)", f"{L0:.3f}", pct(_na["price"], 2, True), pct(_na["equal"], 3, True)]]
    write("dec8-robust-b", f"""{h2("Robustness checks with refitting: the numbers")}
{table(rc_rows, [52, 14, 17, 17], 19)}""",
          [("Table", '"The numbers behind the chart, for questions. The fit loss shows how well each refit matches the same targets."')])
else:
    write("dec8-robust-a", f"""{kicker("Robustness")}{h2("Robustness 1: relaxing the model's assumptions")}
    {table([HEAD] + [trow(a, b) for a, b in A_ROWS], [52, 16, 16, 16], 21)}
    {foot("Change in net output against today under each assumption. Each row re-solves the economy; other parameters stay at the baseline. Details: TESTS.md in our repository.")}""",
          [("Table", f'"We relaxed every assumption we flagged. The equal limit never moves output by more than {pct(eq_max, 2)}. Even with caps cut to a quarter, so that many more plants are at their cap, the size link barely matters."'),
           ("Price", f'"The price gain is positive in every test, but its size moves. It nearly disappears, to {pct(TR['A2_productivity_low']['price'], 2)}, if EPS workers are only 74 percent as productive as Koreans at their full cost. In the survey that is the first year only; after that they reach 87 to 96 percent."')])
    write("dec8-robust-b", f"""{kicker("Robustness")}{h2("Robustness 2: the parameters we set from outside")}
    {table([HEAD] + [trow(a, b) for a, b in B_ROWS] + [["Extra Korean cost treated as pay, not a real cost", pct(C['price_premium_as_pay_vs_2024'], 2, True), "—", "—"]], [52, 16, 16, 16], 21)}
    {box(f"The size result holds in every case. The price gain is always positive but ranges from {pct(min(TR[k]['price'] for _, k in B_ROWS), 2)} to {pct(max(TR[k]['price'] for _, k in B_ROWS), 2)}: it is the one number to read as a range.", 23)}""",
          [("Table", f'"Next, each parameter we set from data or the literature, at its alternative value. Again the equal limit barely moves output, never more than {pct(max(abs(TR[k]['equal']) for _, k in B_ROWS), 2)}."'),
           ("Box", '"The price gain moves with the extra cost of Korean manual workers. If that cost were only higher pay, the gain would mostly disappear. Our survey evidence, that small plants do not pay Koreans more but cannot fill the jobs, is why we treat it as a real cost."')])

# ------------------------------------------------------------------ 33-36 conclusion
YF = lambda y: MIN["mfg_new_permits_issued"][y] / MIN["mfg_quota"][y]
write("dec8-policy", f"""{h2("What we learn, and what it means for policy")}
{row(col(h3("What we learn") + bullets([
    f"<b>The size rule is not where output is lost.</b> Removing the link to size: {pct(eq24['net_Y'], 2)}; {"the best reshaping of the caps: " + pct(tilt_best, 2, True) if tilt_best > 0 else "no reshaping of the caps we tried raises output"}. When caps rose 2.2–3× in 2023, E-9 workers per workplace rose {pct(PER('2024') / PER('2019') - 1)}",
    f"<b>Access is.</b> Letting any plant buy permits: {pct(price['net_Y'], 2, True)} net output, {pct(price['welfare_korean'], 2, True)} Korean households' consumption, with the same E-9 workforce",
    f"<b>Quantity matters, through {'wider eligibility' if FINAL else 'access'}.</b> 25% more EPS workers: {pct(q125['net_Y'], 1, True)}; but the quota was only {pct(YF('2024'))} used in 2024 and {pct(YF('2025'))} in 2025"], 24)),
     col(h3("For policy") + bullets([
    "<b>Raising or reshaping caps is a weak lever</b>: few plants are at their cap",
    "<b>Reform who can use EPS</b>: eligibility rules, the Korean-recruitment requirement, the points system and the paperwork",
    "<b>A priced permit</b> (a levy or an auction, with the revenue returned) would send workers to the plants that value them most",
    (f"<b>Say who loses</b>: under a price, Korean manual jobs fall {pct(-(RUNS['price']['korean_manual'] / RUNS['today_2024']['korean_manual'] - 1))} and the wage {pct(-WD['wage_change'], 1)}, and the smallest plants give up EPS workers to mid-sized plants" if FINAL else "<b>Say who loses</b>: under a price the smallest plants give up EPS workers to mid-sized plants")], 24)))}
{box(f"The access gain rests on the extra cost of Korean manual workers being a real cost, not pay, and on EPS workers being nearly as productive as Koreans; across our tests it ranges from {pct(pr_lo, 2, True)} to {pct(pr_hi, 2, True)}. Welfare here leaves out the EPS workers themselves.", 23)}""",
      [("Left", f'''"So what do we take from all this? Three things. First, the size rule, which looked like the obvious distortion, isn't where output is lost, and the 2023 cap increase is a real-world check that agrees. Second, access is what matters. Third, more workers help, but only if more plants can actually use EPS, because the quota isn't full anymore."'''),
       ("Right", f'''"For policy, that means changing the caps won't do much. Reform should focus on who can use EPS. A permit price is one way to send workers where they save the most. But it also moves workers away from the smallest plants, and we think that has to be said openly."'''),
       ("Box", f'''"And how big the gain is depends on two things we've talked about: that the hiring difficulty is a real cost, and that EPS workers are nearly as productive as Koreans."''')])
write("dec8-limits", f"""{kicker("Conclusion")}{h2("Limitations, and the data that would settle them")}
{bullets([
    f"<b>The price gain rests on two numbers</b>: the extra cost of Korean manual workers (its pattern is in the survey, its size is calibrated) and EPS productivity (at 74% of a Korean worker the gain falls to {pct(PROD_LOW, 2, True)})",
    f"<b>EPS users rarely close in the model</b>; Lee, Peri and Yang find that exposed firms closed more often",
    "<b>Too few EPS firms far below their cap</b>: the fixed cost of using EPS keeps tiny users out",
    "<b>Eligibility is random</b>; in reality rules and the points system decide. Redrawing it over time changes little",
    *(["<b>Manufacturing only</b>: all percentages are of manufacturing output; other sectors are outside the model"] if FINAL else []),
    "<b>EPS workers are outside the model</b>: we count their wages, not their wider welfare",
    "<b>Data that would settle these</b>: employment-insurance records of E-9 and Korean workers by plant, exits by E-9 status, and applications by plant size. The Ministry does not hold them in tables"], 25)}""",
      [("Bullets", f'''"Before we finish, we want to be upfront about what the model leaves out. For the numbers, the key inputs are the extra cost of hiring Korean manual workers and how productive EPS workers are. For interpretation, the model probably understates how fragile EPS firms are. Employment-insurance records by plant would settle most of this. The Ministry doesn't keep them as tables, so that's the natural next step."''')])
write("dec8-refs", f"""{h2("References")}
{bullets([
    "Asturias, J., Hur, S., Kehoe, T. J. and Ruhl, K. J. (2023). Firm entry and exit and aggregate growth. <i>American Economic Journal: Macroeconomics</i> 15(1)",
    "Ciccone, A. and Peri, G. (2005). Long-run substitutability between more and less educated workers: Evidence from U.S. states, 1950–1990. <i>Review of Economics and Statistics</i> 87(4)",
    "Dong, M., Lee, J. and Yang, H.-S. (2024). How does low-skilled immigration affect native wages? Evidence from Employment Permit System in Korea. <i>Oxford Economic Papers</i> 76(2)",
    "Garicano, L., Lelarge, C. and Van Reenen, J. (2016). Firm size distortions and the productivity distribution: Evidence from France. <i>American Economic Review</i> 106(11)",
    "Guner, N., Ventura, G. and Xu, Y. (2008). Macroeconomic implications of size-dependent policies. <i>Review of Economic Dynamics</i> 11(4)",
    "Hopenhayn, H. A. (1992). Entry, exit, and firm dynamics in long run equilibrium. <i>Econometrica</i> 60(5)",
    "Lee, J., Peri, G. and Yang, H.-S. (2026). The effects of a sudden stop in low-skilled immigration: Evidence from Korea's guest worker program. NBER Working Paper 34927",
    "Data: MDIS business census 2019 and 2024; KDI–World Bank EPS survey 2019; Ministry of Employment and Labor, reply to our disclosure request (Nov 30, 2026); Statistics Korea business demography (Oct 2026 release); 고용노동부 직종별사업체노동력조사 2026 H1"], 20)}
{foot("We worked with the AI assistant Claude (Anthropic) for literature search, fact-checking, coding, model runs and drafting, in line with the course AI policy.")}""",
      [("Close", f'''"That's our talk. Thank you, and we're happy to take questions."''')])

# ------------------------------------------------------------------ after the Dec 8 talk: Prof. Hur's advice, week by week (both decks)
ADVICE = [
    ("Oct 13<br>Four project ideas", "EPS and sales-tiered card fees are the most promising, since both have a threshold firms respond to. Check the data for bunching.",
     "Bunching tests on the business census and the small-business survey: no bunching at the card-fee tiers, so we chose EPS."),
    ("Oct 27<br>First EPS model", "If plants bunch at the cap steps, the model must show it. Use a Pareto tail for productivity. Write down every assumption.",
     "Pareto productivity tail, a grid that lets plants bunch at every cap step, and a written list of assumptions."),
    ("Nov 3<br>Survey and bunching", "Understand the baseline before running policies: policy functions, who uses EPS and why, whether the cap binds. Keep the model simple.",
     "Policy functions and checks of whether the cap binds, by plant size, under the 2019 and 2024 caps."),
    ("Nov 17<br>Model and targets", "The cap-share parameter is not supported by the survey. Use random eligibility with the full legal cap, and send a complete model write-up.",
     "Model v8: random eligibility and the full legal cap; the full write-up was sent that week."),
    ("Nov 24<br>Settled model", "Justify the extra cost of Korean manual workers. Use as many targets as parameters. Check the 0.00% equal limit. Tilt the cap schedule.",
     "Premium slope from the survey; ρ, ξ, δ and γ set from data or the literature; the variable that clears each market reported; the cap-tilt experiment."),
    ("Dec 8<br>Final talk", "Explain the taste shock and fix the notation. Add untargeted moments. Say why the eligibility rules exist. Limit open access to manufacturing's share. Show Fact 3 in levels. Fit closer to zero; young plants.",
     "All in the paper and the final deck: the rules and their aims, untargeted checks, access versus price, the consumption breakdown, redrawn charts, and a new baseline that targets young plants."),
]
write("dec8-advice", f"""{h2("Prof. Hur's advice after each talk, and what we did")}
{table([["Talk", "What he advised", "What we did"]] + [[f"<b>{a}</b>", b, c] for a, b, c in ADVICE], [16, 44, 40], 21)}""",
      [("Table", '"This slide keeps track of how the project changed. After each talk Professor Hur told us what to fix, and the right column is what we did about it before the next one."')])

if FINAL:
    # every model element needs a stated reason (Prof. Hur, Dec 8, said twice)
    _ex = CFG["external"]
    WHY = [("Two plant types, light and manual-intensive", f"Only some plants need many manual workers: {pct(TG['users']['value'], 1)} of plants use EPS (Fact 1)",
            "λ<sub>A</sub>, λ<sub>B</sub>, π<sub>B</sub>, c<sub>f,A</sub>, c<sub>f,B</sub>: chosen to match users, plant sizes and exit"),
           ("Pareto productivity x", "A few very large plants: the census size tail", f"γ = {_ex['gamma']['value']:g}, set from the census tail of plants with 50+ workers"),
           ("Persistent shock z", f"Incumbents shrink and close: the exit rate is {pct(TG['exit_rate']['value'], 1)}, the exogenous shock only {pct(P['delta'], 1)}",
            f"σ<sub>s</sub> chosen to match the exit rate; ρ<sub>s</sub> = {_ex['rho_s']['value']:g} held fixed and varied in robustness"),
           ("Entrants' productivity shift z<sub>0</sub>", f"Young plants: {pct(TG['share_age_0_4']['value'], 1)} of plants are aged 0–4 in the census; with z<sub>0</sub> = 0 the model has {pct(M0['share_age_0_4'], 1)}",
            f"z<sub>0</sub> = {P['z0']:.2f}, chosen to match the share and relative size of plants aged 0–4"),
           ("Extra cost of Korean manual workers", "Small plants cannot fill manual jobs with Koreans, yet do not pay them more (Facts 5–6)",
            f"ξ = {_ex['xi']['value']:g} from the survey's size slope; ψ chosen to match cap use"),
           ("Fixed cost of using EPS", "Few tiny EPS users; the median EPS firm uses about 60% of its cap (Fact 2)", "c<sub>m</sub> chosen to match cap use"),
           ("Random eligibility", "Access, not the cap, limits most firms (Facts 2–4)", "e is not chosen: it adjusts until all E-9 workers are used"),
           ("Logit exit shocks", "A numerical device that smooths the exit choice; σ<sub>ε</sub> → 0 gives Hopenhayn's cutoff", f"σ<sub>ε</sub> = {_ex['sig_e']['value']:g}, refit at 0.05 in robustness"),
           ("Free entry", "Standard Hopenhayn closure: the number of plants is endogenous", "c<sub>e</sub> chosen with the others")]
    write("dec8-model-why", f"""{h2("Why each part of the model is there")}
{table([["Model element", "What in the data it answers", "Its parameters and how they are set"]] + [[f"<b>{a}</b>", b, c] for a, b, c in WHY], [24, 40, 36], 20)}""",
          [("Table", '"The professor asked us to give a reason for every piece of the model. Each row is one piece, the fact it is there to explain, and how its parameters are set. The logit shocks are the one piece with no economic job: they only make the exit choice smooth enough to solve."')])
    write("dec8-eligibility", f"""{h2("Who may use EPS, and why the rules exist")}
{row(col(h3("The rules") + bullets([
    "A plant must first look for Korean workers through a public employment office, and may apply only if it could not hire: 14 days of search in most sectors in 2023, 7 days in 2026",
    "Manufacturing plants with fewer than 300 regular workers, or capital of 8 billion won or less; since late 2023, larger root-industry plants outside the capital area too",
    "Applications are ranked by points; lower-ranked plants wait for a later round",
    "A committee under the Prime Minister sets the sectors and the number of workers each year"], 23)),
     col(h3("Their stated aims") + bullets([
    "Let small firms that cannot find Korean workers hire foreign workers",
    "Keep the stay temporary, so workers do not settle permanently",
    "Limit the effect on Korean workers: changes are made “while minimizing the effect on the Korean labor market” (Ministry, 2022)"], 23)))}
{box("For 2026 the government cut the E-9 quota from 130,000 to 80,000 and raised the cap uplift for plants outside the capital area from 20% to 30%.", 23)}
{foot("Act on the Employment of Foreign Workers, Articles 1, 4, 6 and 8; Ministry of Employment and Labor press releases (Dec 29, 2022; Sep 2023; Dec 22, 2025; 2026); Suwon City business support portal.")}""",
          [("Rules", '"Since our results say access is what matters, it helps to know who decides access today. A plant has to try to hire Koreans first, it has to be small enough, and then it is ranked by points."'),
           ("Aims", '"The rules have reasons. They protect Korean jobs and keep the program temporary. So when we say wider access raises output, there is a cost on the other side, which we come back to at the end."')])

    untg = [["Not targeted", "Data", "Model", "Source"],
            ["Average plant size, 2019", f"{C19['average_size']:.2f}", f"{B19['avg_size']:.2f}", "Census 2019"],
            ["Plants with 1–4 workers, 2019", pct(C19['share_1_4'], 1), pct(B19['share_small'], 1), "Census 2019"],
            ["Plants with 50+ workers, 2019", pct(C19['share_50plus'], 1), pct(B19['share_50plus'], 1), "Census 2019"],
            ["Plants using EPS, 2019", pct(TG['users_2019']['value'], 1), pct(B19['users'], 1), "Ministry ÷ census 2019"],
            ["Median use of the 2019 cap", pct(H['median']), pct(RUNS['hist_2019']['median']), "EPS survey 2019"],
            ["EPS users at or above the 2019 cap", pct(H['at_or_above_cap']), pct(B19['at_or_above_cap']), "EPS survey 2019"],
            ["Closure response to losing E-9 workers", "0.152", f"{B19['slope_lpy']:.3f}", "Lee, Peri and Yang (2026)"]] + ([
            ["New firms alive after 1 year", pct(SV['data']['survival']['1'], 1), pct(SV['baseline']['survival']['1'], 1), "Statistics Korea"],
            ["New firms alive after 5 years", pct(SV['data']['survival']['5'], 1), pct(SV['baseline']['survival']['5'], 1), "Statistics Korea"]] if FINAL else [])
    write("dec8-untargeted", f"""{h2("Checks against data the model was not fit to")}
{table(untg, [42, 14, 14, 30], 22)}
{box(f"Close: plants with 50+ workers and EPS use in 2019. Misses, with reasons: average size in 2019 (technology is held fixed, so the model cannot reproduce the fall in plant size between the two censuses), and almost no closure response (EPS users rarely exit in the model)." + (" Too few new firms survive their first years (slide " + str(PG['dec8-young']) + ")." if FINAL else " Young plants, a miss before, are now targeted (slide " + str(PG['dec8-young']) + ")."), 22)}""",
          [("Table", '"The professor asked for moments we did not target. The model gets large plants and EPS use in 2019 about right without being fit to them. It misses on average size in 2019 and on closures, and we say why rather than hide it. The last two rows are new: Statistics Korea reports how many new manufacturing firms are still around after one and five years, and our model keeps too few of them. I come back to that on the young-plant slide."')])

    _acc = lambda a: min(AP["rows"].values(), key=lambda r: abs(r["access"] - a))
    _alist = [MSH["share_establishments"], MSH["share_workers"], AP["e_2024"], 0.3, 0.5, 1.0]
    _alab = {MSH["share_establishments"]: " (manufacturing's share of establishments)", MSH["share_workers"]: " (its share of workers)",
             AP["e_2024"]: " (today's eligible share)", 1.0: " (any plant)"}
    write("dec8-res-access", f"""{h2("Access, not the price, does the work")}
{table([["Plants that may buy permits", "Price ÷ wage", "E-9 workforce used", "Net output", "Korean consumption"]] +
       [[pct(_acc(a)["access"], 1) + _alab.get(a, ""), f"{_acc(a)['p_over_w']:.2f}", pct(_acc(a)["eps_used_share"]),
         pct(_acc(a)["net_Y"], 2, True), pct(_acc(a)["welfare_korean"], 2, True)] for a in _alist], [40, 13, 17, 15, 15], 23, hi=(5,))}
{box(f"A permit price for today's eligible plants alone changes net output by only {pct(_acc(AP['e_2024'])['net_Y'], 2, True)}. The gain grows as more plants may buy permits, up to {pct(_acc(1.0)['net_Y'], 2, True)} when any plant can. With access below today's share, part of the E-9 workforce goes unused even at a zero price.", 23)}
{foot("Permits open to a random share of new plants; 2024 caps baseline; same E-9 workforce. Manufacturing shares: MDIS business census 2024 and Statistics Korea 2024 business census (provisional).")}""",
          [("Table", f'''"The professor asked what happens if open access applies only to a share of plants. So we limit who may buy permits. At today's eligible share, a price adds almost nothing. All the gain comes from letting more plants in."'''),
           ("Box", '"If access is as small as manufacturing’s share of all establishments, there are not even enough buyers to use all the E-9 workers. So the headline really is about access."')])

    _dc = [(WD["permit_revenue"], "permit revenue, returned to households"), (WD["korean_wages"], "Korean workers' wages"),
           (WD["profits_net_of_fees"], "plant profits, after permit fees")]
    write("dec8-res-decomp", f"""{h2("Where Korean households' gain comes from under a permit price")}
{cards([card(pct(WD['consumption'], 2, True), "Korean households' consumption", True)] + [card(pct(v, 2, True), t) for v, t in _dc])}
{box(f"The permit works like an auctioned quota rather than a tariff: the same number of workers, and the government collects the price. Korean wages fall {pct(-WD['wage_change'], 1)} because EPS workers now do more of the manual work, and Korean manual jobs fall {pct(-(RUNS['price']['korean_manual'] / RUNS['today_2024']['korean_manual'] - 1))}. Returned to households, the revenue more than makes up for it.", 23)}
{foot(f"Changes against today, as a share of today's Korean consumption; permit price = {WD['permit_price_over_wage']:.2f} of the wage. Korean consumption = net output minus EPS workers' wages.")}""",
          [("Cards", f'''"Where does the money go? The government collects {pct(WD["permit_revenue"], 1)} of consumption in permit revenue. Korean wages fall by {pct(-WD["korean_wages"], 1)} of consumption, and profits barely move. Net, Korean households gain {pct(WD["consumption"], 2)}."'''),
           ("Box", '"So it is like a quota license that is sold rather than given away. Korean manual workers lose some jobs and some wage, and the revenue is what compensates them."')])

    _ys = YV["Y_z0_same"]
    write("dec8-young", f"""{h2("Young plants: entrants start at a different productivity")}
{table([["", "Plants aged <span style=\"white-space:nowrap\">0–4</span>", "Their size ÷ average", "Exit rate", "Permit price", "Equal limit"],
        ["Data (census 2024; exit: Statistics Korea)", pct(TG['share_age_0_4']['value'], 1), f"{TG['rel_size_age_0_4']['value']:.2f}", pct(TG['exit_rate']['value'], 1), "", ""],
        ["Before: entrants drawn like incumbents (z<sub>0</sub> = 0)", pct(M0['share_age_0_4'], 1), f"{M0['rel_size_age_0_4']:.2f}", pct(M0['exit_rate'], 1), pct(C0['price_vs_2024']['net_Y'], 2, True), pct(C0['equal_vs_2024']['net_Y'], 3, True)],
        ["Entrants one s.d. below the mean (earlier parameters)", pct(YSC[-1.0]['share_age_0_4'], 1), f"{YSC[-1.0]['rel_size_age_0_4']:.2f}", "", "", ""],
        [f"Now: z<sub>0</sub> chosen to match the age moments (z<sub>0</sub> = {P['z0']:.2f})", pct(B24['share_age_0_4'], 1), f"{B24['rel_size_age_0_4']:.2f}", pct(B24['exit_rate'], 1), pct(price['net_Y'], 2, True), pct(eq24['net_Y'], 3, True)]],
       [38, 12, 13, 11, 13, 13], 22, hi=(4,))}
{box(f"Starting entrants below the mean, so that they grow, moves both age moments the wrong way: they exit at once and survivors are small. Without the age targets, z<sub>0</sub> is not pinned down (freeing it leaves the loss at {_ys['loss']:.3f} vs {L0:.3f}). With them, entrants start above the mean and more survive their first years; the cost is a higher exit rate.<br><br>"
     f"Why young plants are still {pct(-GAPS['share_age_0_4'], 0)} short: with Statistics Korea's survival rates for new manufacturing firms ({pct(SV['data']['survival']['1'], 0)} alive after one year, {pct(SV['data']['survival']['5'], 0)} after five) and the {pct(TG['exit_rate']['value'], 1)} exit rate, a stationary economy has only {pct(SV['data']['stationary_share_age_0_4'], 1)} of firms aged 0–4, and plant numbers grew {pct(SV['data']['plant_growth_2019_2024'], 0)} from 2019 to 2024. And in the model too few entrants survive ({pct(SV['baseline']['survival']['1'], 0)} after one year), because low-productivity entrants leave at once. <b>The ranking of the two policies is the same in both.</b>", 22)}""",
          [("Table", f'''"The professor suggested letting young plants grow, by having entrants start with low productivity. In our model that makes young plants even fewer and smaller. So instead we let the model choose where entrants start, and match the census numbers on young plants. That needs entrants that start high. Young plants go from {pct(M0['share_age_0_4'] / TG['share_age_0_4']['value'] - 1, 0)} off to {pct(B24['share_age_0_4'] / TG['share_age_0_4']['value'] - 1, 0)}. The permit price now gains {pct(price["net_Y"], 2)}, and the equal limit still does almost nothing."'''),
           ("Gap", f'''"Young plants are still {pct(-GAPS['share_age_0_4'], 0)} short of the census. Part of that is the data: with Korea's own survival rates and exit rate, an economy that isn't growing would have about {pct(SV['data']['stationary_share_age_0_4'], 0)} young firms, and the number of plants grew {pct(SV['data']['plant_growth_2019_2024'], 0)} in five years. The other part is the model: {pct(1 - SV['baseline']['survival']['1'], 0)} of our entrants leave after one year, against {pct(1 - SV['data']['survival']['1'], 0)} in the data."''')])

    _lk = lambda u: f'<a href="{u}" style="color:{STEEL}">{u.replace("https://", "")}</a>'
    write("dec8-links", f"""{h2("The paper, the code and every talk")}
{table([["What", "Where"],
        ["Paper: “Who Should Get Korea's Guest Workers? Plant Size, Access, and Output under the Employment Permit System” (December 15, 2026)", "Submitted to Prof. Sewon Hur"],
        ["Replication package: code, model results and the steps to rebuild every table and figure", _lk(REPO)],
        ["This final presentation", _lk(DECK_FINAL)],
        ["All our presentations this semester, by date", _lk(DECK_ALL)]], [52, 48], 24)}
{box("Survey and census microdata are not in the repository, under the MDIS terms of use; the repository records where they come from and how each sample is built.", 23)}""",
          [("Table", '"Everything is online. The repository has the code and the results behind every number, and the other link keeps all of our talks from the semester."')])

import re as _re
with open(os.path.join(HERE, "SCRIPT_final.md" if FINAL else "SCRIPT.md"), "w") as f:
    f.write("# Dec 8 talk: speaker script\n\nGenerated by `build.py` from the slide notes, so it always matches the slides. "
            "Read it as a guide, not word for word. Presenters: " + ", ".join(f"{n} from slide {PG[k]}" for n, k in PARTS) + f"; backup slides from {PG[BACKUP[0]]}.\n")
    for sid in ORDER:
        _h = _re.search(r"<h[12][^>]*>(.*?)</h[12]>", open(os.path.join(SL, sid + ".html")).read(), _re.S)
        _t = _re.sub(r"\s+", " ", _re.sub("<[^>]+>", " ", _h.group(1))).strip() if _h else sid.replace("dec8-", "")
        f.write(f"\n## Slide {PG[sid]}: {_t}\n")
        for a, b in SCRIPT.get(sid, []):
            f.write(f"\n**{a}.** {_re.sub('<[^>]+>', '', b).strip().strip(chr(39))}\n")
json.dump(ORDER, open(os.path.join(ROOT, "order.json"), "w"))   # read by fit_fonts.py
print("slides", PG, "total", TOTAL)
