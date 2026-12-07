"""SVG figures for the 2028 integrated social studies mock exam (black-and-white, print style)."""

FONT = "Noto Sans CJK KR"


def _r(v):
    return round(v, 1)


def climate():
    """Item 3: three climographs sharing the same scales."""
    data = [
        ("(가)", [26.5, 27.1, 27.6, 28.0, 28.3, 28.3, 27.9, 27.9, 27.6, 27.6, 27.0, 26.5],
         [240, 160, 180, 160, 170, 130, 150, 150, 170, 190, 260, 290]),
        ("(나)", [14.0, 15.3, 17.7, 21.5, 25.0, 27.4, 28.0, 27.9, 26.3, 23.6, 19.0, 15.3],
         [5, 4, 4, 1, 1, 0, 0, 0, 0, 1, 3, 6]),
        ("(다)", [7.8, 8.7, 11.0, 13.7, 18.0, 22.0, 25.0, 25.0, 21.5, 17.0, 12.0, 8.8],
         [70, 75, 60, 80, 50, 30, 15, 35, 75, 115, 110, 85]),
    ]
    W, H = 340, 152
    left, right, gap = 26, 28, 9
    pw = (W - left - right - 2 * gap) / 3
    y0, y1 = 20, 126  # plot top / bottom
    ph = y1 - y0
    tmin, tmax = -10, 40
    pmax = 300

    def ty(t):
        return y1 - (t - tmin) / (tmax - tmin) * ph

    def py(p):
        return y1 - p / pmax * ph

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="fig" font-family="{FONT}">']
    o.append(f'<text x="2" y="12" font-size="8.3">(℃)</text>')
    o.append(f'<text x="{W - 2}" y="12" font-size="8.3" text-anchor="end">(mm)</text>')
    for i, (lab, temps, precs) in enumerate(data):
        x0 = left + i * (pw + gap)
        x1 = x0 + pw
        # grid lines (temperature ticks)
        for t in range(tmin, tmax + 1, 10):
            y = ty(t)
            dash = '' if t == 0 else ' stroke-dasharray="1.5 1.5"'
            o.append(f'<line x1="{_r(x0)}" y1="{_r(y)}" x2="{_r(x1)}" y2="{_r(y)}" stroke="#999" stroke-width="0.4"{dash}/>')
        bw = pw / 12
        for m, p in enumerate(precs):
            bx = x0 + m * bw + bw * 0.18
            h = p / pmax * ph
            if h > 0:
                o.append(f'<rect x="{_r(bx)}" y="{_r(y1 - h)}" width="{_r(bw * 0.64)}" height="{_r(h)}" fill="#a6a6a6"/>')
        pts = " ".join(f"{_r(x0 + (m + 0.5) * bw)},{_r(ty(t))}" for m, t in enumerate(temps))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="1.1"/>')
        for m, t in enumerate(temps):
            o.append(f'<circle cx="{_r(x0 + (m + 0.5) * bw)}" cy="{_r(ty(t))}" r="1.15" fill="#000"/>')
        o.append(f'<rect x="{_r(x0)}" y="{y0}" width="{_r(pw)}" height="{ph}" fill="none" stroke="#000" stroke-width="0.7"/>')
        for m in (1, 4, 7, 10):
            o.append(f'<text x="{_r(x0 + (m - 0.5) * bw)}" y="{y1 + 9}" font-size="8.3" text-anchor="middle">{m}</text>')
        o.append(f'<text x="{_r(x0 + pw / 2)}" y="{y1 + 23}" font-size="10.5" font-weight="700" text-anchor="middle">{lab}</text>')
    # shared axes labels
    for t in range(tmin, tmax + 1, 10):
        o.append(f'<text x="{left - 3}" y="{_r(ty(t) + 2.5)}" font-size="8.3" text-anchor="end">{t}</text>')
    for p in range(0, pmax + 1, 100):
        o.append(f'<text x="{W - right + 3}" y="{_r(py(p) + 2.5)}" font-size="8.3">{p}</text>')
    o.append(f'<text x="{W - right + 3}" y="{y1 + 14}" font-size="8.3">(월)</text>')
    # legend
    lx = W / 2 - 42
    o.append(f'<line x1="{lx}" y1="9" x2="{lx + 14}" y2="9" stroke="#000" stroke-width="1.1"/>')
    o.append(f'<text x="{lx + 17}" y="11.5" font-size="8.3">기온</text>')
    o.append(f'<rect x="{lx + 42}" y="5" width="8" height="7" fill="#a6a6a6"/>')
    o.append(f'<text x="{lx + 53}" y="11.5" font-size="8.3">강수량</text>')
    o.append('</svg>')
    return "\n".join(o)


