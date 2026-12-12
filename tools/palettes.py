#!/usr/bin/env python3
"""Preview the org page cards in several background palettes.

Run:  python3 tools/palettes.py  -> profile/palettes.html (git-ignored)
Builds the cards once (dark), then recolours each SVG by swapping hex values.
"""
import base64, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from palette_defs import PALETTES, recolour
from build_org_cards import DARK, STAMP

ROOT = Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, str(ROOT / "tools" / "build_org_cards.py")], check=True, capture_output=True)

md = (ROOT / "profile" / "README.md").read_text()
assets = sorted(set(re.findall(r'src="\./(assets/[^"]+)"', md)))
src_svgs = {a: (DARK / Path(a).name.replace(f"-{STAMP}", "")).read_text() for a in assets}


def body_for(key):
    _, _, mapping = PALETTES[key]
    html = md
    for a, s in src_svgs.items():
        uri = "data:image/svg+xml;base64," + base64.b64encode(recolour(s, mapping).encode()).decode()
        html = html.replace(f'src="./{a}"', f'src="{uri}"')
    html = re.sub(r"^### (.+)$", r"<h3>\1</h3>", html, flags=re.M)
    return re.sub(r"\n\n+", "\n<br>\n", html)


tabs = "".join(f'<button data-k="{k}" data-mode="{m}">{escape_label}</button>'
               for k, (escape_label, m, _) in PALETTES.items())
views = "".join(f'<section id="v-{k}" hidden>{body_for(k)}</section>' for k in PALETTES)

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aether org page: background options</title>
<meta name="claude:search" content="A side-by-side chooser for the background colour of a company's GitHub organization profile cards. Buttons switch between a dark midnight look, a softer slate, and three light options (paper grey, pale blue mist, warm linen); another toggle shows each on GitHub's light or dark page.">
<style>
 body {{ margin:0; font:14px -apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif; background:#ffffff; color:#1f2328; }}
 body.gh-dark {{ background:#0d1117; color:#e6edf3; }}
 .bar {{ position:sticky; top:0; z-index:1; padding:10px 16px; display:flex; gap:8px; align-items:center; flex-wrap:wrap;
        background:#161b22; color:#e6edf3; border-bottom:1px solid #30363d; }}
 .bar button {{ min-height:36px; background:#21262d; color:#e6edf3; border:1px solid #30363d; border-radius:6px; padding:6px 12px; cursor:pointer; font:inherit; }}
 .bar button[aria-pressed=true] {{ background:#1f6feb; border-color:#1f6feb; }}
 .bar .sep {{ flex:1; }}
 .note {{ max-width:980px; margin:14px auto 0; padding:0 16px; color:#59636e; }}
 body.gh-dark .note {{ color:#8b949e; }}
 .wrap {{ max-width:980px; margin:12px auto 40px; padding:24px; border:1px solid #d0d7de; border-radius:6px; }}
 body.gh-dark .wrap {{ border-color:#30363d; }}
 .wrap img {{ display:block; margin:0 0 8px; max-width:100%; }}
 h3 {{ margin:24px 0 12px; font-size:16px; }} a {{ color:#0969da; }} body.gh-dark a {{ color:#4493f8; }}
 p[align=center] {{ text-align:center; }}
</style></head>
<body>
<div class="bar"><b>Card background</b>{tabs}<span class="sep"></span>
 <button id="gh">GitHub page: light</button></div>
<p class="note" id="note"></p>
<div class="wrap">{views}</div>
<script>
{{
 const btns=[...document.querySelectorAll('.bar button[data-k]')], gh=document.getElementById('gh'), note=document.getElementById('note');
 const show=k=>{{
   btns.forEach(b=>b.setAttribute('aria-pressed', b.dataset.k===k));
   document.querySelectorAll('section').forEach(s=>s.hidden = s.id!=='v-'+k);
   const b=btns.find(b=>b.dataset.k===k);
   note.textContent = b.textContent + ' · shown on GitHub\\'s ' + (document.body.classList.contains('gh-dark')?'dark':'light') + ' page.';
 }};
 let cur='paper';
 btns.forEach(b=>b.addEventListener('click',()=>{{cur=b.dataset.k;show(cur);}}));
 gh.addEventListener('click',()=>{{document.body.classList.toggle('gh-dark');
   gh.textContent='GitHub page: '+(document.body.classList.contains('gh-dark')?'dark':'light');show(cur);}});
 show(cur);
}}
</script>
</body></html>"""
out = ROOT / "profile" / "palettes.html"
out.write_text(page)
print(out)
