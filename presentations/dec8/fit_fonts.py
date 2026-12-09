"""Choose a body-text scale for each Dec 8 slide so that text fills the slide without overflowing.

  python3 fit_fonts.py <scratch dir>
For each candidate scale k, builds every slide at k (build.py reads font_scale.json), renders all slides in one page in
headless Chrome, and measures where the slide's flowing content ends. The chosen scale for a slide is the largest k whose
content still ends above the slide's bottom margin (140 px, or 220 px above the equation strip) and stays inside the
side margins. Writes font_scale.json. Titles, footnotes, page numbers and the equation strip are never scaled.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
KS = [1.0, 1.08, 1.16, 1.24, 1.32]          # capped so body text stays well below title size
SKIP = {"dec8-cover", "dec8-refs"}            # the cover is laid out by hand; references stay small
SAFETY = 12                                   # px kept free above the margin
FINAL = os.environ.get("FINAL") == "1"        # FINAL=1: the standalone final deck (font_scale_final.json)
SCALE_F = os.path.join(HERE, "font_scale_final.json" if FINAL else "font_scale.json")

B = json.load(open(os.path.join(HERE, "blobs_final.json" if FINAL else "blobs.json")))
LOC = {v: "file://" + os.path.join(HERE, k if k.startswith("fig_") else "photos/" + k) for k, v in B.items() if k != "_logo"}
if "_logo" in B:
    LOC[B["_logo"]] = "file://" + os.path.expanduser("~/.claude/assets/yonsei-emblem.png")
LOC["/_blob/921ccfeb3c9f6d9c3ed1cc4a5be8bdd4"] = "file://" + os.path.expanduser("~/.claude/assets/yonsei-emblem.png")
JS = """<script>
window.addEventListener('load', () => setTimeout(() => {
  const out = {};
  document.querySelectorAll('section.s').forEach(sec => {
    const r0 = sec.getBoundingClientRect(), cs = getComputedStyle(sec);
    let bottom = 0, right = 0;
    for (const c of sec.children) {
      const st = getComputedStyle(c);
      if (st.position === 'absolute' || c.tagName === 'ASIDE') continue;
      const r = c.getBoundingClientRect();
      bottom = Math.max(bottom, r.bottom - r0.top);
      right = Math.max(right, r.right - r0.left, r0.left + c.scrollWidth - r0.left);
    }
    out[sec.id] = {bottom, right, limit: 1080 - parseFloat(cs.paddingBottom)};
  });
  const pre = document.createElement('pre'); pre.id = 'out'; pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
}, 1500));
</script>"""
CSS = ("<style>*{margin:0;padding:0;box-sizing:border-box} .w{position:relative;width:1920px;height:1080px;overflow:hidden}"
       " section.s{position:relative;width:1920px;height:1080px;overflow:hidden} table{border-collapse:collapse}"
       " td{padding:6px 12px} ul{padding-left:1.2em}</style>")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:'
         'wght@400..700&display=swap" rel=stylesheet>')


ids = []


def measure(k):
    json.dump({"*": k}, open(SCALE_F, "w"))
    root = os.path.join(SCR, f"fit_{k}")
    os.makedirs(os.path.join(root, "project/slides"), exist_ok=True)
    subprocess.run([sys.executable, os.path.join(HERE, "build.py"), root, "1" if FINAL else "76"], check=True, capture_output=True, cwd=HERE)
    global ids
    ids = [i for i in json.load(open(os.path.join(root, "order.json"))) if i not in SKIP]
    parts = []
    for i in ids:
        h = open(os.path.join(root, "project/slides", i + ".html")).read()
        h = re.sub(r"<aside>.*?</aside>", "", h, flags=re.S)
        for b, f in LOC.items():
            h = h.replace(b, f)
        parts.append('<div class="w">' + h.replace("<section", "<section class=s", 1) + "</div>")
    page = os.path.join(root, "all.html")
    open(page, "w").write(f"<!doctype html><meta charset=utf-8>{FONTS}{CSS}<body>{''.join(parts)}{JS}</body>")
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                          "--virtual-time-budget=6000", "--window-size=1920,1080", "--dump-dom", "file://" + page],
                         capture_output=True, text=True, timeout=240).stdout
    return json.loads(re.search(r'<pre id="out">(.*?)</pre>', dom, re.S).group(1).replace("&quot;", '"'))


res = {k: measure(k) for k in KS}
best = {}
for i in ids:
    ok = [k for k in KS if res[k][i]["bottom"] <= res[k][i]["limit"] - SAFETY and res[k][i]["right"] <= 1920 - 120]
    best[i] = max(ok) if ok else 1.0
    print(f"{i:<22} " + " ".join(f"{k}:{res[k][i]['bottom']:.0f}/{res[k][i]['limit']:.0f}" for k in KS) + f"  -> {best[i]}")
json.dump(best, open(SCALE_F, "w"), indent=1)
print("over the margin even at 1.0:", [i for i in ids if res[1.0][i]["bottom"] > res[1.0][i]["limit"] - SAFETY or res[1.0][i]["right"] > 1920 - 120])
