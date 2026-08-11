#!/usr/bin/env python3
"""Generate the Evo-Cucei profile banners (dark + light) as animated SVG.

The mark is a vector reconstruction of the Evo-Cucei logo: a node-graph "E"
whose spine is an open ring of particles running purple -> blue -> cyan -> green,
with three connector arms. The background carries a converging swarm, a nod to
population-based metaheuristics.

    python3 assets/make_banner.py

Writes assets/banner-dark.svg and assets/banner-light.svg.
"""

import math
import random
from pathlib import Path

W, H = 1280, 360
CX, CY, R = 196, 180, 112

# Logo gradient stops, sampled from the source artwork.
STOPS = [
    (0.00, "#A855F7"),  # violet
    (0.28, "#6366F1"),  # indigo
    (0.52, "#2563EB"),  # blue
    (0.74, "#06B6D4"),  # cyan
    (1.00, "#10B981"),  # emerald
]


def ramp(t):
    """Sample the logo gradient at t in [0, 1]."""
    t = min(max(t, 0.0), 1.0)
    for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
        if t <= t1:
            k = 0 if t1 == t0 else (t - t0) / (t1 - t0)
            a = [int(c0[i:i + 2], 16) for i in (1, 3, 5)]
            b = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
            return "#%02X%02X%02X" % tuple(round(x + (y - x) * k) for x, y in zip(a, b))
    return STOPS[-1][1]


def ring():
    """Particles along the open arc of the 'E' spine, thick at the top."""
    out = []
    n = 34
    a0, a1 = math.radians(74), math.radians(-78)  # sweeps the long way, over the left
    for i in range(n):
        k = i / (n - 1)
        ang = a0 + (a1 - a0 + 2 * math.pi) * k  # counter-clockwise through 180 deg
        x = CX + R * math.cos(ang)
        y = CY - R * math.sin(ang)
        # heavy at the top of the arc, tapering to a fine tail at the bottom
        taper = (1.0 - k) ** 0.85 * min(1.0, (k + 0.10) / 0.20)
        rad = 2.4 + 11.5 * taper
        out.append((x, y, rad, ramp(k), k))
    return out


def arms():
    """(x1, y1, x2, y2, terminal radius, gradient t) for the three E arms."""
    return [
        (CX - 18, CY - 74, CX + 118, CY - 74, 21, 0.06),
        (CX - 10, CY + 2, CX + 108, CY + 2, 22, 0.46),
        (CX - 4, CY + 76, CX + 128, CY + 76, 25, 0.92),
    ]


def swarm(seed=7):
    """Background population converging on the mark: (x, y, r, dx, dy, delay)."""
    rng = random.Random(seed)
    pts = []
    for _ in range(46):
        x = rng.uniform(40, W - 40)
        y = rng.uniform(24, H - 24)
        # drift a short way toward the optimum sitting inside the mark
        vx, vy = (CX + 40 - x) * rng.uniform(0.05, 0.16), (CY - y) * rng.uniform(0.05, 0.16)
        pts.append((x, y, rng.uniform(1.0, 2.6), vx, vy, rng.uniform(0, 9)))
    return pts


