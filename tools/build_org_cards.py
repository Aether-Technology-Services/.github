#!/usr/bin/env python3
"""Build the SVG cards for the Aether Technology Services org profile (profile/README.md).

Run:  python3 tools/build_org_cards.py   (writes profile/assets/<card>-<STAMP>.svg)
Cards are drawn dark into tools/.build, then recoloured with PALETTE (see palette_defs.py).
When a card changes, bump STAMP: GitHub caches images by file name.
Reuses the card style and the product visuals from Badri's personal profile
(~/Developer/GitRepository/revali-2019/tools/build_cards.py) so both pages match.
"""
import importlib.util
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
PALETTE = "mist"
STAMP = "mist-2"
FINAL = ROOT / "profile" / "assets"
DARK = OUT = ROOT / "tools" / ".build"
OUT.mkdir(parents=True, exist_ok=True)

_src = Path.home() / "Developer/GitRepository/revali-2019/tools/build_cards.py"
_spec = importlib.util.spec_from_file_location("personal_cards", _src)
pc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pc)
pc.OUT = OUT  # personal card() writes into this repo's assets instead

BG, EDGE, INK, MUTED, DIM = pc.BG, pc.EDGE, pc.INK, pc.MUTED, pc.DIM
AMBER, TEAL, GREEN, BLUE, VIOLET, ROSE = pc.AMBER, pc.TEAL, pc.GREEN, pc.BLUE, pc.VIOLET, pc.ROSE
svg = pc.svg


def banner():
    w, h = 1000, 330
    b = [f'<rect x="1" y="1" width="998" height="{h - 2}" rx="16" fill="{BG}" stroke="{EDGE}"/>',
         f'<text x="40" y="44" class="mono" font-size="11" fill="{AMBER}">AETHER TECHNOLOGY SERVICES</text>',
         f'<text x="40" y="92" font-size="38" font-weight="800" fill="{INK}">AI agents with guardrails</text>',
         f'<text x="40" y="124" font-size="17" fill="{MUTED}">Built for work where mistakes are expensive.</text>',
         # award pill
         f'<g><rect x="40" y="146" width="330" height="32" rx="16" fill="#2a2312" stroke="{AMBER}"/>'
         f'<circle cx="60" cy="162" r="9" fill="{AMBER}"/><text x="60" y="166.5" text-anchor="middle" font-size="11" font-weight="800" fill="{BG}">2</text>'
         f'<text x="78" y="167" font-size="13.5" font-weight="600" fill="{AMBER}">2nd place · Supabase Builder Day NYC</text></g>']
    # three principles
    for i, (t, c) in enumerate([("Limits enforced in plain code", TEAL),
                                ("People approve what matters", ROSE),
                                ("Every step logged", BLUE)]):
        y = 214 + i * 30
        b.append(f'<circle cx="48" cy="{y - 4}" r="4" fill="{c}"/>'
                 f'<text x="62" y="{y + 1}" font-size="14.5" fill="{INK}">{escape(t)}</text>')
    b.append(f'<text x="40" y="306" font-size="12.5" fill="{DIM}">20+ years of high-availability platforms in banking and global commerce, applied to letting software agents do real work safely.</text>')
    # right: agent -> guardrail -> human -> log pipeline
    b.append(f'<line x1="560" y1="60" x2="560" y2="270" stroke="{EDGE}"/>')
    steps = [("AGENT", "proposes an action", VIOLET, 96),
             ("GUARDRAIL", "limits checked in code", TEAL, 150),
             ("HUMAN", "approves big moves", ROSE, 204),
             ("AUDIT LOG", "every step recorded", BLUE, 258)]
    for i, (k, d, c, y) in enumerate(steps):
        b.append(f'<rect x="610" y="{y - 20}" width="340" height="40" rx="10" fill="#1b263a" stroke="{EDGE}"/>'
                 f'<rect x="610" y="{y - 20}" width="340" height="40" rx="10" fill="none" stroke="{c}" class="lit" style="animation-delay:{i * 0.8}s"/>'
                 f'<text x="630" y="{y + 4.5}" class="mono" font-size="11.5" fill="{c}">{k}</text>'
                 f'<text x="930" y="{y + 4.5}" text-anchor="end" font-size="13" fill="{INK}">{escape(d)}</text>')
        if i < 3:
            b.append(f'<line x1="780" y1="{y + 20}" x2="780" y2="{y + 34}" stroke="{c}" class="flow"/>')
    css = (".lit{opacity:0;animation:lit 3.2s ease-in-out infinite}"
           "@keyframes lit{0%,100%{opacity:0}10%,30%{opacity:1}45%{opacity:0}}")
    alt = ("Aether Technology Services: AI agents with guardrails, built for work where mistakes are expensive. "
           "2nd place at Supabase Builder Day NYC. Limits enforced in plain code, people approve what matters, every step logged.")
    (OUT / "banner.svg").write_text(svg(w, h, "".join(b), css, alt))


