"""SVG figures for the 2028 수능 대비 통합과학 모의고사.

Every figure is generated as an inline <svg> string. One viewBox unit is drawn
as one CSS pixel so that label sizes stay consistent across figures.
Arrowheads use the shared marker #arr defined once in the page (see DEFS).
"""
import math
import random

SQ3 = math.sqrt(3)

DEFS = (
    '<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
    '<defs>'
    '<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
    'markerHeight="7" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
    '<path d="M0,1 L10,5 L0,9 z" fill="#000"/></marker>'
    '<marker id="arrs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" '
    'markerHeight="5" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
    '<path d="M0,1 L10,5 L0,9 z" fill="#000"/></marker>'
    '<pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" '
    'patternTransform="rotate(45)"><rect width="4" height="4" fill="#fff"/>'
    '<line x1="0" y1="0" x2="0" y2="4" stroke="#777" stroke-width="1"/></pattern>'
    '</defs></svg>'
)


FIG_SCALE = 1.12


def svg(w, h, body, width=None, cls="fig"):
    width = round((width or w) * FIG_SCALE, 1)
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{width}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def T(x, y, s, size=None, anchor="middle", weight=None, extra=""):
    fs = f' font-size="{size}"' if size else ""
    fw = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}"{fs}{fw}{extra}>{s}</text>'


def L(x1, y1, x2, y2, sw=1.0, dash=None, arrow=None, color="#000"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = f' marker-end="url(#{arrow})"' if arrow else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{sw}"{d}{m}/>')


def P(points, sw=1.0, dash=None, fill="none", close=False, color="#000", extra=""):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    tag = "polygon" if close else "polyline"
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<{tag} points="{pts}" fill="{fill}" stroke="{color}" '
            f'stroke-width="{sw}"{d}{extra}/>')


