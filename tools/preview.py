#!/usr/bin/env python3
"""Self-contained preview of profile/README.md styled like GitHub's org page (images inlined).

Run:  python3 tools/preview.py  -> profile/preview.html (git-ignored)
"""
import base64, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, str(ROOT / "tools" / "build_org_cards.py")], check=True)
md = (ROOT / "profile" / "README.md").read_text()

def inline(m):
    data = (ROOT / "profile" / m.group(1)).read_bytes()
    return 'src="data:image/svg+xml;base64,' + base64.b64encode(data).decode() + '"'

html = re.sub(r'src="\./(assets/[^"]+)"', inline, md)
html = re.sub(r"^### (.+)$", r"<h3>\1</h3>", html, flags=re.M)
html = re.sub(r"\n\n+", "\n<br>\n", html)

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aether org page preview</title>\n<meta name="claude:search" content="A draft preview of a company's GitHub organization profile page, shown before it goes live. Dark cards: a banner about AI agents with guardrails and a hackathon award, two product case cards, a three-column services row and a founder strip. Toggles switch light or dark and phone width.">
<style>
 :root {{ color-scheme: dark light; }}
 body {{ margin:0; font:14px -apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif; background:#0d1117; color:#e6edf3; }}
 body.light {{ background:#fff; color:#1f2328; }}
 .bar {{ position:sticky; top:0; padding:10px 16px; display:flex; gap:10px; align-items:center; flex-wrap:wrap;
        background:#161b22; color:#e6edf3; border-bottom:1px solid #30363d; z-index:1; }}
 .bar button {{ background:#21262d; color:#e6edf3; border:1px solid #30363d; border-radius:6px; padding:6px 12px; cursor:pointer; font:inherit; }}
 .tag {{ font:12px ui-monospace,Menlo,monospace; color:#8b949e; }}
 .org {{ max-width:1012px; margin:20px auto 0; padding:0 16px; display:flex; gap:14px; align-items:center; }}
 .avatar {{ width:64px; height:64px; border-radius:10px; background:#1b263a; border:1px solid #30363d; display:grid; place-items:center;
           font:800 26px -apple-system,sans-serif; color:#f2b34a; }}
 .org h1 {{ margin:0; font-size:24px; }} .org p {{ margin:4px 0 0; color:#8b949e; }}
 .wrap {{ max-width:980px; margin:16px auto 40px; padding:24px; border:1px solid #30363d; border-radius:6px; }}
 .wrap img {{ display:block; margin:0 0 8px; max-width:100%; }}
 h3 {{ margin:24px 0 12px; font-size:16px; }} a {{ color:#4493f8; }}
 p[align=center] {{ text-align:center; }}
 body.phone .wrap, body.phone .org {{ max-width:390px; }}
</style></head>
<body>
<div class="bar"><b>github.com/Aether-Technology-Services</b><span class="tag">draft preview · not published</span>
 <span style="flex:1"></span>
 <button onclick="document.body.classList.toggle('light')">Light / dark</button>
 <button onclick="document.body.classList.toggle('phone')">Phone width</button>
</div>
<div class="org"><div class="avatar">A</div><div><h1>Aether Technology Services</h1><p>Stamford, CT</p></div></div>
<div class="wrap">{html}</div>
</body></html>"""
(ROOT / "profile" / "preview.html").write_text(page)
print(ROOT / "profile" / "preview.html")