def services():
    w, h = 1000, 250
    cols = [("01", "Agent pilots to production", TEAL,
             ["From a working prototype to a", "governed, monitored system", "your team can trust."],
             "limits in code · approvals · audit log"),
            ("02", "Architecture & platform reviews", BLUE,
             ["Integration, resilience and cloud", "modernization for platforms", "that can't go down."],
             "written review · risk list · action plan"),
            ("03", "Delivery & portfolio leadership", AMBER,
             ["Interim and fractional leadership", "for programs that need to land,", "in banking and commerce."],
             "one portfolio view · weekly status")]
    b = [f'<rect x="1" y="1" width="998" height="{h - 2}" rx="14" fill="{BG}" stroke="{EDGE}"/>',
         f'<text x="36" y="38" class="mono" font-size="11" fill="{DIM}">WHAT WE DO</text>']
    for i, (n, t, c, lines, get) in enumerate(cols):
        x = 36 + i * 322
        if i:
            b.append(f'<line x1="{x - 18}" y1="58" x2="{x - 18}" y2="226" stroke="{EDGE}"/>')
        b.append(f'<text x="{x}" y="80" font-size="26" font-weight="800" fill="{c}">{n}</text>'
                 f'<text x="{x}" y="110" font-size="16.5" font-weight="700" fill="{INK}">{escape(t)}</text>')
        for j, ln in enumerate(lines):
            b.append(f'<text x="{x}" y="{138 + j * 20}" font-size="13.5" fill="{MUTED}">{escape(ln)}</text>')
        b.append(f'<text x="{x}" y="222" class="mono" font-size="9.5" fill="{c}">{escape(get.upper())}</text>')
    alt = "What we do: " + "; ".join(f"{t}: {' '.join(l)} You get: {g}." for _, t, _, l, g in cols)
    (OUT / "services.svg").write_text(svg(w, h, "".join(b), "", alt))


def founder():
    w, h = 1000, 160
    b = [f'<rect x="1" y="1" width="998" height="{h - 2}" rx="14" fill="{BG}" stroke="{EDGE}"/>',
         f'<text x="36" y="38" class="mono" font-size="11" fill="{DIM}">FOUNDER</text>',
         f'<text x="36" y="70" font-size="20" font-weight="700" fill="{INK}">Badrinath Ramamoorthy</text>',
         f'<text x="36" y="96" font-size="13.5" fill="{INK}">Technology Leadership · IT Portfolio Management</text>',
         f'<text x="36" y="117" font-size="13.5" fill="{INK}">Enterprise Architecture · Platform Engineering</text>',
         f'<text x="36" y="140" font-size="13" fill="{MUTED}">Stamford, CT</text>',
         f'<text x="560" y="38" class="mono" font-size="11" fill="{DIM}">PREVIOUSLY</text>']
    x = 560
    for co, logo in [("UBS", "ubs"), ("Lloyds Banking Group", "lloyds"), ("Fanatics", "fanatics")]:
        pw = len(co) * 7.0 + 46
        b.append(f'<rect x="{x}" y="58" width="{pw:.0f}" height="30" rx="15" fill="none" stroke="{AMBER}"/>'
                 + pc.logo_badge(logo, x + 5, 63, 20) +
                 f'<text x="{x + 32}" y="77.5" font-size="12.5" font-weight="600" fill="{INK}">{escape(co)}</text>')
        x += pw + 10
    alt = "Founder: Badrinath Ramamoorthy, technology leadership, IT portfolio management, enterprise architecture and platform engineering leader in Stamford, CT; previously UBS, Lloyds Banking Group and Fanatics."
    (OUT / "founder.svg").write_text(svg(w, h, "".join(b), "", alt))


if __name__ == "__main__":
    banner()
    v, c = pc.v_diary(); pc.card("case-diary", 1, "award", "Hackathon Diary",
        ["Your hackathon, replayed as your portfolio. Built live with Claude", "Code on Supabase: Auth, Postgres + RLS, Realtime, Storage."],
        [("Solo", "built live on the day"), ("Live", "try it now")], v, c)
    v, c = pc.v_guard(); pc.card("case-guardrails", 2, "hack", "Earned Authority",
        ["Agents trade paper money, but plain code checks every order", "and anything big waits for a human to approve with Face ID."],
        [("Every", "order checked in code"), ("One tap", "human approval")], v, c)
    services()
    founder()
    from palette_defs import PALETTES, recolour
    mapping = PALETTES[PALETTE][2]
    FINAL.mkdir(parents=True, exist_ok=True)
    for old in FINAL.glob("*.svg"):
        old.unlink()
    for p in sorted(DARK.glob("*.svg")):
        (FINAL / f"{p.stem}-{STAMP}.svg").write_text(recolour(p.read_text(), mapping))
    print("wrote", sorted(p.name for p in FINAL.glob("*.svg")))