def build(dark=True):
    bg = "#05060A" if dark else "#FFFFFF"
    ink = "#F2F4F8" if dark else "#0B0D12"
    muted = "#8A93A6" if dark else "#5A6274"
    rule = "#1C2130" if dark else "#E3E7EF"
    glow_op = 0.95 if dark else 1.0
    halo_op = 0.55 if dark else 0.14
    swarm_op = 0.42 if dark else 0.34
    blur = 13 if dark else 3

    p = []
    a = p.append
    a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
      f'role="img" aria-label="Evo-Cucei — Evolutionary Computation and Artificial Intelligence '
      f'Research Group, CUCEI, Universidad de Guadalajara">')

    # ---- defs -------------------------------------------------------------
    a("<defs>")
    stops = "".join(f'<stop offset="{t}" stop-color="{c}"/>' for t, c in STOPS)
    a(f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient>')
    a(f'<linearGradient id="gv" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>')
    a('<linearGradient id="rule" x1="0" y1="0" x2="1" y2="0">'
      f'<stop offset="0" stop-color="{ramp(0.15)}" stop-opacity="0.9"/>'
      f'<stop offset="0.45" stop-color="{ramp(0.8)}" stop-opacity="0.45"/>'
      f'<stop offset="1" stop-color="{rule}" stop-opacity="0"/></linearGradient>')
    a('<radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">'
      f'<stop offset="0" stop-color="{ramp(0.45)}" stop-opacity="{halo_op}"/>'
      f'<stop offset="1" stop-color="{ramp(0.45)}" stop-opacity="0"/></radialGradient>')
    a(f'<filter id="glow" x="-70%" y="-70%" width="240%" height="240%">'
      f'<feGaussianBlur stdDeviation="{blur}" result="b"/>'
      f'<feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    a('<filter id="soft" x="-60%" y="-60%" width="220%" height="220%">'
      '<feGaussianBlur stdDeviation="3.5" result="b"/>'
      '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')

    # Animation degrades to a good-looking static frame if it is ever stripped.
    a("<style>"
      "@keyframes pulse{0%,100%{opacity:.55;transform:scale(.88)}50%{opacity:1;transform:scale(1.12)}}"
      "@keyframes breathe{0%,100%{opacity:.75}50%{opacity:1}}"
      "@keyframes converge{0%{transform:translate(0,0);opacity:0}"
      "12%{opacity:1}88%{opacity:.55}100%{transform:translate(var(--dx),var(--dy));opacity:0}}"
      ".n{transform-box:fill-box;transform-origin:center;animation:pulse 3.6s ease-in-out infinite}"
      ".t{animation:breathe 4.2s ease-in-out infinite}"
      ".s{animation:converge 11s ease-in-out infinite}"
      "@media (prefers-reduced-motion:reduce){.n,.t,.s{animation:none}.s{opacity:.5}}"
      "</style>")
    a("</defs>")

    # ---- background -------------------------------------------------------
    a(f'<rect width="{W}" height="{H}" fill="{bg}"/>')
    a(f'<ellipse cx="{CX + 30}" cy="{CY}" rx="330" ry="230" fill="url(#halo)"/>')

    a(f'<g opacity="{swarm_op}">')
    for x, y, r, dx, dy, d in swarm():
        a(f'<circle class="s" cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{ramp((x / W))}" '
          f'style="--dx:{dx:.1f}px;--dy:{dy:.1f}px;animation-delay:{d:.2f}s"/>')
    a("</g>")

    # ---- mark -------------------------------------------------------------
    a(f'<g filter="url(#glow)" opacity="{glow_op}">')
    for x1, y1, x2, y2, tr, t in arms():
        a(f'<path d="M{x1:.1f} {y1:.1f} H{x2:.1f}" stroke="{ramp(t)}" stroke-width="9" '
          f'stroke-linecap="round" fill="none"/>')
        a(f'<circle class="n" cx="{x2:.1f}" cy="{y2:.1f}" r="{tr}" fill="{ramp(t)}" '
          f'style="animation-delay:{t * 1.8:.2f}s"/>')
        a(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="6" fill="{ramp(t)}" opacity="0.85"/>')
    for x, y, r, c, k in ring():
        a(f'<circle class="n" cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}" '
          f'style="animation-delay:{k * 2.6:.2f}s"/>')
    a("</g>")

    # ---- type -------------------------------------------------------------
    fam = "'Helvetica Neue',Helvetica,Arial,'Liberation Sans',sans-serif"
    tx = 424
    a(f'<g font-family="{fam}">')
    a(f'<text x="{tx}" y="112" fill="{muted}" font-size="16" font-weight="700" '
      f'letter-spacing="5.5">UNIVERSIDAD DE GUADALAJARA · CUCEI</text>')
    soft = ' filter="url(#soft)"' if dark else ""
    a(f'<text class="t" x="{tx}" y="206" fill="url(#g)" font-size="94" font-weight="700" '
      f'letter-spacing="-1"{soft}>EVO-CUCEI</text>')
    a(f'<rect x="{tx}" y="232" width="{W - tx - 90}" height="2.5" fill="url(#rule)"/>')
    a(f'<text x="{tx}" y="276" fill="{ink}" font-size="25" font-weight="500">'
      f'Evolutionary Computation &amp; Artificial Intelligence Research Group</text>')
    a(f'<text x="{tx}" y="308" fill="{muted}" font-size="17" font-weight="400" letter-spacing="0.4">'
      f'Metaheuristics · Deep Learning · LLMs · Explainability · Image Processing '
      f'· Computer Vision</text>')
    a("</g>")

    a("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    out = Path(__file__).parent
    for name, dark in (("banner-dark.svg", True), ("banner-light.svg", False)):
        (out / name).write_text(build(dark), encoding="utf-8")
        print("wrote", out / name)