def venn():
    """Item 2: Venn diagram for 갑/을."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 104" class="fig venn" font-family="{FONT}">
<circle cx="92" cy="56" r="44" fill="none" stroke="#000" stroke-width="0.9"/>
<circle cx="148" cy="56" r="44" fill="none" stroke="#000" stroke-width="0.9"/>
<text x="50" y="14" font-size="10" font-weight="700">갑</text>
<text x="182" y="14" font-size="10" font-weight="700">을</text>
<text x="72" y="60" font-size="11" font-weight="700" text-anchor="middle">A</text>
<text x="120" y="60" font-size="11" font-weight="700" text-anchor="middle">B</text>
<text x="168" y="60" font-size="11" font-weight="700" text-anchor="middle">C</text>
</svg>'''


def urban():
    """Item 11: urbanization rate of A~C, 1960-2020."""
    years = [1960, 1970, 1980, 1990, 2000, 2010, 2020]
    series = {
        "A": [92, 94, 95, 96, 97, 98, 98],
        "B": [28, 41, 57, 74, 80, 82, 81],
        "C": [18, 20, 23, 26, 28, 31, 35],
    }
    W, H = 340, 182
    x0, x1, y0, y1 = 34, 300, 14, 156

    def X(yr):
        return x0 + (yr - 1960) / 60 * (x1 - x0)

    def Y(v):
        return y1 - v / 100 * (y1 - y0)

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="fig" font-family="{FONT}">']
    o.append(f'<text x="4" y="9" font-size="8.5">(%)</text>')
    for v in range(0, 101, 20):
        y = Y(v)
        o.append(f'<line x1="{x0}" y1="{_r(y)}" x2="{x1}" y2="{_r(y)}" stroke="#aaa" stroke-width="0.4" stroke-dasharray="1.5 1.5"/>')
        o.append(f'<text x="{x0 - 4}" y="{_r(y + 2.5)}" font-size="8.5" text-anchor="end">{v}</text>')
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#000" stroke-width="0.7"/>')
    o.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#000" stroke-width="0.7"/>')
    for yr in years:
        o.append(f'<text x="{_r(X(yr))}" y="{y1 + 11}" font-size="8.5" text-anchor="middle">{yr}</text>')
    o.append(f'<text x="{x1 + 16}" y="{y1 + 11}" font-size="8.5">(년)</text>')
    styles = {"A": ("", "circle-fill"), "B": ("", "circle-open"), "C": (' stroke-dasharray="4 2"', "tri")}
    for k, vals in series.items():
        dash, marker = styles[k]
        pts = " ".join(f"{_r(X(yr))},{_r(Y(v))}" for yr, v in zip(years, vals))
        o.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-width="1"{dash}/>')
        for yr, v in zip(years, vals):
            cx, cy = X(yr), Y(v)
            if marker == "circle-fill":
                o.append(f'<circle cx="{_r(cx)}" cy="{_r(cy)}" r="2" fill="#000"/>')
            elif marker == "circle-open":
                o.append(f'<circle cx="{_r(cx)}" cy="{_r(cy)}" r="2.1" fill="#fff" stroke="#000" stroke-width="0.9"/>')
            else:
                o.append(f'<path d="M{_r(cx)},{_r(cy - 2.6)} L{_r(cx + 2.4)},{_r(cy + 1.7)} L{_r(cx - 2.4)},{_r(cy + 1.7)} Z" fill="#000"/>')
        o.append(f'<text x="{_r(X(2020) + 7)}" y="{_r(Y(vals[-1]) + 3)}" font-size="10" font-weight="700">{k}국</text>')
    # value labels
    for yr, v in zip(years, series["B"]):
        dx, dy = (-3, -5) if yr < 2000 else (0, 10)
        anchor = "end" if yr < 2000 else "middle"
        o.append(f'<text x="{_r(X(yr) + dx)}" y="{_r(Y(v) + dy)}" font-size="8" text-anchor="{anchor}">{v}</text>')
    o.append('</svg>')
    return "\n".join(o)


def flow_culture():
    """Item 8: classification of culture change by questions (HTML)."""
    rows = [
        ("질문 1: 문화 변동의 요인이 사회 내부에 있는가?", "A"),
        ("질문 2: 다른 사회의 문화 요소에서 아이디어를 얻어 새로운 문화 요소를 만들어 냈는가?", "B"),
        ("질문 3: 다른 사회의 구성원과 직접 접촉하여 문화 요소가 전해졌는가?", "C"),
    ]
    h = ['<div class="flow">']
    for q, lab in rows:
        h.append(f'<div class="fr"><div class="fq">{q}</div><div class="fa"><span>예</span></div><div class="fc">{lab}</div></div>')
        h.append('<div class="fd"><span>아니요</span></div>')
    h.append('<div class="fr"><div class="fq-none"><div class="fc">D</div></div><div class="fa-none"></div><div class="fc-none"></div></div>')
    h.append('</div>')
    return "".join(h)


def flow_capitalism():
    """Item 19: development of capitalism (HTML)."""
    return ('<div class="cap"><span class="cb">(가)</span><span class="ca"><i>산업 혁명</i></span>'
            '<span class="cb">(나)</span><span class="ca"><i>대공황</i></span>'
            '<span class="cb">(다)</span><span class="ca"><i>1970년대<br>석유 파동</i></span>'
            '<span class="cb">(라)</span></div>')


def energy():
    """Item 25: primary energy consumption by source (stacked bars)."""
    sources = ["석유", "석탄", "천연가스", "원자력", "기타"]
    fills = ["#000", "#6b6b6b", "url(#hatch)", "#c8c8c8", "#fff"]
    text_fill = ["#fff", "#fff", "#000", "#000", "#000"]
    rows = [("갑국", [22, 3, 15, 0, 60]), ("을국", [38, 24, 18, 13, 7])]
    W = 340
    bx0, bx1 = 40, 310
    bwid = bx1 - bx0
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 118" class="fig" font-family="{FONT}">']
    o.append('<defs><pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="4" fill="#fff"/><line x1="0" y1="0" x2="0" y2="4" stroke="#000" stroke-width="1.2"/></pattern></defs>')
    for ri, (name, vals) in enumerate(rows):
        y = 12 + ri * 34
        o.append(f'<text x="{bx0 - 6}" y="{y + 14}" font-size="9" text-anchor="end" font-weight="700">{name}</text>')
        x = bx0
        for si, v in enumerate(vals):
            if v == 0:
                continue
            w = v / 100 * bwid
            o.append(f'<rect x="{_r(x)}" y="{y}" width="{_r(w)}" height="20" fill="{fills[si]}" stroke="#000" stroke-width="0.6"/>')
            if v >= 6:
                if fills[si].startswith("url"):
                    o.append(f'<rect x="{_r(x + w / 2 - 7)}" y="{y + 5}" width="14" height="10" fill="#fff"/>')
                o.append(f'<text x="{_r(x + w / 2)}" y="{y + 13.5}" font-size="9" text-anchor="middle" fill="{text_fill[si]}">{v}</text>')
            else:
                o.append(f'<text x="{_r(x + w / 2)}" y="{y - 2}" font-size="8.5" text-anchor="middle">{v}</text>')
            x += w
    # axis
    ay = 82
    o.append(f'<line x1="{bx0}" y1="{ay}" x2="{bx1}" y2="{ay}" stroke="#000" stroke-width="0.6"/>')
    for t in range(0, 101, 20):
        tx = bx0 + t / 100 * bwid
        o.append(f'<line x1="{_r(tx)}" y1="{ay}" x2="{_r(tx)}" y2="{ay + 3}" stroke="#000" stroke-width="0.6"/>')
        o.append(f'<text x="{_r(tx)}" y="{ay + 11}" font-size="8.5" text-anchor="middle">{t}</text>')
    o.append(f'<text x="{bx1 + 12}" y="{ay + 11}" font-size="8.5" text-anchor="start">(%)</text>')
    # legend
    lx = bx0
    for si, s in enumerate(sources):
        o.append(f'<rect x="{lx}" y="104" width="10" height="8" fill="{fills[si]}" stroke="#000" stroke-width="0.6"/>')
        o.append(f'<text x="{lx + 13}" y="111" font-size="9">{s}</text>')
        lx += 13 + len(s) * 9 + 13
    o.append('</svg>')
    return "\n".join(o)