def C(x, y, r, fill="#000", sw=0.9, stroke="#000"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def R(x, y, w, h, fill="none", sw=1.0, rx=0, stroke="#000", dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')


def var(sym, sub=None, size=None):
    """Italic variable with an optional subscript, for use inside <text>."""
    s = f'<tspan font-style="italic" font-family="Noto Serif CJK KR, serif">{sym}</tspan>'
    if sub is not None:
        fs = size * 0.72 if size else 7.5
        s += f'<tspan font-size="{fs:.1f}" dy="2.6">{sub}</tspan><tspan dy="-2.6"> </tspan>'
    return s


def axes(ox, oy, xend, ytop, sw=1.0):
    return L(ox, oy, xend, oy, sw, arrow="arr") + L(ox, oy, ox, ytop, sw, arrow="arr")


def scatter(cx, cy, rad, n, mind, seed, rdot=3.2):
    rnd = random.Random(seed)
    pts = []
    tries = 0
    while len(pts) < n and tries < 20000:
        tries += 1
        a = rnd.uniform(0, 2 * math.pi)
        r = rad * math.sqrt(rnd.uniform(0, 1))
        p = (cx + r * math.cos(a), cy + r * math.sin(a))
        if all(math.dist(p, q) >= mind for q in pts):
            pts.append(p)
    return pts


# ---------------------------------------------------------------- 2. 원소 기원
def fig_universe():
    b = []
    b.append(R(8, 6, 150, 118, sw=0.9))
    protons = [(24, 22), (62, 20), (106, 26), (138, 18), (22, 60), (48, 44),
               (120, 60), (138, 96), (28, 102), (60, 100), (98, 108), (48, 78)]
    for x, y in protons:
        b.append(C(x, y, 4.2))
    hx, hy = 86, 66
    b.append(f'<circle cx="{hx}" cy="{hy}" r="12.5" fill="none" stroke="#000" stroke-width="0.7" stroke-dasharray="2 2"/>')
    for dx, dy, f in [(-4.2, -4.2, "#000"), (4.2, -4.2, "#fff"), (-4.2, 4.2, "#fff"), (4.2, 4.2, "#000")]:
        b.append(C(hx + dx, hy + dy, 4.2, fill=f))
    b.append(C(36, 140, 4.2) + T(44, 144, "양성자", anchor="start"))
    b.append(C(98, 140, 4.2, fill="#fff") + T(106, 144, "중성자", anchor="start"))
    b.append(T(83, 162, "(가)"))
    # (나) onion structure
    cx, cy = 252, 68
    radii = [62, 50, 39, 29, 19, 9]
    labels = ["H", "He", "C", "O", "Si", "Fe"]
    fills = ["#ffffff", "#f1f1f1", "#e2e2e2", "#d2d2d2", "#c0c0c0", "#a8a8a8"]
    for r, f in zip(radii, fills):
        b.append(C(cx, cy, r, fill=f, sw=0.9))
    for i, lab in enumerate(labels):
        if i < len(radii) - 1:
            y = cy - (radii[i] + radii[i + 1]) / 2 + 3.5
        else:
            y = cy + 3.5
        b.append(T(cx, y, lab, size=9.5, extra=' font-family="Noto Serif CJK KR, serif"'))
    b.append(T(cx, 145, "(중심 쪽으로 갈수록 무거운 원소)", size=8.5))
    b.append(T(cx, 162, "(나)"))
    return svg(330, 168, "".join(b))


# ---------------------------------------------------------------- 5. 규산염·단백질
def _tetra(cx, cy, s, up=True):
    rr = s / SQ3
    pts = []
    for k in range(3):
        ang = math.radians((-90 if up else 90) + 120 * k)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    return pts


def fig_silicate_protein():
    b = []
    # (가) isolated tetrahedra
    for (x, y, up) in [(28, 32, True), (82, 28, False), (30, 90, False), (84, 88, True)]:
        pts = _tetra(x, y, 25, up)
        b.append(P(pts, sw=0.9, close=True))
        for p in pts:
            b.append(C(p[0], p[1], 3.7, fill="#fff", sw=0.9))
        b.append(C(x, y, 1.9))
    for (x, y) in [(56, 60), (8, 60), (104, 58), (57, 112), (56, 8)]:
        b.append(C(x, y, 4.3, fill="#8c8c8c", sw=0.6))
    # (나) sheet structure (kagome net of corner-sharing tetrahedra)
    s = 14.0
    bx0, by0, bx1, by1 = 118, 5, 214, 116
    ox, oy = 112.0, 12.0
    tris = []
    for i in range(-4, 8):
        for j in range(-2, 8):
            rx_ = ox + i * 2 * s + j * s
            ry_ = oy + j * s * SQ3
            A = (rx_, ry_)
            B = (rx_ + s, ry_)
            Cc = (rx_ + s / 2, ry_ + s * SQ3 / 2)
            A2 = (rx_ + 2 * s, ry_)
            C2 = (rx_ + 1.5 * s, ry_ - s * SQ3 / 2)
            tris.append((A, B, Cc))
            tris.append((B, A2, C2))
    keep = [t for t in tris if all(bx0 <= p[0] <= bx1 and by0 <= p[1] <= by1 for p in t)]
    sites = {}
    for t in keep:
        b.append(P(t, sw=0.9, close=True))
        cxx = sum(p[0] for p in t) / 3
        cyy = sum(p[1] for p in t) / 3
        b.append(C(cxx, cyy, 1.9))
        for p in t:
            sites[(round(p[0], 1), round(p[1], 1))] = p
    for p in sites.values():
        b.append(C(p[0], p[1], 3.5, fill="#fff", sw=0.9))
    # (다) protein: chain of amino acids
    path = [(232, 22), (246, 15), (261, 21), (276, 15), (291, 21), (303, 33), (296, 47),
            (281, 52), (266, 46), (251, 52), (237, 59), (231, 74), (241, 87), (256, 92),
            (271, 86), (286, 92), (301, 99)]
    b.append(P(path, sw=1.3))
    shades = ["#fff", "#9a9a9a", "#333", "#fff", "#cfcfcf", "#666", "#fff", "#333", "#9a9a9a",
              "#cfcfcf", "#fff", "#666", "#333", "#fff", "#9a9a9a", "#cfcfcf", "#666"]
    for (x, y), f in zip(path, shades):
        b.append(C(x, y, 5.6, fill=f, sw=0.9))
    b.append(L(246, 15, 252, 4, sw=0.6) + T(254, 7, "단위체", size=8.5, anchor="start"))
    b.append(L(296, 47, 314, 60, sw=0.6) + T(315, 70, "결합", size=8.5, anchor="end"))
    for x, lab in [(57, "(가)"), (166, "(나)"), (268, "(다)")]:
        b.append(T(x, 132, lab))
    b.append(C(52, 148, 3.6, fill="#fff") + T(59, 151.5, "산소", size=9, anchor="start"))
    b.append(C(96, 148, 1.9) + T(101, 151.5, "규소", size=9, anchor="start"))
    b.append(C(140, 148, 4.3, fill="#8c8c8c", sw=0.6) + T(148, 151.5, "금속 양이온(Fe²⁺, Mg²⁺ 등)", size=9, anchor="start"))
    return svg(330, 158, "".join(b))


# ---------------------------------------------------------------- 6. 초전도체
def fig_superconductor():
    b = []
    ox, oy = 34, 118
    b.append(axes(ox, oy, 208, 16))
    b.append(T(ox - 2, 12, "전기 저항", size=9, anchor="start"))
    b.append(T(206, 132, "온도", size=9, anchor="end"))
    b.append(T(ox - 6, oy + 4, "0", size=9, anchor="end"))
    tc = 110
    # X: superconductor
    b.append(P([(198, 36), (tc, 66), (tc, oy - 0.8), (ox + 1, oy - 0.8)], sw=1.8))
    # copper
    b.append(P([(198, 60), (90, 96), (60, 102), (ox + 1, 103)], sw=1.2, dash="4 2"))
    b.append(T(200, 33, "X", size=10, anchor="start", extra=' font-family="Noto Serif CJK KR, serif"'))
    b.append(T(200, 62, "구리", size=9, anchor="start"))
    for x, lab in [(78, "1"), (162, "2")]:
        b.append(L(x, oy, x, 26, sw=0.7, dash="2 2"))
        b.append(T(x, oy + 13, var("T", lab, 10), size=10))
    b.append(T(120, 150, "(가)"))
    # (나): magnet floating over X
    cx = 274
    b.append(f'<path d="M{cx-44},104 L{cx-44},113 A44,9 0 0 0 {cx+44},113 L{cx+44},104" fill="#bdbdbd" stroke="#000" stroke-width="0.9"/>')
    b.append(f'<ellipse cx="{cx}" cy="104" rx="44" ry="9" fill="#e4e4e4" stroke="#000" stroke-width="0.9"/>')
    b.append(T(cx, 107.5, "X", size=10, extra=' font-family="Noto Serif CJK KR, serif"'))
    b.append(f'<path d="M{cx-14},62 l8,-6 h28 l-8,6 z" fill="#9a9a9a" stroke="#000" stroke-width="0.8"/>')
    b.append(f'<path d="M{cx+14},62 l8,-6 v16 l-8,6 z" fill="#6f6f6f" stroke="#000" stroke-width="0.8"/>')
    b.append(R(cx - 14, 62, 28, 16, fill="#7d7d7d", sw=0.8))
    b.append(T(cx + 32, 60, "자석", size=9, anchor="start"))
    b.append(L(cx - 5, 84, cx - 5, 92, sw=0.6, dash="1.5 1.5") + L(cx + 5, 84, cx + 5, 92, sw=0.6, dash="1.5 1.5"))
    b.append(T(cx, 150, "(나)"))
    return svg(330, 156, "".join(b))


# ---------------------------------------------------------------- 7. 물의 순환
def fig_water_cycle():
    b = []
    b.append(R(10, 8, 310, 30, fill="#f2f2f2", sw=1))
    b.append(T(165, 27.5, "기권", size=10.5, weight="bold"))
    b.append(R(10, 128, 130, 34, fill="#e9e9e9", sw=1))
    b.append(T(75, 149, "육지(지권)", size=10))
    b.append(R(190, 128, 130, 34, fill="#dde8f2", sw=1))
    b.append(T(255, 149, "해양(수권)", size=10))
    arrows = [(40, 126, 40, 40, "증발산", "71"), (106, 40, 106, 126, "강수", "107"),
              (222, 40, 222, 126, "강수", "398"), (288, 126, 288, 40, "증발", "434")]
    for x1, y1, x2, y2, l1, l2 in arrows:
        b.append(L(x1, y1, x2, y2, sw=1.3, arrow="arr"))
        b.append(T(x1 + 6, 80, l1, size=9.5, anchor="start"))
        b.append(T(x1 + 6, 94, l2, size=9.5, anchor="start"))
    b.append(L(142, 145, 188, 145, sw=1.3, arrow="arr"))
    b.append(T(165, 136, "유출", size=9.5))
    b.append(T(165, 158, "㉠", size=10))
    b.append(T(320, 176, "(단위: 10³ km³/년)", size=9, anchor="end"))
    return svg(330, 180, "".join(b))


# ---------------------------------------------------------------- 8. 섭입대
def fig_subduction():
    b = []
    X = lambda d: 52 + d * 0.315
    Y = lambda z: 36 + z * 0.215
    xt = X(200)

    def slab_top(d):
        return (d - 200) * 0.92

    # sea water
    b.append(R(X(0), 27, xt - X(0), 9, fill="#dce9f5", sw=0, stroke="none"))
    # plate A (oceanic)
    top = [(X(0), Y(0)), (xt, Y(0))]
    for d in range(220, 821, 40):
        top.append((X(d), Y(slab_top(d))))
    thick = 95
    bottom = [(X(d), Y(slab_top(d) + thick)) for d in range(820, 239, -40)]
    bottom += [(X(205), Y(thick)), (X(0), Y(thick))]
    b.append(P(top + bottom, sw=1, fill="#d6d6d6", close=True))
    # plate B (continental)
    zb = 150
    dB = 200 + zb / 0.92
    polyB = [(xt, Y(0)), (xt + 5, 31), (X(820), 31), (X(820), Y(zb)), (X(dB), Y(zb))]
    for d in range(int(dB) // 40 * 40, 200, -40):
        if d < dB:
            polyB.append((X(d), Y(slab_top(d))))
    b.append(P(polyB, sw=1, fill="url(#hatch)", close=True))
    # volcano
    vx = X(430)
    b.append(P([(vx - 11, 31), (vx - 2, 18), (vx + 2, 18), (vx + 11, 31)], sw=0.9, fill="#8a8a8a", close=True))
    b.append(T(vx + 14, 22, "화산", size=9, anchor="start"))
    b.append(L(xt, 15, xt, 33, sw=0.7, arrow="arrs"))
    b.append(T(xt, 12, "해구", size=9))
    b.append(T(X(55), Y(55) + 4, "A", size=11, extra=' font-family="Noto Serif CJK KR, serif" font-style="italic"'))
    b.append(f'<rect x="{X(640)-9:.1f}" y="{Y(60)-11:.1f}" width="18" height="15" fill="#fff"/>')
    b.append(T(X(640), Y(60), "B", size=11, extra=' font-family="Noto Serif CJK KR, serif" font-style="italic"'))
    # earthquakes
    rnd = random.Random(8)
    for _ in range(14):
        d = rnd.uniform(200, 290)
        z = rnd.uniform(6, 55)
        b.append(C(X(d), Y(z), 1.7))
    for _ in range(40):
        d = rnd.uniform(285, 780)
        z = slab_top(d) + rnd.uniform(-4, 24)
        b.append(C(X(d), Y(z), 1.7))
    # depth axis
    ax = 34
    b.append(L(ax, Y(0), ax, Y(700), sw=0.9))
    for z in (0, 200, 400, 600):
        b.append(L(ax - 3, Y(z), ax, Y(z), sw=0.9))
        b.append(T(ax - 5, Y(z) + 3.5, str(z), size=8.5, anchor="end"))
    b.append(T(4, 24, "깊이(km)", size=8.5, anchor="start"))
    # scale bar & legend
    b.append(L(X(560), 196, X(760), 196, sw=1) + L(X(560), 193, X(560), 199) + L(X(760), 193, X(760), 199))
    b.append(T(X(660), 192, "200 km", size=8.5))
    b.append(C(72, 193, 1.9) + T(78, 196.5, "진원", size=9, anchor="start"))
    return svg(330, 202, "".join(b))


# ---------------------------------------------------------------- 9. 수평으로 던진 물체
def fig_projectile():
    b = []
    g_y = 168
    k = 3.0
    x0 = 98
    b.append(R(62, g_y - 45 * k, 32, 45 * k, fill="#eeeeee", sw=1))
    for yy in range(int(g_y - 45 * k) + 10, g_y - 5, 14):
        b.append(R(68, yy, 8, 6, fill="#fff", sw=0.5) + R(80, yy, 8, 6, fill="#fff", sw=0.5))
    b.append(L(40, g_y, 300, g_y, sw=1.2))
    for xx in range(44, 300, 8):
        b.append(L(xx, g_y, xx - 5, g_y + 5, sw=0.5))
    ya = g_y - 45 * k
    yb = g_y - 20 * k
    pa = [(x0 + k * 10 * t, ya + k * 5 * t * t) for t in [i / 40 * 3 for i in range(41)]]
    pb = [(x0 + k * 15 * t, yb + k * 5 * t * t) for t in [i / 40 * 2 for i in range(41)]]
    b.append(P(pa, sw=0.9, dash="3 2.5") + P(pb, sw=0.9, dash="3 2.5"))
    b.append(R(94, yb + 4, 10, 2.5, fill="#000", sw=0))
    for (yy, lab) in [(ya, "A"), (yb, "B")]:
        b.append(C(x0, yy, 4.2, fill="#fff", sw=1.1))
        b.append(L(x0 + 6, yy, x0 + 24, yy, sw=1, arrow="arrs"))
        b.append(T(x0, yy - 8, lab, size=10.5, extra=' font-family="Noto Serif CJK KR, serif" font-style="italic"'))
    xp = x0 + 30 * k
    b.append(C(xp, g_y, 2))
    b.append(T(xp + 6, g_y - 5, "P", size=10.5, anchor="start", extra=' font-family="Noto Serif CJK KR, serif" font-style="italic"'))
    # dimensions
    for xx, ytop, lab in [(30, ya, "45 m"), (50, yb, "20 m")]:
        b.append(L(xx, ytop, xx, g_y, sw=0.7, arrow="arrs") + L(xx, g_y, xx, ytop, sw=0.7, arrow="arrs"))
        b.append(L(xx - 4, ytop, xx + 4, ytop, sw=0.6))
        ym = (ytop + g_y) / 2
        b.append(f'<text x="{xx-4:.1f}" y="{ym:.1f}" text-anchor="middle" font-size="9" transform="rotate(-90 {xx-4:.1f} {ym:.1f})">{lab}</text>')
    b.append(L(x0, g_y + 10, xp, g_y + 10, sw=0.7, arrow="arrs") + L(xp, g_y + 10, x0, g_y + 10, sw=0.7, arrow="arrs"))
    b.append(L(x0, g_y + 6, x0, g_y + 14, sw=0.6) + L(xp, g_y + 6, xp, g_y + 14, sw=0.6))
    b.append(T((x0 + xp) / 2, g_y + 22, "30 m", size=9))
    b.append(T(296, g_y - 6, "지면", size=9, anchor="end"))
    return svg(310, 196, "".join(b))


# ---------------------------------------------------------------- 10. 충격량
def _ft_panel(dx, tmax_lab, tmid_lab, fmax_lab, fmid_lab, name):
    b = []
    ox, oy = dx + 30, 100
    b.append(axes(ox, oy, dx + 138, 16))
    b.append(T(ox - 3, 11, "힘(N)", size=8.5, anchor="start"))
    b.append(T(dx + 141, oy + 3.5, "시간(s)", size=8.5, anchor="start"))
    peak = (ox + 45, oy - 62)
    end = (ox + 90, oy)
    b.append(P([(ox, oy), peak, end], sw=1.6))
    b.append(L(peak[0], peak[1], ox, peak[1], sw=0.6, dash="2 2") + L(peak[0], peak[1], peak[0], oy, sw=0.6, dash="2 2"))
    b.append(L(ox, oy - 31, ox + 3, oy - 31, sw=0.8))
    b.append(T(ox - 4, oy + 4, "0", size=8.5, anchor="end"))
    b.append(T(ox - 4, oy - 28, fmid_lab, size=8.5, anchor="end"))
    b.append(T(ox - 4, peak[1] + 3, fmax_lab, size=8.5, anchor="end"))
    b.append(T(peak[0], oy + 12, tmid_lab, size=8.5))
    b.append(T(end[0], oy + 12, tmax_lab, size=8.5))
    b.append(T(dx + 84, 132, name, size=9.5))
    return "".join(b)


def fig_impulse():
    body = (_ft_panel(0, "0.01", "0.005", "40", "20", "A(단단한 바닥)") +
            _ft_panel(172, "0.1", "0.05", "4", "2", "B(방석)"))
    return svg(345, 138, body)


# ---------------------------------------------------------------- 11. 삼투
def fig_osmosis():
    b = []
    ox, oy = 44, 128
    b.append(axes(ox, oy, 272, 12))
    b.append(T(ox - 4, 9, "세포 부피(상댓값)", size=8.5, anchor="start"))
    b.append(T(272, oy + 15, "시간", size=8.5, anchor="end"))
    y1 = 78
    b.append(T(ox - 5, y1 + 3.5, "1", size=8.5, anchor="end"))
    b.append(T(ox - 5, oy + 4, "0", size=8.5, anchor="end"))
    xs = [ox + i * 2 for i in range(0, 111)]
    c1 = [(x, y1 - 36 * (1 - math.exp(-(x - ox) / 55))) for x in xs]
    c2 = [(x, y1) for x in xs]
    c3 = [(x, y1 + 30 * (1 - math.exp(-(x - ox) / 55))) for x in xs]
    b.append(P(c1, sw=1.4) + P(c2, sw=1.4, dash="5 2.5") + P(c3, sw=1.4, dash="1.5 2"))
    end = xs[-1]
    b.append(T(end - 2, c1[-1][1] - 6, "Ⅰ", size=10))
    b.append(T(end - 2, y1 - 6, "Ⅱ", size=10))
    b.append(T(end - 2, c3[-1][1] + 13, "Ⅲ", size=10))
    xt = ox + 62
    b.append(L(xt, oy, xt, 26, sw=0.6, dash="2 2"))
    b.append(T(xt, oy + 13, var("t", "1", 10), size=10))
    return svg(290, 146, "".join(b))


# ---------------------------------------------------------------- 12. 효소
def fig_enzyme():
    b = []
    ox, oy = 28, 112
    b.append(axes(ox, oy, 158, 12))
    b.append(T(ox - 3, 9, "에너지", size=8.5, anchor="start"))
    b.append(T(158, oy + 14, "반응 경로", size=8.5, anchor="end"))
    b.append(f'<path d="M{ox},60 L52,60 C70,60 76,20 92,20 C108,20 112,90 130,90 L154,90" fill="none" stroke="#000" stroke-width="1.5"/>')
    b.append(f'<path d="M{ox},60 L52,60 C70,60 78,46 92,46 C106,46 112,90 130,90 L154,90" fill="none" stroke="#000" stroke-width="1.3" stroke-dasharray="4 2.5"/>')
    b.append(T(92, 15, "Ⅰ", size=10))
    b.append(T(92, 41, "Ⅱ", size=10))
    b.append(T(40, 54, "반응물", size=8.5))
    b.append(T(140, 102, "생성물", size=8.5))
    b.append(T(93, 132, "(가)"))
    ox2 = 190
    b.append(axes(ox2, oy, 322, 12))
    b.append(T(ox2 - 3, 9, "생성물의 양", size=8.5, anchor="start"))
    b.append(T(322, oy + 14, "시간", size=8.5, anchor="end"))
    xs = [ox2 + i * 2 for i in range(0, 63)]
    fast = [(x, oy - 78 * (1 - math.exp(-(x - ox2) / 20))) for x in xs]
    slow = [(x, oy - 78 * (1 - math.exp(-(x - ox2) / 95))) for x in xs]
    b.append(P(fast, sw=1.3, dash="4 2.5") + P(slow, sw=1.5))
    b.append(T(xs[-1] - 4, fast[-1][1] - 6, "Ⅱ", size=10))
    b.append(T(xs[-1] - 4, slow[-1][1] - 6, "Ⅰ", size=10))
    xt = ox2 + 20
    b.append(L(xt, oy, xt, 26, sw=0.6, dash="2 2"))
    b.append(T(xt, oy + 13, var("t", "1", 10), size=10))
    b.append(T(ox2 - 5, oy + 4, "0", size=8.5, anchor="end"))
    b.append(T(256, 132, "(나)"))
    return svg(330, 138, "".join(b))


# ---------------------------------------------------------------- 13. DNA 가닥
def fig_dna():
    s1 = ["A", "T", "G", "C", "C", "㉠", "A", "A", "A", "T", "G", "A"]
    s2 = ["T", "A", "C", "G", "G", "G", "T", "㉡", "T", "A", "C", "T"]
    b = []
    x0, w, gap = 52, 20, 3
    for row, (seq, y, lab) in enumerate([(s1, 8, "가닥 Ⅰ"), (s2, 44, "가닥 Ⅱ")]):
        b.append(T(24, y + 15, lab, size=9.5))
        yl = y if row == 0 else y + 20
        b.append(L(x0 - 4, yl, x0 + 12 * (w + gap) - gap + 4, yl, sw=1.8))
        for i, base in enumerate(seq):
            x = x0 + i * (w + gap)
            b.append(R(x, y, w, 20, fill="#fff", sw=0.9))
            b.append(T(x + w / 2, y + 14.5, base, size=10.5 if len(base) == 1 else 10,
                       extra=' font-family="Noto Sans CJK KR, sans-serif"'))
    for i in range(12):
        x = x0 + i * (w + gap) + w / 2
        b.append(L(x, 29, x, 43, sw=0.7, dash="1.6 1.6"))
    return svg(330, 70, "".join(b))


# ---------------------------------------------------------------- 14. 대멸종
def fig_extinction():
    b = []
    X = lambda t: 44 + (5.41 - t) / 5.41 * 272
    Y = lambda n: 150 - n * 0.13
    data = [(5.41, 120), (5.2, 160), (4.9, 300), (4.6, 470), (4.46, 500), (4.43, 330),
            (4.2, 370), (3.95, 410), (3.75, 400), (3.72, 300), (3.5, 320), (3.2, 360),
            (2.9, 380), (2.6, 390), (2.53, 380), (2.50, 130), (2.4, 190), (2.2, 280),
            (2.03, 310), (2.00, 220), (1.8, 320), (1.5, 410), (1.2, 500), (0.9, 590),
            (0.67, 640), (0.65, 500), (0.5, 610), (0.3, 750), (0.0, 900)]
    b.append(L(44, 150, 322, 150, sw=1, arrow="arr") + L(44, 150, 44, 20, sw=1, arrow="arr"))
    for n in (300, 600, 900):
        b.append(L(44, Y(n), 47, Y(n), sw=0.9) + T(40, Y(n) + 3.5, str(n), size=8.5, anchor="end"))
    b.append(T(40, 154, "0", size=8.5, anchor="end"))
    for t in (5, 4, 3, 2, 1, 0):
        b.append(L(X(t), 150, X(t), 147, sw=0.9) + T(X(t), 162, str(t), size=8.5))
    b.append(T(322, 175, "(억 년 전)", size=8.5, anchor="end"))
    b.append(T(8, 14, "과의 수", size=8.5, anchor="start"))
    for tb in (2.52, 0.66):
        b.append(L(X(tb), 150, X(tb), 26, sw=0.7, dash="3 2"))
    b.append(T((X(5.41) + X(2.52)) / 2, 34, "고생대", size=9))
    b.append(T((X(2.52) + X(0.66)) / 2, 34, "중생대", size=9))
    b.append(T((X(0.66) + X(0)) / 2, 34, "신생대", size=9))
    b.append(P([(X(t), Y(n)) for t, n in data], sw=1.5))
    marks = [("A", 4.445, 500), ("B", 3.735, 400), ("C", 2.515, 390), ("D", 2.015, 310), ("E", 0.66, 640)]
    for lab, t, n in marks:
        b.append(T(X(t), Y(n) - 7, lab, size=10, weight="bold", extra=' font-family="Noto Serif CJK KR, serif"'))
    return svg(330, 180, "".join(b))


# ---------------------------------------------------------------- 15. 항생제 내성
def fig_antibiotic():
    b = []
    dishes = [(55, 50, 22, 3, 11), (165, 50, 2, 3, 12), (275, 50, 3, 19, 13)]
    for cx, cy, nw, nb, seed in dishes:
        b.append(C(cx, cy, 40, fill="#f7f7f7", sw=1.1) + C(cx, cy, 36, fill="none", sw=0.5))
        pts = scatter(cx, cy, 30, nw + nb, 9.5, seed)
        rnd = random.Random(seed + 100)
        flags = [True] * nb + [False] * nw
        rnd.shuffle(flags)
        for p, res in zip(pts, flags):
            b.append(C(p[0], p[1], 3.3, fill="#000" if res else "#fff", sw=0.9))
    for x1, l1, l2 in [(98, "항생제", "처리"), (208, "증식", "")]:
        b.append(L(x1, 50, x1 + 24, 50, sw=1.2, arrow="arr"))
        b.append(T(x1 + 12, 40 if l2 else 44, l1, size=8.5))
        if l2:
            b.append(T(x1 + 12, 66, l2, size=8.5))
    for x, lab in [(55, "(가)"), (165, "(나)"), (275, "(다)")]:
        b.append(T(x, 106, lab))
    b.append(C(40, 121, 3.3, fill="#fff") + T(47, 124.5, "항생제 내성이 없는 세균", size=9, anchor="start"))
    b.append(C(186, 121, 3.3) + T(193, 124.5, "항생제 내성이 있는 세균", size=9, anchor="start"))
    return svg(330, 130, "".join(b))


# ---------------------------------------------------------------- 19. 생태 피라미드
def fig_pyramid():
    b = []
    levels = [("생산자", 220, "1000"), ("1차 소비자", 150, "100"), ("2차 소비자", 92, "15"), ("3차 소비자", 44, "3")]
    cx = 176
    y = 104
    fills = ["#e8e8e8", "#d8d8d8", "#c8c8c8", "#b8b8b8"]
    for (name, w, val), f in zip(levels, fills):
        b.append(R(cx - w / 2, y, w, 22, fill=f, sw=1))
        b.append(T(cx, y + 15.5, val, size=10))
        b.append(T(cx - w / 2 - 6, y + 15.5, name, size=9.5, anchor="end"))
        y -= 22
    b.append(T(318, 14, "(상댓값)", size=8.5, anchor="end"))
    return svg(330, 132, "".join(b))


# ---------------------------------------------------------------- 20. 이산화 탄소·기온
def fig_climate():
    b = []
    X = lambda yr: 46 + (yr - 1960) * 4.05
    Yc = lambda c: 146 - (c - 310) * 1.0
    Yt = lambda a: 146 - (a + 0.2) / 1.4 * 110
    co2 = [(1960, 316.9), (1965, 320.0), (1970, 325.7), (1975, 331.1), (1980, 338.8), (1985, 346.4),
           (1990, 354.4), (1995, 360.8), (2000, 369.7), (2005, 379.8), (2010, 389.9), (2015, 401.0), (2020, 414.2)]
    tmp = [(1960, -0.03), (1965, -0.10), (1970, 0.03), (1975, -0.01), (1980, 0.26), (1985, 0.12),
           (1990, 0.45), (1995, 0.45), (2000, 0.40), (2005, 0.67), (2010, 0.72), (2015, 0.90), (2020, 1.01)]
    x1 = X(2020) + 6
    b.append(L(46, 146, x1, 146, sw=1) + L(46, 146, 46, 26, sw=1) + L(x1, 146, x1, 26, sw=1))
    for c in (320, 360, 400):
        b.append(L(46, Yc(c), 49, Yc(c), sw=0.9) + T(42, Yc(c) + 3.5, str(c), size=8.5, anchor="end"))
    for a, lab in ((0, "0"), (0.5, "0.5"), (1.0, "1.0")):
        b.append(L(x1 - 3, Yt(a), x1, Yt(a), sw=0.9) + T(x1 + 4, Yt(a) + 3.5, lab, size=8.5, anchor="start"))
    for yr in (1960, 1980, 2000, 2020):
        b.append(L(X(yr), 146, X(yr), 143, sw=0.9) + T(X(yr), 158, str(yr), size=8.5))
    b.append(T(x1, 172, "(년)", size=8.5, anchor="end"))
    b.append(T(6, 18, 'CO<tspan font-size="6.5" dy="2">2</tspan><tspan dy="-2"> 농도(ppm)</tspan>', size=8.5, anchor="start"))
    b.append(T(326, 18, "기온 편차(℃)", size=8.5, anchor="end"))
    b.append(P([(X(y), Yc(c)) for y, c in co2], sw=1.6))
    b.append(P([(X(y), Yt(a)) for y, a in tmp], sw=1.1, dash="3.5 2"))
    for y, a in tmp:
        b.append(C(X(y), Yt(a), 1.8, fill="#fff", sw=0.8))
    b.append(L(60, 36, 80, 36, sw=1.6) + T(84, 39.5, "이산화 탄소 농도", size=8.5, anchor="start"))
    b.append(L(60, 50, 80, 50, sw=1.1, dash="3.5 2") + C(70, 50, 1.8, fill="#fff", sw=0.8) + T(84, 53.5, "기온 편차", size=8.5, anchor="start"))
    return svg(330, 176, "".join(b))


# ---------------------------------------------------------------- 21. 엘니뇨
def _pacific(dx, yw, ye, xc, lab):
    b = []
    left, right, surf, bot = dx + 14, dx + 141, 50, 116
    b.append(R(left, surf, right - left, bot - surf, fill="#eef4fa", sw=0, stroke="none"))
    b.append(P([(left, surf), (right, surf), (right, ye), (left, yw)], sw=0, fill="#c4c4c4", close=True, color="none"))
    b.append(L(left, yw, right, ye, sw=1.1))
    b.append(L(left, surf, right, surf, sw=1))
    b.append(P([(dx + 2, 44), (left, 46), (left, bot), (dx + 2, bot)], sw=0.9, fill="#7a7a7a", close=True))
    b.append(P([(right, 46), (dx + 153, 44), (dx + 153, bot), (right, bot)], sw=0.9, fill="#7a7a7a", close=True))
    b.append(R(left, surf, right - left, bot - surf, fill="none", sw=0.9))
    # rising air with cloud
    xc = dx + xc
    b.append(L(xc, 46, xc, 27, sw=1.3, arrow="arr"))
    cloud = (f'<path d="M{xc-15},22 a6,6 0 0 1 6,-7 a8,8 0 0 1 14,-3 a7,7 0 0 1 11,4 '
             f'a5,5 0 0 1 -1,6 z" fill="#fff" stroke="#000" stroke-width="0.9"/>')
    b.append(cloud)
    b.append(T(dx + 22, 130, "서태평양", size=8.5))
    b.append(T(dx + 133, 130, "동태평양", size=8.5))
    b.append(T(dx + 77, 147, lab))
    return "".join(b)


def fig_elnino():
    body = _pacific(0, 82, 73, 104, "(가)") + _pacific(172, 98, 58, 42, "(나)")
    body += R(54, 156, 14, 8, fill="#c4c4c4", sw=0.8) + T(72, 163, "따뜻한 해수층", size=8.5, anchor="start")
    body += L(190, 164, 190, 153, sw=1.1, arrow="arrs") + T(198, 163, "상승 기류", size=8.5, anchor="start")
    return svg(330, 170, body)


# ---------------------------------------------------------------- 22. 에너지 흐름
def fig_energy_flow():
    b = []
    b.append(T(24, 41, "화학 에너지", size=8.5))
    b.append(T(24, 55, "1000", size=9.5))
    boxes = [(64, "화력", "발전소", "열 600"), (150, "송전선", "", "열 40"), (236, "LED", "전등", "열 180")]
    for x, l1, l2, loss in boxes:
        b.append(R(x, 28, 58, 34, fill="#f0f0f0", sw=1))
        if l2:
            b.append(T(x + 29, 42, l1, size=9) + T(x + 29, 55, l2, size=9))
        else:
            b.append(T(x + 29, 49, l1, size=9))
        b.append(L(x + 29, 62, x + 29, 84, sw=1.2, arrow="arr"))
        b.append(T(x + 29, 97, loss, size=9))
    for x1, x2, l1, l2 in [(48, 63, "", ""), (122, 149, "전기", "400"), (208, 235, "전기", "360"), (294, 321, "빛", "180")]:
        b.append(L(x1, 45, x2, 45, sw=1.2, arrow="arr"))
        if l1:
            b.append(T((x1 + x2) / 2, 25, l1, size=8.5) + T((x1 + x2) / 2 + (2 if x1 > 290 else 0), 37, l2, size=9))
    b.append(T(338, 112, "(단위: kJ)", size=8.5, anchor="end"))
    return svg(340, 116, "".join(b))


# ---------------------------------------------------------------- 23. 전자기 유도·송전
def fig_power():
    b = []
    # (가) coil, galvanometer, magnet
    for i in range(8):
        x = 18 + i * 8
        b.append(f'<ellipse cx="{x}" cy="44" rx="4" ry="15" fill="none" stroke="#000" stroke-width="1"/>')
    b.append(P([(14, 44), (8, 44), (8, 92), (38, 92)], sw=1))
    b.append(P([(78, 44), (84, 44), (84, 92), (62, 92)], sw=1))
    b.append(C(50, 92, 11, fill="#fff", sw=1) + T(50, 96, "G", size=10))
    b.append(R(94, 36, 18, 16, fill="#bbb", sw=0.9) + R(112, 36, 18, 16, fill="#fff", sw=0.9))
    b.append(T(103, 48, "N", size=9.5) + T(121, 48, "S", size=9.5))
    b.append(L(126, 26, 100, 26, sw=1.1, arrow="arrs"))
    b.append(T(113, 20, "운동 방향", size=8))
    b.append(T(50, 22, "코일", size=8.5))
    b.append(T(64, 125, "(가)"))
    # (나) power station → transformer → line → home
    b.append(R(142, 46, 36, 24, fill="#f0f0f0", sw=1) + T(160, 62, "발전소", size=8.5))
    b.append(L(178, 52, 192, 52, sw=1) + L(178, 64, 192, 64, sw=1))
    b.append(R(194, 38, 36, 40, fill="none", sw=2.2))
    for i in range(4):
        y = 44 + i * 7
        b.append(f'<path d="M190,{y} q8,3.5 0,7" fill="none" stroke="#000" stroke-width="1"/>')
        b.append(f'<path d="M234,{y} q-8,3.5 0,7" fill="none" stroke="#000" stroke-width="1"/>')
    b.append(T(212, 32, "변압기", size=8.5))
    b.append(T(196, 90, "1차", size=8) + T(230, 90, "2차", size=8))
    b.append(L(236, 52, 300, 52, sw=1) + L(236, 64, 300, 64, sw=1))
    b.append(P([(254, 52), (257, 47), (263, 57), (269, 47), (275, 57), (281, 47), (284, 52)], sw=1, fill="#fff"))
    b.append(T(269, 80, "송전선", size=8.5))
    b.append(R(300, 44, 30, 28, fill="#f0f0f0", sw=1) + T(315, 62, "가정", size=8.5))
    b.append(T(236, 125, "(나)"))
    return svg(334, 132, "".join(b))


# ---------------------------------------------------------------- 24. 발전 방식 분류
def fig_power_flow():
    b = []
    b.append(R(8, 8, 150, 40, fill="#f3f3f3", sw=1, rx=5))
    b.append(T(83, 24, "터빈과 발전기를 이용하여", size=9) + T(83, 38, "전기 에너지를 생산하는가?", size=9))
    b.append(R(186, 8, 138, 40, fill="#f3f3f3", sw=1, rx=5))
    b.append(T(255, 24, "발전 과정에서 방사성", size=9) + T(255, 38, "폐기물이 발생하는가?", size=9))
    b.append(L(158, 28, 185, 28, sw=1.1, arrow="arr") + T(171, 22, "예", size=9))
    b.append(L(83, 48, 83, 92, sw=1.1, arrow="arr") + T(78, 74, "아니요", size=9, anchor="end"))
    b.append(L(232, 48, 212, 92, sw=1.1, arrow="arr") + T(214, 72, "예", size=9, anchor="end"))
    b.append(L(282, 48, 300, 92, sw=1.1, arrow="arr") + T(296, 72, "아니요", size=9, anchor="start"))
    for x, lab in [(83, "A"), (212, "B"), (300, "C")]:
        b.append(R(x - 22, 93, 44, 24, fill="#fff", sw=1.2))
        b.append(T(x, 110, lab, size=11, weight="bold", extra=' font-family="Noto Serif CJK KR, serif"'))
    return svg(330, 122, "".join(b))
