#!/usr/bin/env python3
"""Build the 2028 수능 대비 통합과학 모의고사 (exam.html, answers.html).

Run:  python3 build.py && node render.cjs
The script also checks the answer key: every 보기형 answer is computed from the
truth value of each statement, the point total must be 50, and each choice
number must be the answer exactly five times.
"""
import html
from collections import Counter
from pathlib import Path

import figs

OUT = Path(__file__).resolve().parent
CIRC = "①②③④⑤"

SETS = {
    "A": ["ㄱ", "ㄷ", "ㄱ, ㄴ", "ㄴ, ㄷ", "ㄱ, ㄴ, ㄷ"],
    "B": ["ㄱ", "ㄴ", "ㄱ, ㄷ", "ㄴ, ㄷ", "ㄱ, ㄴ, ㄷ"],
    "C": ["ㄱ", "ㄴ", "ㄷ", "ㄱ, ㄴ", "ㄱ, ㄷ"],
    "D": ["ㄱ", "ㄴ", "ㄷ", "ㄱ, ㄷ", "ㄴ, ㄷ"],
    "E": ["ㄱ", "ㄴ", "ㄷ", "ㄱ, ㄴ", "ㄴ, ㄷ"],
    "F": ["ㄴ", "ㄷ", "ㄱ, ㄴ", "ㄱ, ㄷ", "ㄱ, ㄴ, ㄷ"],
    "H": ["ㄱ", "ㄴ", "ㄱ, ㄴ", "ㄴ, ㄷ", "ㄱ, ㄴ, ㄷ"],
    "I": ["ㄱ", "ㄱ, ㄴ", "ㄱ, ㄷ", "ㄴ, ㄷ", "ㄱ, ㄴ, ㄷ"],
    "S": ["A", "B", "A, C", "B, C", "A, B, C"],
}
Q_BOGI = "이에 대한 설명으로 옳은 것만을 &lt;보기&gt;에서 있는 대로 고른 것은?"


# ------------------------------------------------------------------ helpers
def iv(sym, sub=None):
    s = f"<i>{sym}</i>"
    return s + (f"<sub>{sub}</sub>" if sub is not None else "")


def frac(n, d):
    return f'<span class="frac"><span>{n}</span><span>{d}</span></span>'


def pts_mark(p):
    return {1.5: ' <b class="pt">[1.5점]</b>', 2.5: ' <b class="pt">[2.5점]</b>'}.get(p, "")


def fig(svg_html):
    return f'<div class="figwrap">{svg_html}</div>'


def bogi(stmts):
    rows = "".join(
        f'<div class="bi"><span class="bl">{l}.</span> {t}</div>'
        for l, t in zip("ㄱㄴㄷ", stmts))
    return f'<div class="bogi"><div class="bogi-t">&lt;보 기&gt;</div>{rows}</div>'


def choices(opts):
    cells = "".join(f'<span>{CIRC[i]} {o}</span>' for i, o in enumerate(opts))
    return f'<div class="ch">{cells}</div>'


def pair_choices(headers, rows, stack=False):
    def block(idx):
        h = "".join(f"<th>{x}</th>" for x in headers)
        body = "".join(
            f'<tr><td class="cn">{CIRC[i]}</td>' + "".join(f"<td>{c}</td>" for c in rows[i]) + "</tr>"
            for i in idx)
        return f'<table class="pc"><tr><th></th>{h}</tr>{body}</table>'
    if stack:
        return f'<div class="pcw">{block([0, 1, 2, 3, 4])}</div>'
    return f'<div class="pcw">{block([0, 1, 2])}{block([3, 4])}</div>'


def table(rows, cls="dt", head_rows=1, first_col_head=True):
    out = [f'<table class="{cls}">']
    for r, row in enumerate(rows):
        out.append("<tr>")
        for c, cell in enumerate(row):
            tag = "th" if (r < head_rows or (first_col_head and c == 0)) else "td"
            out.append(f"<{tag}>{cell}</{tag}>")
        out.append("</tr>")
    out.append("</table>")
    return "".join(out)


def dialog(lines):
    rows = []
    for who, text in lines:
        rows.append(
            '<div class="drow"><div class="who">'
            '<svg viewBox="0 0 24 26" width="22"><circle cx="12" cy="8" r="6" fill="#fff" stroke="#000" stroke-width="1.2"/>'
            '<path d="M2,25 C2,16 22,16 22,25" fill="#fff" stroke="#000" stroke-width="1.2"/></svg>'
            f'<div>학생 {who}</div></div><div class="bubble">{text}</div></div>')
    return f'<div class="dialog">{"".join(rows)}</div>'


# ------------------------------------------------------------------ items
ITEMS = []


def item(no, pts, unit, topic, level, body, kind="bogi", set_=None, truth=None,
         answer=None, explain="", stmt_notes=None):
    ITEMS.append(dict(no=no, pts=pts, unit=unit, topic=topic, level=level, body=body,
                      kind=kind, set=set_, truth=truth, answer=answer,
                      explain=explain, stmt_notes=stmt_notes or []))


def stem(no, text):
    return f'<p class="stem"><b class="qn">{no}.</b> {text}</p>'


def ask(text, p):
    return f'<p class="ask">{text}{pts_mark(p)}</p>'


# 1 -------------------------------------------------------------------------
item(1, 1.5, "통합과학1 · 과학의 기초", "측정 표준, 기본량과 유도량, 디지털 정보", "하",
     stem(1, "그림은 측정과 단위에 대해 학생 A, B, C가 대화하는 모습을 나타낸 것이다.")
     + dialog([
         ("A", f"길이의 기본 단위인 미터(m)는 빛이 진공에서 {frac('1', '299 792 458')}초 동안 진행한 거리로 정의해."),
         ("B", "질량, 시간, 속력은 모두 기본량이야."),
         ("C", "온도 센서로 측정한 아날로그 신호를 디지털 신호로 변환하면 정보를 저장하고 전송하기 쉬워."),
     ])
     + ask("제시한 내용이 옳은 학생만을 있는 대로 고른 것은?", 1.5)
     + choices(SETS["S"]),
     kind="students", set_="S", truth=(True, False, True),
     explain="오늘날 미터는 빛의 속력을 기준으로, 초는 세슘 원자의 진동을 기준으로 정의한다. 기본량은 "
             "길이·질량·시간·전류·온도·물질량·광도의 7가지이고, 나머지 물리량은 기본량을 조합한 유도량이다.",
     stmt_notes=[
         "A (○) 1983년 이후 1 m는 빛이 진공에서 1/299 792 458초 동안 진행한 거리로 정의한다. 빛의 속력이 변하지 않는 상수라는 점을 측정 표준으로 이용한 것이다.",
         "B (×) 질량과 시간은 기본량이지만, 속력은 길이를 시간으로 나눈 유도량(단위 m/s)이다.",
         "C (○) 연속적인 아날로그 신호를 0과 1의 디지털 신호로 변환하면 저장·전송·복제가 쉽고 잡음의 영향을 덜 받는다.",
     ])

# 2 -------------------------------------------------------------------------
item(2, 2, "통합과학1 · 물질과 규칙성", "우주 초기의 원소 생성, 별의 진화와 원소 생성", "중",
     stem(2, "그림 (가)는 빅뱅 후 약 3분이 지났을 때 우주에 존재하던 원자핵의 일부를, (나)는 질량이 "
             "태양보다 훨씬 큰 어떤 별의 진화 말기 내부 구조를 나타낸 것이다.")
     + fig(figs.fig_universe())
     + ask(Q_BOGI + " (단, 양성자와 중성자의 질량은 같다.)", 2)
     + bogi([
         "(가)에 있는 수소 원자핵 전체와 헬륨 원자핵 전체의 질량비는 약 3 : 1이다.",
         "(가)의 헬륨 원자핵은 (나)와 같은 별의 내부에서 일어난 핵융합 반응으로 생성되었다.",
         "(나)의 별이 초신성 폭발을 할 때 철보다 무거운 원소가 생성될 수 있다.",
     ]) + choices(SETS["B"]),
     set_="B", truth=(True, False, True),
     explain="(가)에는 양성자 1개로 이루어진 수소 원자핵 12개와 양성자 2개·중성자 2개로 이루어진 헬륨 원자핵 1개가 있다. "
             "(나)는 중심부까지 핵융합이 진행되어 철이 만들어진 무거운 별의 양파 껍질 구조이다.",
     stmt_notes=[
         "ㄱ (○) 질량은 수소 원자핵 12×1 = 12, 헬륨 원자핵 1×4 = 4이므로 질량비는 3 : 1이다. 이 값은 오늘날 관측되는 우주의 수소와 헬륨 질량비와 같아 빅뱅 우주론의 증거가 된다.",
         "ㄴ (×) (가)의 헬륨 원자핵은 별이 탄생하기 훨씬 전인 빅뱅 후 약 3분 무렵, 뜨거운 초기 우주에서 양성자와 중성자가 결합하여 만들어졌다.",
         "ㄷ (○) 무거운 별의 중심부에서는 핵융합으로 철까지 만들어지고, 철보다 무거운 원소는 초신성 폭발 과정에서 생성된다.",
     ])

# 3 -------------------------------------------------------------------------
exp3 = ('<div class="box"><p class="bh">[실험 과정]</p>'
        '<p class="hang">(가) 공기와 닿지 않도록 보관된 리튬(Li), 나트륨(Na), 칼륨(K)을 꺼내 칼로 자르고 자른 면을 관찰한다.</p>'
        '<p class="hang">(나) 페놀프탈레인 용액을 2~3방울 떨어뜨린 물이 담긴 비커 Ⅰ~Ⅲ에 크기가 비슷한 Li, Na, K 조각을 각각 넣고 변화를 관찰한다.</p>'
        '<p class="bh">[실험 결과]</p>'
        '<p class="hang">◦ (가): 세 금속 모두 칼로 잘렸으며, 자른 면은 은백색 광택을 띠다가 곧 광택을 잃었다.</p>'
        '<p class="hang">◦ (나)</p>'
        + table([["비커", "Ⅰ", "Ⅱ", "Ⅲ"],
                 ["넣은 금속", "Li", "Na", "K"],
                 ["기체 발생", "발생함", "발생함", "발생함"],
                 ["수용액의 색", "붉은색", "붉은색", "붉은색"],
                 ["반응의 세기", "약함", "격렬함", "매우 격렬함"]])
        + "</div>")
item(3, 2, "통합과학1 · 물질과 규칙성", "원소의 주기성 — 알칼리 금속의 성질", "하",
     stem(3, "다음은 알칼리 금속의 성질을 알아보는 실험이다.") + exp3
     + ask("이 실험에 대한 설명으로 옳은 것만을 &lt;보기&gt;에서 있는 대로 고른 것은?", 2)
     + bogi([
         "(가)에서 자른 면이 광택을 잃은 것은 금속이 공기 중의 산소와 반응했기 때문이다.",
         "(나)에서 반응 후 Ⅰ~Ⅲ의 수용액은 모두 염기성이다.",
         "Li, Na, K는 원자가 전자 수가 같다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, True, True),
     explain="알칼리 금속은 무르고 반응성이 매우 커서 공기 중의 산소, 물과 쉽게 반응한다. 그래서 석유 등에 넣어 공기와의 접촉을 막아 보관한다. "
             "물과 반응하면 수소 기체와 수산화 이온을 만든다(예: 2Na + 2H₂O → 2NaOH + H₂).",
     stmt_notes=[
         "ㄱ (○) 자른 면의 금속이 공기 중의 산소와 빠르게 반응(산화)하여 광택을 잃는다.",
         "ㄴ (○) 페놀프탈레인 용액이 붉은색으로 변했으므로 수용액은 염기성이다. 반응으로 수산화 이온(OH⁻)이 생성되었기 때문이다.",
         "ㄷ (○) Li, Na, K는 모두 1족 원소로 원자가 전자 수가 1이다. 원자가 전자 수가 같아 화학적 성질이 비슷하다.",
     ])

# 4 -------------------------------------------------------------------------
t4 = table([["물질", "(가)", "(나)", "(다)"],
            ["구성 원소", "A, B", "B, C", "B, D"],
            ["원자 수 비", "A : B = 1 : 1", "B : C = 1 : 2", "B : D = 2 : 1"],
            ["액체 상태의 전기 전도성", "있음", "있음", "없음"]])
item(4, 2.5, "통합과학1 · 물질과 규칙성", "이온 결합과 공유 결합, 물질의 전기적 성질", "상",
     stem(4, "표는 원소 A~D로 이루어진 물질 (가)~(다)에 대한 자료이다. A~D는 각각 탄소(C), 산소(O), "
             "나트륨(Na), 마그네슘(Mg) 중 하나이다.") + t4
     + ask(Q_BOGI + " (단, A~D는 임의의 원소 기호이다.)", 2.5)
     + bogi([
         "(가)는 고체 상태에서 전기 전도성이 없다.",
         "원자가 전자 수는 D가 C의 4배이다.",
         "A와 D는 같은 주기 원소이다.",
     ]) + choices(SETS["I"]),
     set_="I", truth=(True, True, False),
     explain="액체 상태에서 전기 전도성이 있으면 이온 결합 물질, 없으면 공유 결합 물질이다. "
             "(가)는 원자 수 비가 1 : 1인 이온 결합 물질이므로 MgO이고, A와 B는 Mg, O 중 하나이다. "
             "(나)는 B : C = 1 : 2인 이온 결합 물질이다. B가 Mg이면 Mg²⁺ 1개와 결합할 1가 음이온이 필요한데 주어진 원소 중에는 없다. "
             "따라서 B는 O, C는 Na이고 (나)는 Na₂O이며, A는 Mg이다. (다)는 B : D = 2 : 1인 공유 결합 물질이므로 CO₂이고 D는 C이다. "
             "정리하면 A = Mg, B = O, C = Na, D = C이다.",
     stmt_notes=[
         "ㄱ (○) (가)(MgO)는 이온 결합 물질이다. 고체 상태에서는 이온이 제자리에 고정되어 이동할 수 없으므로 전기 전도성이 없다.",
         "ㄴ (○) 원자가 전자 수는 D(C)가 4, C(Na)가 1이므로 D가 C의 4배이다.",
         "ㄷ (×) A(Mg)는 3주기, D(C)는 2주기 원소이다.",
     ])

# 5 -------------------------------------------------------------------------
item(5, 2, "통합과학1 · 물질과 규칙성", "규산염 광물의 결합 구조, 단백질(단위체의 결합)", "중",
     stem(5, "그림은 지각과 생명체를 구성하는 물질 (가)~(다)의 결합 구조를 모식적으로 나타낸 것이다. "
             "(가)와 (나)는 각각 감람석과 흑운모 중 하나이고, (다)는 단백질이다.")
     + fig(figs.fig_silicate_protein())
     + ask(Q_BOGI, 2)
     + bogi([
         "(가)는 흑운모이다.",
         "규산염 사면체 1개가 이웃한 사면체와 공유하는 산소의 수는 (나)가 (가)보다 많다.",
         "(다)는 단위체인 아미노산이 펩타이드 결합으로 연결되어 형성된다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(False, True, True),
     explain="(가)는 규산염 사면체가 산소를 공유하지 않고 금속 양이온과 결합한 독립형 구조이므로 감람석이다. "
             "(나)는 각 사면체가 산소 3개를 이웃과 공유하여 판 모양으로 연결된 판상 구조이므로 흑운모이다. "
             "(다)는 여러 종류의 아미노산이 사슬 모양으로 연결된 단백질이다.",
     stmt_notes=[
         "ㄱ (×) (가)는 독립형 구조인 감람석이다. 흑운모는 판상 구조인 (나)이다.",
         "ㄴ (○) 사면체 1개가 이웃과 공유하는 산소는 독립형 (가)가 0개, 판상 (나)가 3개이다.",
         "ㄷ (○) 단백질은 아미노산이 펩타이드 결합으로 연결된 것이다. 아미노산의 종류, 수, 배열 순서에 따라 다양한 단백질이 만들어진다.",
     ])

# 6 -------------------------------------------------------------------------
item(6, 1.5, "통합과학1 · 물질과 규칙성", "물질의 전기적 성질과 첨단 소재(초전도체)", "하",
     stem(6, f"그림 (가)는 물질 X와 구리의 온도에 따른 전기 저항을, (나)는 온도 {iv('T', '1')}에서 X 위에 자석이 떠 있는 모습을 나타낸 것이다.")
     + fig(figs.fig_superconductor())
     + ask(Q_BOGI, 1.5)
     + bogi([
         f"{iv('T', '1')}에서 X에 전류가 흐를 때 X에서는 전기 저항에 의한 열이 발생하지 않는다.",
         f"{iv('T', '2')}에서 X는 초전도 상태이다.",
         "X와 같은 성질을 가진 물질은 자기 공명 영상(MRI) 장치의 강한 전자석을 만드는 데 이용된다.",
     ]) + choices(SETS["D"]),
     set_="D", truth=(True, False, True),
     explain="X는 특정 온도(임계 온도) 이하에서 전기 저항이 0이 되는 초전도체이다. 초전도 상태에서는 "
             "내부의 자기장을 밀어내는 성질이 나타나 (나)처럼 자석이 뜰 수 있다.",
     stmt_notes=[
         f"ㄱ (○) {iv('T', '1')}은 임계 온도보다 낮으므로 X의 전기 저항이 0이다. 따라서 전류가 흘러도 저항에 의한 열(에너지 손실)이 발생하지 않는다.",
         f"ㄴ (×) {iv('T', '2')}는 임계 온도보다 높아 X의 전기 저항이 0이 아니므로 초전도 상태가 아니다.",
         "ㄷ (○) 초전도체로 만든 전자석은 큰 전류를 손실 없이 흘려 강한 자기장을 만들 수 있어 MRI 장치와 자기 부상 열차 등에 이용된다.",
     ])

# 7 -------------------------------------------------------------------------
item(7, 2, "통합과학1 · 시스템과 상호작용", "지구시스템의 물질 순환과 에너지 흐름(물의 순환)", "중",
     stem(7, "그림은 지구시스템에서 일어나는 물의 순환 과정과 1년 동안 각 과정을 통해 이동하는 물의 양을 나타낸 것이다.")
     + fig(figs.fig_water_cycle())
     + ask(Q_BOGI + " (단, 각 권역에 저장된 물의 양은 일정하다.)", 2)
     + bogi([
         "㉠은 36이다.",
         "물의 순환을 일으키는 주된 에너지원은 지구 내부 에너지이다.",
         "수증기가 기권에서 응결하여 구름이 될 때 주위의 열에너지를 흡수한다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, False, False),
     explain="각 권역에 저장된 물의 양이 일정하면 각 권역으로 들어오는 물의 양과 나가는 물의 양이 같다.",
     stmt_notes=[
         "ㄱ (○) 육지로 들어오는 물은 강수 107이고, 나가는 물은 증발산 71과 유출 ㉠이므로 ㉠ = 107 − 71 = 36이다. 해양에서도 398 + 36 = 434로 증발량과 같다.",
         "ㄴ (×) 물의 순환을 일으키는 주된 에너지원은 태양 에너지이다.",
         "ㄷ (×) 물이 증발할 때는 열을 흡수하고, 수증기가 응결할 때는 그 열(숨은열)을 주위로 방출한다. 이를 통해 에너지가 수권에서 기권으로 이동한다.",
     ])

# 8 -------------------------------------------------------------------------
item(8, 2, "통합과학1 · 시스템과 상호작용", "판 구조론과 판 경계(섭입대)", "중",
     stem(8, "그림은 어느 판 경계 부근의 지하 단면과 이 지역에서 발생한 지진의 진원 분포를 나타낸 것이다. A와 B는 판이다.")
     + fig(figs.fig_subduction())
     + ask(Q_BOGI, 2)
     + bogi([
         "이 판 경계에서는 새로운 판이 생성된다.",
         "판의 밀도는 B가 A보다 크다.",
         "해구에서 B 쪽으로 갈수록 진원의 깊이는 대체로 깊어진다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(False, False, True),
     explain="해양판 A가 대륙판 B 아래로 비스듬히 섭입하는 수렴형 경계이다. 해구가 발달하고, 대륙 쪽에서 화산 활동이 일어나며, "
             "섭입하는 판을 따라 진원이 분포한다.",
     stmt_notes=[
         "ㄱ (×) 수렴형 경계에서는 판이 섭입하여 소멸한다. 새로운 판이 생성되는 곳은 해령과 같은 발산형 경계이다.",
         "ㄴ (×) 밀도가 큰 해양판 A가 밀도가 작은 대륙판 B 아래로 섭입한다. 따라서 밀도는 A가 B보다 크다.",
         "ㄷ (○) 진원은 섭입하는 판을 따라 분포하므로, 해구에서 대륙(B) 쪽으로 갈수록 진원의 깊이가 깊어진다.",
     ])

# 9 -------------------------------------------------------------------------
item(9, 2.5, "통합과학1 · 시스템과 상호작용", "자유 낙하 운동과 수평으로 던진 물체의 운동", "상",
     stem(9, f"그림과 같이 지면으로부터 높이가 45 m인 지점에서 물체 A를 수평 방향으로 던지고, {iv('t', '0')} 후 "
             "A를 던진 지점의 연직 아래 높이 20 m인 지점에서 물체 B를 수평 방향으로 던졌더니, A와 B가 지면 위의 "
             "점 P에 동시에 도달하였다. 던진 지점에서 P까지의 수평 거리는 30 m이다.")
     + fig(figs.fig_projectile())
     + ask(f"{iv('t', '0')}과 B를 던진 순간 B의 속력 {iv('v', 'B')}로 옳은 것은? (단, 중력 가속도는 10 m/s²이고, "
           "물체의 크기와 공기 저항은 무시한다.)", 2.5)
     + pair_choices([iv("t", "0"), iv("v", "B")],
                    [["1 s", "10 m/s"], ["1 s", "15 m/s"], ["2 s", "10 m/s"], ["2 s", "15 m/s"], ["3 s", "15 m/s"]]),
     kind="custom", answer=2,
     explain="수평으로 던진 물체는 수평 방향으로 등속 직선 운동을 하고, 연직 방향으로는 자유 낙하 운동을 한다. "
             "따라서 낙하 시간은 처음 높이로만 정해진다.",
     stmt_notes=[
         f"A의 낙하 시간: 45 = ½ × 10 × {iv('t')}² 에서 {iv('t')} = 3 s. B의 낙하 시간: 20 = ½ × 10 × {iv('t')}² 에서 {iv('t')} = 2 s.",
         f"A와 B가 동시에 P에 도달하려면 B는 A보다 3 − 2 = 1 s 늦게 던져야 하므로 {iv('t', '0')} = 1 s이다.",
         f"B는 2 s 동안 수평 방향으로 30 m를 이동하므로 {iv('v', 'B')} = 30 m ÷ 2 s = 15 m/s이다. (참고: A의 속력은 30 m ÷ 3 s = 10 m/s)",
     ])

# 10 ------------------------------------------------------------------------
item(10, 2, "통합과학1 · 시스템과 상호작용", "운동량과 충격량, 충돌과 안전장치", "중",
     stem(10, "그림은 질량이 50 g인 달걀을 같은 높이에서 가만히 놓아 단단한 바닥 A와 푹신한 방석 B에 각각 떨어뜨렸을 때, "
              "달걀이 충돌하는 동안 받은 힘의 크기를 시간에 따라 나타낸 것이다. A, B와 충돌하기 직전 달걀의 속력은 "
              "4 m/s로 같고, 충돌 후 달걀은 정지하였다.")
     + fig(figs.fig_impulse())
     + ask(Q_BOGI + " (단, 충돌하는 동안 달걀에 작용하는 중력은 무시한다.)", 2)
     + bogi([
         "충돌하는 동안 달걀이 받은 충격량의 크기는 A에서와 B에서가 0.2 N·s로 같다.",
         "충돌하는 동안 달걀이 받은 평균 힘의 크기는 A에서가 B에서의 10배이다.",
         "자동차의 에어백은 충돌할 때 탑승자가 받는 충격량의 크기를 줄여 탑승자를 보호한다.",
     ]) + choices(SETS["C"]),
     set_="C", truth=(True, True, False),
     explain="충격량은 운동량의 변화량과 같고, 힘-시간 그래프 아랫부분의 넓이와 같다. 평균 힘의 크기는 충격량을 충돌 시간으로 나눈 값이다.",
     stmt_notes=[
         "ㄱ (○) 충격량 = 운동량의 변화량 = 0.05 kg × 4 m/s = 0.2 N·s이다. 그래프 아랫부분의 넓이도 A에서 ½ × 0.01 × 40 = 0.2, B에서 ½ × 0.1 × 4 = 0.2로 같다.",
         "ㄴ (○) 평균 힘은 A에서 0.2 ÷ 0.01 = 20 N, B에서 0.2 ÷ 0.1 = 2 N이므로 A에서가 B에서의 10배이다.",
         "ㄷ (×) 에어백이 있어도 탑승자의 운동량 변화량, 곧 충격량은 같다. 에어백은 충돌 시간을 늘려 탑승자가 받는 평균 힘의 크기를 줄인다.",
     ])

# 11 ------------------------------------------------------------------------
item(11, 2, "통합과학1 · 시스템과 상호작용", "세포막을 통한 물질 이동(삼투)", "중",
     stem(11, "그림은 동물 세포 X를 농도가 서로 다른 설탕 용액 Ⅰ~Ⅲ에 각각 넣었을 때 시간에 따른 X의 부피를 나타낸 것이다.")
     + fig(figs.fig_osmosis())
     + ask(Q_BOGI + " (단, 설탕은 세포막을 통과하지 못한다.)", 2)
     + bogi([
         "설탕 용액의 농도는 Ⅲ이 Ⅰ보다 높다.",
         "Ⅱ에 넣은 X에서는 세포막을 통한 물의 이동이 일어나지 않는다.",
         f"Ⅲ에 넣은 X의 세포 안 용액의 농도는 {iv('t', '1')}일 때가 0일 때보다 높다.",
     ]) + choices(SETS["B"]),
     set_="B", truth=(True, False, True),
     explain="삼투가 일어날 때 물은 세포막을 통해 농도가 낮은 쪽에서 높은 쪽으로 더 많이 이동한다. "
             "Ⅰ에서는 X의 부피가 증가했으므로 Ⅰ은 세포 안보다 농도가 낮은 용액이다. Ⅱ에서는 부피 변화가 없으므로 세포 안과 농도가 같다. "
             "Ⅲ에서는 부피가 감소했으므로 세포 안보다 농도가 높다.",
     stmt_notes=[
         "ㄱ (○) 농도는 Ⅲ > Ⅱ > Ⅰ 순이다.",
         "ㄴ (×) 세포 안과 밖의 농도가 같아도 물 분자는 세포막을 통해 계속 이동한다. 들어오는 양과 나가는 양이 같아 부피가 일정하게 유지될 뿐이다.",
         "ㄷ (○) Ⅲ에서는 세포 안의 물이 밖으로 빠져나가므로, 세포 안 용액의 농도가 처음보다 높아진다.",
     ])

# 12 ------------------------------------------------------------------------
item(12, 2, "통합과학1 · 시스템과 상호작용", "물질대사와 효소(활성화 에너지)", "중",
     stem(12, "그림 (가)는 어떤 화학 반응에서 효소가 있을 때와 없을 때 반응 경로에 따른 에너지를, (나)는 이 반응에서 "
              "효소가 있을 때와 없을 때 시간에 따른 생성물의 양을 나타낸 것이다. Ⅰ과 Ⅱ는 각각 효소가 있을 때와 없을 때 중 하나이다.")
     + fig(figs.fig_enzyme())
     + ask(Q_BOGI, 2)
     + bogi([
         "Ⅰ은 효소가 있을 때이다.",
         "효소는 반응물과 생성물의 에너지 차이를 변화시키지 않는다.",
         f"0~{iv('t', '1')} 동안 생성된 생성물의 양은 Ⅱ에서가 Ⅰ에서보다 많다.",
     ]) + choices(SETS["H"]),
     set_="H", truth=(False, True, True),
     explain="효소는 생체 촉매로, 반응의 활성화 에너지를 낮추어 반응 속도를 빠르게 한다. "
             "(가)에서 활성화 에너지가 작은 Ⅱ가 효소가 있을 때이고, (나)에서도 생성물이 빠르게 증가하는 Ⅱ가 효소가 있을 때이다.",
     stmt_notes=[
         "ㄱ (×) Ⅰ은 활성화 에너지가 큰 경우이므로 효소가 없을 때이다.",
         "ㄴ (○) 효소는 활성화 에너지만 낮출 뿐, 반응물과 생성물의 에너지(반응열)는 바꾸지 않는다. (가)에서 Ⅰ과 Ⅱ의 처음과 나중 에너지가 같다.",
         f"ㄷ (○) (나)의 0~{iv('t', '1')} 구간에서 생성물의 양은 Ⅱ가 Ⅰ보다 많다.",
     ])

# 13 ------------------------------------------------------------------------
codon = table([["코돈", "아미노산", "코돈", "아미노산"],
               ["AUG", "메싸이오닌", "UAC", "타이로신"],
               ["CCC", "프롤린", "GGG", "글리신"],
               ["AAA", "라이신", "UUU", "페닐알라닌"],
               ["UGA", "종결 코돈", "ACU", "트레오닌"]], cls="dt codon", first_col_head=False)
item(13, 2.5, "통합과학1 · 시스템과 상호작용", "유전 정보의 흐름(전사와 번역), 세포 소기관", "상",
     stem(13, "그림은 사람의 체세포에서 유전자 x의 DNA 이중 가닥 중 일부를, 표는 유전부호의 일부를 나타낸 것이다. "
              "가닥 Ⅰ과 Ⅱ 중 하나를 주형으로 하여 그림의 DNA 부위로부터 RNA가 전사되었고, 이 RNA의 첫 번째 염기부터 번역이 "
              "시작되어 메싸이오닌 – (가) – (나)로 이루어진 폴리펩타이드가 합성되었다. ㉠과 ㉡은 염기이다.")
     + fig(figs.fig_dna()) + codon
     + ask(Q_BOGI + " (단, 염기 서열과 코돈은 그림의 왼쪽부터 순서대로 읽으며, 돌연변이는 고려하지 않는다.)", 2.5)
     + bogi([
         "전사는 세포질에 있는 리보솜에서 일어난다.",
         "(나)는 라이신이다.",
         "이 RNA를 구성하는 염기 중 유라실(U)의 수는 2이다.",
     ]) + choices(SETS["D"]),
     set_="D", truth=(False, True, True),
     explain="DNA의 두 가닥은 A과 T, G과 C가 상보적으로 결합하므로 ㉠은 C(가닥 Ⅱ의 G와 결합), ㉡은 T(가닥 Ⅰ의 A와 결합)이다. "
             "가닥 Ⅰ이 주형이면 RNA는 UAC GGG UUU ACU가 되어 첫 아미노산이 타이로신이므로 조건에 맞지 않는다. "
             "가닥 Ⅱ가 주형이면 RNA는 AUG CCC AAA UGA가 되어 메싸이오닌 – 프롤린 – 라이신 다음에 종결 코돈이 온다. "
             "따라서 주형은 가닥 Ⅱ이고, (가)는 프롤린, (나)는 라이신이다.",
     stmt_notes=[
         "ㄱ (×) 사람 세포에서 전사는 핵 속에서 일어나고, 번역이 세포질의 리보솜에서 일어난다.",
         "ㄴ (○) 세 번째 코돈 AAA가 지정하는 (나)는 라이신이다.",
         "ㄷ (○) RNA의 염기 서열 AUGCCCAAAUGA에서 유라실(U)은 2개이다.",
     ])

# 14 ------------------------------------------------------------------------
item(14, 2, "통합과학2 · 변화와 다양성", "지질 시대의 환경 변화와 대멸종", "중",
     stem(14, "그림은 지질 시대 동안 해양 생물 과(科)의 수 변화를 나타낸 것이다. A~E는 대멸종이 일어난 시기이다.")
     + fig(figs.fig_extinction())
     + ask(Q_BOGI, 2)
     + bogi([
         "삼엽충은 C 시기에 멸종하였다.",
         "A~E 중 해양 생물 과의 수가 가장 크게 감소한 시기는 고생대와 중생대의 경계에 해당한다.",
         "대멸종 이후에는 새로운 환경에 적응한 생물이 출현하면서 해양 생물 과의 수가 다시 증가하였다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, True, True),
     explain="지질 시대 동안 다섯 차례의 대멸종이 있었다. 그중 고생대 말(약 2.5억 년 전, C)의 대멸종이 가장 규모가 컸다.",
     stmt_notes=[
         "ㄱ (○) 삼엽충은 고생대의 표준 화석이며, 고생대 말의 대멸종(C)으로 사라졌다.",
         "ㄴ (○) C에서 과의 수가 약 380에서 약 130으로 가장 크게 감소했다. C는 고생대와 중생대의 경계에 해당한다.",
         "ㄷ (○) 대멸종 뒤 비어 있는 생태적 지위를 새로운 생물이 차지하며 분화하여, 과의 수가 다시 증가하였다.",
     ])

# 15 ------------------------------------------------------------------------
item(15, 1.5, "통합과학2 · 변화와 다양성", "변이와 자연선택, 생물다양성", "하",
     stem(15, "그림은 어떤 세균 집단에서 항생제를 처리한 후 항생제 내성 세균의 비율이 높아지는 과정을 나타낸 것이다.")
     + fig(figs.fig_antibiotic())
     + ask(Q_BOGI, 1.5)
     + bogi([
         "항생제는 세균이 내성을 갖도록 하는 변이를 일으켰다.",
         "(다)에서 내성 세균의 비율이 높아진 것은 자연선택의 결과이다.",
         "유전적 다양성이 낮은 집단일수록 환경이 급격히 변할 때 살아남는 개체가 있을 가능성이 높다.",
     ]) + choices(SETS["B"]),
     set_="B", truth=(False, True, False),
     explain="(가)처럼 항생제를 처리하기 전부터 집단 안에는 내성이 있는 세균(변이)이 있었다. "
             "항생제 처리라는 환경에서 내성 세균만 살아남아 번식하였다. 이것이 자연선택이다.",
     stmt_notes=[
         "ㄱ (×) 내성 세균은 항생제를 처리하기 전 (가)에 이미 존재하였다. 항생제는 변이를 일으킨 것이 아니라, 내성 세균이 살아남도록 선택하는 요인으로 작용하였다.",
         "ㄴ (○) 환경에 유리한 형질을 가진 개체가 더 많이 살아남아 자손을 남기는 자연선택의 결과이다.",
         "ㄷ (×) 유전적 다양성이 높은 집단일수록 환경이 급변해도 그 환경에 적응할 수 있는 개체가 있을 가능성이 높다.",
     ])

# 16 ------------------------------------------------------------------------
eq16 = ('<div class="box eqbox">'
        '<p class="hang"><b>(가) 광합성</b>: 원시 지구 대기에 산소가 쌓이는 계기가 되었다.</p>'
        '<p class="eq">6CO<sub>2</sub> + 6H<sub>2</sub>O <span class="arrowlab">빛에너지</span> C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> + 6O<sub>2</sub></p>'
        '<p class="hang"><b>(나) 철의 제련</b>: 철기 시대가 열리는 계기가 되었다.</p>'
        '<p class="eq">Fe<sub>2</sub>O<sub>3</sub> + 3CO → 2Fe + 3CO<sub>2</sub></p>'
        '<p class="hang"><b>(다) 화석 연료의 연소</b>: 산업 혁명 이후 많은 에너지를 공급하였다.</p>'
        '<p class="eq">CH<sub>4</sub> + 2O<sub>2</sub> → CO<sub>2</sub> + 2H<sub>2</sub>O</p></div>')
item(16, 2, "통합과학2 · 변화와 다양성", "산화와 환원(광합성, 철의 제련, 연소)", "중",
     stem(16, "다음은 지구와 생명의 역사에 큰 변화를 가져온 화학 반응 (가)~(다)에 대한 자료이다.") + eq16
     + ask(Q_BOGI, 2)
     + bogi([
         "(가)에서 CO<sub>2</sub>는 환원된다.",
         "(나)에서 Fe<sub>2</sub>O<sub>3</sub>은 산소를 잃으므로 산화된다.",
         "(다)에서 CH<sub>4</sub>은 산화된다.",
     ]) + choices(SETS["F"]),
     set_="F", truth=(True, False, True),
     explain="물질이 산소를 얻으면 산화, 산소를 잃으면 환원이라 한다. 산화와 환원은 항상 동시에 일어난다.",
     stmt_notes=[
         "ㄱ (○) 광합성에서 CO₂는 산소를 잃고 포도당(C₆H₁₂O₆)이 되므로 환원된다. H₂O는 산화되어 O₂가 된다.",
         "ㄴ (×) Fe₂O₃은 산소를 잃고 Fe가 되므로 환원된다. 이때 CO는 산소를 얻어 CO₂가 되므로 산화된다.",
         "ㄷ (○) CH₄은 산소와 결합하여 CO₂와 H₂O가 되므로 산화된다.",
     ])

# 17 ------------------------------------------------------------------------
exp17 = ('<div class="box"><p class="bh">[실험 과정]</p>'
         '<p class="hang">(가) 같은 농도의 묽은 염산(HCl(<i>aq</i>)) 20 mL씩을 비커 Ⅰ~Ⅲ에 각각 넣는다.</p>'
         '<p class="hang">(나) Ⅰ~Ⅲ에 같은 농도의 수산화 나트륨 수용액(NaOH(<i>aq</i>))을 각각 10 mL, 20 mL, 30 mL 넣는다.</p>'
         '<p class="hang">(다) Ⅰ~Ⅲ의 혼합 용액에 BTB 용액을 몇 방울씩 떨어뜨려 색을 관찰하고, 혼합 용액 속 전체 이온 수를 비교한다.</p>'
         '<p class="bh">[실험 결과]</p>'
         + table([["비커", "Ⅰ", "Ⅱ", "Ⅲ"],
                  ["넣은 NaOH(<i>aq</i>)의 부피(mL)", "10", "20", "30"],
                  ["혼합 용액의 색", "노란색", "㉠", "파란색"],
                  ["전체 이온 수(상댓값)", "3", "㉡", "6"]])
         + "</div>")
item(17, 2.5, "통합과학2 · 변화와 다양성", "산과 염기, 중화 반응과 이온 수 변화", "상",
     stem(17, "다음은 중화 반응 실험이다.") + exp17
     + ask(Q_BOGI + " (단, 물의 이온화는 무시한다.)", 2.5)
     + bogi([
         "㉠은 파란색이다.",
         "㉡은 4이다.",
         "중화 반응으로 생성된 물 분자 수는 Ⅲ에서가 Ⅱ에서보다 많다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, True, False),
     explain="HCl(aq) 20 mL에 들어 있는 H⁺과 Cl⁻의 수를 각각 a, NaOH(aq) 10 mL에 들어 있는 Na⁺과 OH⁻의 수를 각각 b라고 하자. "
             "H⁺과 OH⁻은 1 : 1로 반응하여 물이 되고, Cl⁻과 Na⁺은 반응하지 않는다. "
             "산성 용액의 전체 이온 수는 Cl⁻ a + Na⁺ nb + 남은 H⁺ (a − nb) = 2a이고, "
             "염기성 용액의 전체 이온 수는 Cl⁻ a + Na⁺ nb + 남은 OH⁻ (nb − a) = 2nb이다(n은 넣은 NaOH(aq)가 10 mL의 몇 배인지). "
             "Ⅰ은 산성(노란색)이므로 2a = 3, Ⅲ은 염기성(파란색)이므로 2 × 3b = 6이다. 따라서 a = 1.5, b = 1이고, "
             "NaOH(aq) 15 mL를 넣었을 때 완전히 중화된다.",
     stmt_notes=[
         "ㄱ (○) Ⅱ에서 넣은 OH⁻은 2b = 2로 H⁺ 1.5보다 많으므로 혼합 용액은 염기성이다. 따라서 BTB 용액의 색 ㉠은 파란색이다.",
         "ㄴ (○) Ⅱ는 염기성이므로 전체 이온 수 ㉡ = 2 × 2b = 4이다(Cl⁻ 1.5, Na⁺ 2, OH⁻ 0.5).",
         "ㄷ (×) Ⅱ와 Ⅲ에서는 모두 HCl(aq)의 H⁺ 1.5가 전부 반응하였다. 따라서 생성된 물 분자 수는 1.5로 같다. 중화점을 지난 뒤에는 NaOH(aq)를 더 넣어도 물이 더 생성되지 않는다.",
     ])

# 18 ------------------------------------------------------------------------
t18 = ('<div class="box">'
       '<p class="hang">(가) 한 나무에서 강한 빛을 받는 잎은 약한 빛을 받는 잎보다 울타리 조직이 발달하여 잎의 두께가 ( ㉠ ).</p>'
       '<p class="hang">(나) 사막여우는 북극여우보다 몸집에 비해 귀와 같은 몸의 말단부가 ( ㉡ ) 열을 방출하기에 유리하다.</p>'
       '<p class="hang">(다) 지렁이가 땅속을 이동하며 토양의 통기성을 높이는 것은 생물적 요인이 ( ㉢ )에 영향을 미치는 예이다.</p>'
       '</div>')
item(18, 1.5, "통합과학2 · 환경과 에너지", "생태계 구성 요소, 생물과 환경의 상호 작용", "하",
     stem(18, "다음은 생물과 환경의 상호 작용에 대한 사례이다.") + t18
     + ask("㉠~㉢에 들어갈 말로 가장 적절한 것은?", 1.5)
     + pair_choices(["㉠", "㉡", "㉢"],
                    [["두껍다", "커서", "비생물적 요인"], ["두껍다", "작아서", "비생물적 요인"],
                     ["두껍다", "커서", "생물적 요인"], ["얇다", "커서", "비생물적 요인"],
                     ["얇다", "작아서", "생물적 요인"]], stack=True),
     kind="custom", answer=1,
     explain="생태계는 생물적 요인(생산자, 소비자, 분해자)과 비생물적 요인(빛, 온도, 물, 공기, 토양 등)으로 구성된다. 두 요인은 서로 영향을 주고받는다.",
     stmt_notes=[
         "㉠ 강한 빛을 받는 잎(양엽)은 울타리 조직이 발달하여 약한 빛을 받는 잎(음엽)보다 두껍다. 빛이 생물에 영향을 준 예이다.",
         "㉡ 더운 사막에 사는 여우는 몸의 말단부가 커서 열을 잘 방출한다. 온도가 생물에 영향을 준 예이다.",
         "㉢ 지렁이(생물적 요인)가 토양(비생물적 요인)의 통기성을 높인 것이므로, 생물이 환경에 영향을 준 예이다.",
     ])

# 19 ------------------------------------------------------------------------
item(19, 2, "통합과학2 · 환경과 에너지", "생태계 평형, 에너지 흐름과 에너지 효율", "중",
     stem(19, "그림은 어떤 안정된 생태계에서 각 영양 단계가 보유한 에너지양을 상댓값으로 나타낸 생태 피라미드이다.")
     + fig(figs.fig_pyramid())
     + '<p class="note">※ 에너지 효율(%) = (현 영양 단계가 보유한 에너지양 ÷ 전 영양 단계가 보유한 에너지양) × 100</p>'
     + ask(Q_BOGI, 2)
     + bogi([
         "2차 소비자의 에너지 효율은 15 %이다.",
         "상위 영양 단계로 갈수록 에너지 효율은 감소한다.",
         "이 생태계에서 1차 소비자의 개체 수가 일시적으로 증가하면 생산자의 개체 수는 일시적으로 증가한다.",
     ]) + choices(SETS["B"]),
     set_="B", truth=(True, False, False),
     explain="생태계에서 에너지는 생산자에서 상위 영양 단계로 한 방향으로 흐르고, 각 단계에서 일부가 열에너지로 빠져나간다. "
             "에너지 효율은 1차 소비자 100/1000 = 10 %, 2차 소비자 15/100 = 15 %, 3차 소비자 3/15 = 20 %이다.",
     stmt_notes=[
         "ㄱ (○) 2차 소비자의 에너지 효율은 15 ÷ 100 × 100 = 15 %이다.",
         "ㄴ (×) 에너지 효율은 10 % → 15 % → 20 %로, 상위 영양 단계로 갈수록 증가한다. 감소하는 것은 각 단계가 보유한 에너지양이다.",
         "ㄷ (×) 1차 소비자가 일시적으로 증가하면 먹이인 생산자는 일시적으로 감소하고, 천적인 2차 소비자는 증가한다. 이후 1차 소비자가 감소하면서 생태계는 평형을 되찾는다.",
     ])

# 20 ------------------------------------------------------------------------
item(20, 2, "통합과학2 · 환경과 에너지", "온실 효과 강화와 지구 온난화", "중",
     stem(20, "그림은 1960년부터 2020년까지 대기 중 이산화 탄소(CO<sub>2</sub>) 농도와 지구 평균 기온 편차를 나타낸 것이다. "
              "기온 편차는 (해당 연도의 지구 평균 기온 − 1951~1980년의 지구 평균 기온)이다.")
     + fig(figs.fig_climate())
     + ask(Q_BOGI, 2)
     + bogi([
         "대기 중 이산화 탄소 농도가 증가하는 동안 지구 평균 기온 편차는 대체로 증가하였다.",
         "이산화 탄소는 지표에서 방출되는 적외선 복사 에너지를 흡수하였다가 다시 방출하여 지표의 온도를 높인다.",
         "지구 온난화로 극지방의 빙하 면적이 감소하면 지표의 반사율이 증가하여 지구 온난화가 완화된다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, True, False),
     explain="화석 연료 사용 등으로 대기 중 온실 기체가 늘어나면 온실 효과가 강화되어 지구 평균 기온이 올라간다(지구 온난화).",
     stmt_notes=[
         "ㄱ (○) 그래프에서 CO₂ 농도는 약 317 ppm에서 약 414 ppm으로 증가하였고, 같은 기간 기온 편차도 오르내림을 거치며 대체로 증가하였다.",
         "ㄴ (○) CO₂와 같은 온실 기체는 지표가 방출하는 적외선 복사를 흡수했다가 지표로 다시 방출하여 지표를 더 가열한다. 이것이 온실 효과이다.",
         "ㄷ (×) 빙하가 녹으면 태양 복사를 잘 반사하던 표면이 줄어 반사율이 감소한다. 그만큼 지표가 흡수하는 에너지가 늘어 온난화가 더 빨라진다.",
     ])

# 21 ------------------------------------------------------------------------
item(21, 2, "통합과학2 · 환경과 에너지", "엘니뇨와 기후 변화", "중",
     stem(21, "그림 (가)와 (나)는 평상시와 엘니뇨 시기를 순서 없이 나타낸 것으로, 적도 부근 태평양에서 따뜻한 해수층의 분포와 "
              "상승 기류가 발달하는 위치를 모식적으로 나타낸 것이다.")
     + fig(figs.fig_elnino())
     + ask(Q_BOGI, 2)
     + bogi([
         "적도 부근 태평양에서 부는 무역풍의 세기는 (가)가 (나)보다 강하다.",
         "동태평양 적도 부근 해역에서 용승은 (나)가 (가)보다 활발하다.",
         "서태평양 적도 부근 해역의 강수량은 (가)가 (나)보다 많다.",
     ]) + choices(SETS["F"]),
     set_="F", truth=(False, True, False),
     explain="평상시에는 강한 무역풍이 따뜻한 표층 해수를 서쪽으로 이동시킨다. 그래서 서태평양에 따뜻한 해수층이 두껍게 쌓이고 상승 기류가 발달한다. "
             "엘니뇨 시기에는 무역풍이 약해져 따뜻한 해수가 동쪽으로 퍼지고, 상승 기류가 발달하는 곳도 동쪽으로 이동한다. "
             "따라서 따뜻한 해수층이 동쪽까지 두껍게 퍼진 (가)가 엘니뇨 시기, (나)가 평상시이다.",
     stmt_notes=[
         "ㄱ (×) 엘니뇨 시기 (가)는 평상시 (나)보다 무역풍이 약하다.",
         "ㄴ (○) 평상시 (나)에는 강한 무역풍 때문에 동태평양 연안에서 차가운 심층수가 활발하게 용승한다. 엘니뇨 시기에는 용승이 약해진다.",
         "ㄷ (×) 엘니뇨 시기에는 서태평양의 상승 기류가 약해져 강수량이 줄고(가뭄), 중앙~동태평양의 강수량이 늘어난다.",
     ])

# 22 ------------------------------------------------------------------------
item(22, 2, "통합과학2 · 환경과 에너지", "에너지 전환과 보존, 에너지 효율", "중",
     stem(22, "그림은 화석 연료의 화학 에너지가 전기 에너지를 거쳐 가정의 LED 전등에서 빛에너지로 전환되는 과정에서의 에너지 흐름을 나타낸 것이다.")
     + fig(figs.fig_energy_flow())
     + ask(Q_BOGI, 2)
     + bogi([
         "화력 발전소의 에너지 효율은 LED 전등의 에너지 효율보다 높다.",
         "각 단계에서 에너지가 전환된 후의 에너지 총량은 전환되기 전보다 감소한다.",
         "화석 연료의 화학 에너지 중 LED 전등에서 빛에너지로 전환된 비율은 18 %이다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(False, False, True),
     explain="에너지 효율(%) = (유용하게 쓰인 에너지 ÷ 공급한 에너지) × 100이다. 에너지가 전환되는 동안 일부는 열에너지로 흩어져 다시 쓰기 어렵게 되지만, "
             "에너지의 총량은 보존된다.",
     stmt_notes=[
         "ㄱ (×) 화력 발전소의 효율은 400 ÷ 1000 × 100 = 40 %, LED 전등의 효율은 180 ÷ 360 × 100 = 50 %이다.",
         "ㄴ (×) 발전소에서 1000 = 400 + 600, 송전선에서 400 = 360 + 40, 전등에서 360 = 180 + 180으로 에너지의 총량은 보존된다. 줄어드는 것은 유용하게 쓸 수 있는 에너지이다.",
         "ㄷ (○) 180 ÷ 1000 × 100 = 18 %이다.",
     ])

# 23 ------------------------------------------------------------------------
t23 = table([["송전 방식", "1차 코일의 감은 수", "2차 코일의 감은 수", "송전선의 저항"],
             ["A", iv("N"), "10" + iv("N"), iv("R")],
             ["B", iv("N"), "20" + iv("N"), "2" + iv("R")]])
item(23, 2.5, "통합과학2 · 환경과 에너지", "전자기 유도와 발전기, 변압기와 전력 수송", "상",
     stem(23, "그림 (가)는 코일에 자석을 가까이 가져가는 모습을, (나)는 발전소에서 생산한 전력을 변압기로 전압을 높여 송전하는 과정을 "
              "나타낸 것이다. 표는 (나)의 송전 방식 A, B에서 변압기의 1차 코일과 2차 코일의 감은 수와 송전선의 저항을 나타낸 것이다. "
              "A, B에서 발전소가 변압기의 1차 코일에 공급하는 전압과 전력은 같다.")
     + fig(figs.fig_power()) + t23
     + ask(Q_BOGI + " (단, 변압기에서의 에너지 손실은 무시한다.)", 2.5)
     + bogi([
         "(가)에서 자석을 코일 속에 넣은 채 정지시켜 두어도 코일에는 유도 전류가 계속 흐른다.",
         "송전선에 흐르는 전류의 세기는 A에서가 B에서의 2배이다.",
         "송전선에서 손실되는 전력은 A에서가 B에서의 2배이다.",
     ]) + choices(SETS["E"]),
     set_="E", truth=(False, True, True),
     explain=f"변압기에서 전압은 코일의 감은 수에 비례하므로({iv('V', '1')} : {iv('V', '2')} = {iv('N', '1')} : {iv('N', '2')}), 송전 전압은 A가 1차 전압의 10배, B가 20배이다. "
             f"송전 전력 {iv('P')} = {iv('V')}{iv('I')}가 같으므로 송전 전압이 2배인 B에서 전류는 A의 ½배이다. 송전선의 손실 전력은 {iv('I')}²{iv('R')}이다.",
     stmt_notes=[
         "ㄱ (×) 유도 전류는 코일을 지나는 자기장(자기 선속)이 변할 때만 흐른다. 자석이 정지해 있으면 자기장이 변하지 않으므로 유도 전류가 흐르지 않는다.",
         f"ㄴ (○) 송전 전압이 {iv('V', 'B')} = 2{iv('V', 'A')}이고 송전 전력이 같으므로 {iv('I', 'A')} = 2{iv('I', 'B')}이다.",
         f"ㄷ (○) 손실 전력은 A에서 {iv('I', 'A')}²{iv('R')}, B에서 ({iv('I', 'A')}/2)² × 2{iv('R')} = ½{iv('I', 'A')}²{iv('R')}이므로 A에서가 B에서의 2배이다.",
     ])

# 24 ------------------------------------------------------------------------
item(24, 2, "통합과학2 · 환경과 에너지", "발전 방식과 신재생 에너지(태양광, 핵, 풍력)", "중",
     stem(24, "그림은 발전 방식 A~C를 특징에 따라 구분하는 과정을 나타낸 것이다. A~C는 각각 핵발전, 태양광 발전, 풍력 발전 중 하나이다.")
     + fig(figs.fig_power_flow())
     + ask(Q_BOGI, 2)
     + bogi([
         "A에서는 p형 반도체와 n형 반도체를 접합한 태양 전지를 이용하여 빛에너지를 전기 에너지로 전환한다.",
         "B는 우라늄과 같이 무거운 원자핵이 분열할 때 감소한 질량이 에너지로 전환되는 것을 이용한다.",
         "C는 기상 조건에 따라 발전량이 달라진다.",
     ]) + choices(SETS["A"]),
     set_="A", truth=(True, True, True),
     explain="태양광 발전은 터빈과 발전기 없이 태양 전지로 전기를 생산한다. 핵발전과 풍력 발전은 터빈을 돌려 발전기로 전기를 생산하며, "
             "그중 방사성 폐기물이 나오는 것은 핵발전이다. 따라서 A는 태양광 발전, B는 핵발전, C는 풍력 발전이다.",
     stmt_notes=[
         "ㄱ (○) 태양 전지는 p형 반도체와 n형 반도체를 접합한 것으로, 빛을 받으면 전류가 흘러 빛에너지가 전기 에너지로 직접 전환된다.",
         "ㄴ (○) 핵발전은 우라늄 원자핵이 분열할 때 줄어든 질량이 에너지로 바뀌는 것(질량 결손)을 이용한다.",
         "ㄷ (○) 풍력 발전은 바람의 세기와 방향에 따라 발전량이 달라진다.",
     ])

# 25 ------------------------------------------------------------------------
d25 = ('<div class="box"><p class="hang">◦ <b>유전자 증폭(PCR) 검사</b>: 검체에서 추출한 유전 물질 중 병원체가 가진 특정 유전자를 '
       '증폭하여, 적은 양의 병원체도 검출한다.</p>'
       '<p class="hang">◦ <b>빅데이터 분석</b>: 감염자의 이동 경로, 검색어 추이, 의료 기관 방문 기록 등 방대한 자료를 분석하여 '
       '감염병의 확산을 예측하고 대응한다.</p></div>')
item(25, 1.5, "통합과학2 · 과학과 미래 사회", "감염병 진단, 빅데이터 활용, 과학 기술 윤리", "하",
     stem(25, "다음은 감염병 대응에 활용되는 과학 기술에 대한 자료와, 이에 대해 학생 A, B, C가 나눈 대화이다.") + d25
     + dialog([
         ("A", "PCR 검사는 병원체가 가진 고유한 유전 물질의 염기 서열을 이용해 감염 여부를 진단하는 방법이야."),
         ("B", "빅데이터는 수치로 된 자료만을 뜻하므로, 검색어나 SNS 글 같은 자료는 빅데이터 분석에 이용할 수 없어."),
         ("C", "감염병 확산을 막기 위한 목적이라면 개인의 위치 정보를 동의나 보호 조치 없이 수집하고 활용해도 윤리적 문제가 없어."),
     ])
     + ask("제시한 내용이 옳은 학생만을 있는 대로 고른 것은?", 1.5)
     + choices(SETS["S"]),
     kind="students", set_="S", truth=(True, False, False),
     explain="과학 기술은 감염병의 진단·추적·예측에 쓰인다. 그러나 그 과정에서 개인 정보 보호와 같은 윤리적 쟁점도 함께 고려해야 한다.",
     stmt_notes=[
         "A (○) PCR 검사는 병원체에만 있는 특정 염기 서열을 찾아 증폭하는 방법이다. 아주 적은 양의 유전 물질로도 감염 여부를 진단할 수 있다.",
         "B (×) 빅데이터에는 수치 자료뿐만 아니라 글, 영상, 위치 정보 같은 비정형 자료도 포함된다. 검색어와 SNS 글도 감염병 확산을 예측하는 데 활용된다.",
         "C (×) 공익적 목적이 있어도 개인 정보는 최소한으로 수집해야 하고, 동의 절차와 보호 조치가 필요하다. 과학 기술을 활용할 때는 윤리적 문제를 함께 고려해야 한다.",
     ])


# ------------------------------------------------------------------ checks
def resolve_answers():
    for it in ITEMS:
        if it["kind"] in ("bogi", "students"):
            letters = "ABC" if it["kind"] == "students" else "ㄱㄴㄷ"
            key = ", ".join(l for l, t in zip(letters, it["truth"]) if t)
            opts = SETS[it["set"]]
            assert opts.count(key) == 1, (it["no"], key, opts)
            it["answer"] = opts.index(key) + 1
    nos = [it["no"] for it in ITEMS]
    assert nos == list(range(1, 26)), nos
    total = sum(it["pts"] for it in ITEMS)
    assert abs(total - 50) < 1e-9, total
    dist = Counter(it["answer"] for it in ITEMS)
    assert all(dist[k] == 5 for k in range(1, 6)), dist
    pts = Counter(it["pts"] for it in ITEMS)
    return dist, pts


# ------------------------------------------------------------------ exam page
EXAM_CSS = r"""
@page { size: 257mm 364mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
:root { --ind: 5.8mm; }
body { font-family: 'Noto Serif CJK KR', 'NanumMyeongjo', serif; font-size: 10pt; line-height: 1.62;
       color: #000; background: #9a9a9a; -webkit-print-color-adjust: exact; print-color-adjust: exact;
       word-break: keep-all; overflow-wrap: break-word; }
@media print { body { background: none; } .page { margin: 0 !important; box-shadow: none !important; } }
#source { position: absolute; left: -9999px; top: 0; width: 108mm; }
.page { width: 257mm; height: 364mm; margin: 8mm auto; background: #fff; position: relative;
        padding: 13mm 15mm 17mm; display: flex; flex-direction: column; overflow: hidden;
        box-shadow: 0 1mm 4mm rgba(0,0,0,.35); page-break-after: always; break-after: page; }
.sans { font-family: 'Noto Sans CJK KR', 'NanumGothic', sans-serif; }
/* masthead (page 1) */
.mast { font-family: 'Noto Sans CJK KR', sans-serif; margin-bottom: 3mm; }
.mrow1 { display: flex; align-items: center; justify-content: space-between; }
.period { border: 1.2pt solid #000; padding: 1.2mm 3mm; font-weight: 700; font-size: 11pt; letter-spacing: .5pt; }
.mtitle { text-align: center; flex: 1; }
.mtitle .small { font-size: 10pt; font-weight: 500; letter-spacing: .3pt; }
.mtitle .big { font-size: 25pt; font-weight: 900; letter-spacing: 3pt; line-height: 1.25; }
.type { border: 1.2pt solid #000; border-radius: 50%; padding: 2.5mm 3.2mm; font-weight: 700; font-size: 10.5pt; }
.mrow2 { display: flex; justify-content: center; gap: 10mm; align-items: center; margin-top: 2.5mm; font-size: 9.5pt; }
.namebox { display: inline-block; width: 30mm; height: 7mm; border: 0.9pt solid #000; vertical-align: middle; margin-left: 2mm; }
.digits { display: inline-flex; vertical-align: middle; margin-left: 2mm; }
.digits span { width: 5.2mm; height: 7mm; border: 0.9pt solid #000; margin-left: -0.9pt; }
.digits b { width: 4mm; text-align: center; line-height: 7mm; }
.subjbar { display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 2.2pt solid #000;
           margin-top: 3.5mm; padding-bottom: 1mm; }
.subj { font-size: 15pt; font-weight: 900; letter-spacing: 2pt; }
.subj .pn1 { display: inline-block; border: 1.2pt solid #000; width: 7mm; height: 7mm; line-height: 6.4mm;
             text-align: center; font-size: 11pt; margin-right: 2mm; vertical-align: 1.5pt; }
.notes { font-size: 8.3pt; text-align: right; line-height: 1.45; }
/* running head */
.runhead { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1.6pt solid #000;
           padding-bottom: 1mm; margin-bottom: 4mm; font-family: 'Noto Sans CJK KR', sans-serif; }
.runhead .rl { font-size: 8.3pt; }
.runhead .rc { font-size: 12pt; font-weight: 900; letter-spacing: 1.5pt; }
.runhead .rr { font-size: 8.3pt; border: 0.9pt solid #000; padding: 0.2mm 2mm; }
.cols { flex: 1; display: flex; min-height: 0; }
.col { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; overflow: hidden; }
.col:first-child { padding-right: 6mm; border-right: 0.8pt solid #000; }
.col:last-child { padding-left: 6mm; }
.slot { flex: 0 0 auto; padding-bottom: 8mm; }
.laid .slot { flex: 1 0 auto; }
.foot { position: absolute; left: 15mm; right: 15mm; bottom: 7mm; display: flex; justify-content: space-between;
        align-items: center; font-family: 'Noto Sans CJK KR', sans-serif; font-size: 7.5pt; color: #222; }
.foot .pn { font-size: 10pt; font-weight: 700; border: 0.9pt solid #000; padding: 0 2.6mm; }
/* question */
.stem { margin: 0 0 1.5mm; text-align: justify; padding-left: var(--ind); text-indent: calc(-1 * var(--ind)); }
.qn { font-family: 'Noto Sans CJK KR', sans-serif; font-weight: 900; font-size: 11pt; display: inline-block; width: var(--ind); text-indent: 0; letter-spacing: -0.2pt; }
.ask { margin: 1.5mm 0 1.5mm; padding-left: var(--ind); text-align: justify; }
.pt { font-family: 'Noto Sans CJK KR', sans-serif; font-weight: 700; font-size: 8.8pt; white-space: nowrap; }
.figwrap { text-align: center; margin: 2mm 0 2mm var(--ind); }
svg.fig { max-width: 100%; height: auto; overflow: visible; }
svg text { font-family: 'Noto Sans CJK KR', 'NanumGothic', sans-serif; font-size: 10px; }
.bogi { position: relative; border: 0.8pt solid #000; margin: 3.2mm 0 2mm var(--ind); padding: 2.8mm 2.8mm 1.6mm; }
.bogi-t { position: absolute; top: -0.78em; left: 0; right: 0; text-align: center; line-height: 1.4; }
.bogi-t { font-family: 'Noto Sans CJK KR', sans-serif; font-size: 8.8pt; }
.bogi-t::before { content: ""; }
.bogi-t { background: transparent; }
.bogi-t span { background: #fff; }
.bi { padding-left: 1.35em; text-indent: -1.35em; margin-bottom: 0.9mm; text-align: justify; }
.bl { font-family: 'Noto Sans CJK KR', sans-serif; font-weight: 500; }
.ch { display: flex; justify-content: space-between; margin: 1.8mm 0 0 var(--ind); padding-right: 2mm; }
.ch span { white-space: nowrap; }
.pcw { display: flex; justify-content: space-around; margin: 1.5mm 0 0 var(--ind); }
table.pc { border-collapse: collapse; }
table.pc th { font-weight: 400; padding: 0 2.5mm 0.4mm; text-align: center; }
table.pc td { padding: 0.2mm 2.5mm; text-align: center; white-space: nowrap; }
table.pc td.cn { padding-right: 1mm; }
table.dt { border-collapse: collapse; margin: 1.8mm auto 1.8mm; font-size: 9.2pt; line-height: 1.45; }
table.dt td { white-space: nowrap; }
table.dt th, table.dt td { border: 0.7pt solid #000; padding: 0.7mm 2.2mm; text-align: center; font-weight: 400; }
table.dt tr:first-child th { background: #f1f1f1; }
table.codon { margin-top: 1mm; }
.box { border: 0.8pt solid #000; padding: 2mm 2.8mm; margin: 1.5mm 0 1.5mm var(--ind); }
.box p { margin: 0 0 0.6mm; }
.bh { font-family: 'Noto Sans CJK KR', sans-serif; font-weight: 700; font-size: 8.8pt; }
.hang { padding-left: 1.5em; text-indent: -1.5em; text-align: justify; }
.eq { text-align: center; margin: 0.3mm 0 1.6mm !important; font-family: 'Noto Serif CJK KR', serif; }
.arrowlab { display: inline-block; position: relative; width: 4.6em; text-align: center; font-size: 7.5pt; vertical-align: 0.55em; }
.arrowlab::after { content: ""; position: absolute; left: 0.2em; right: 0.2em; bottom: -0.35em; border-top: 0.8pt solid #000; }
.arrowlab::before { content: ""; position: absolute; right: 0.1em; bottom: -0.68em; border: 0.32em solid transparent; border-left: 0.5em solid #000; border-right: 0; }
.note { font-size: 8.8pt; margin: 0 0 0 var(--ind); text-align: right; }
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 82%; line-height: 1.15; margin: 0 0.15em; }
.frac span:first-child { border-bottom: 0.7pt solid #000; padding: 0 0.2em; }
.dialog { margin: 1mm 0 1.5mm var(--ind); }
.drow { display: flex; align-items: center; margin: 1.5mm 0; }
.who { width: 13mm; text-align: center; font-family: 'Noto Sans CJK KR', sans-serif; font-size: 7.6pt; line-height: 1.2; flex: 0 0 auto; }
.bubble { flex: 1; border: 0.8pt solid #000; border-radius: 2.6mm; padding: 1.3mm 2.4mm; position: relative; line-height: 1.5; text-align: justify; }
.bubble::before { content: ""; position: absolute; left: -2.1mm; top: 50%; margin-top: -1.3mm; border: 1.3mm solid transparent; border-right: 2.1mm solid #000; border-left: 0; }
.bubble::after { content: ""; position: absolute; left: -1.75mm; top: 50%; margin-top: -1.15mm; border: 1.15mm solid transparent; border-right: 1.9mm solid #fff; border-left: 0; }
sub { font-size: 70%; vertical-align: -0.25em; line-height: 0; }
sup { font-size: 70%; line-height: 0; }
.endslot { margin-top: auto; }
.endnote { flex: 0 0 auto; border: 1pt solid #000; padding: 2.5mm 3mm; font-family: 'Noto Sans CJK KR', sans-serif; font-size: 8.6pt; line-height: 1.5; }
.endnote b { font-size: 9.5pt; }
.disclaimer { font-size: 7.4pt; color: #333; margin-top: 1.5mm; }
"""

LAYOUT_JS = r"""
(function () {
  function layout() {
    var src = document.getElementById('source');
    var items = Array.prototype.slice.call(src.children);
    var book = document.getElementById('book');
    var pages = [];
    function mkPage(first) {
      var pg = document.createElement('div');
      pg.className = 'page' + (first ? ' first' : '');
      var head = document.getElementById(first ? 'mast-tpl' : 'run-tpl').innerHTML;
      pg.innerHTML = head + '<div class="cols"><div class="col"></div><div class="col"></div></div><div class="foot"></div>';
      book.appendChild(pg);
      pages.push(pg);
      return Array.prototype.slice.call(pg.querySelectorAll('.col'));
    }
    function fits(col) { return col.scrollHeight <= col.clientHeight + 0.5; }
    var cols = mkPage(true), ci = 0;
    function place(el, cls) {
      var slot = document.createElement('div');
      slot.className = cls;
      slot.appendChild(el);
      cols[ci].appendChild(slot);
      while (!fits(cols[ci]) && cols[ci].children.length > 1) {
        cols[ci].removeChild(slot);
        ci += 1;
        if (ci > 1) { cols = mkPage(false); ci = 0; }
        cols[ci].appendChild(slot);
      }
    }
    items.forEach(function (it) { if (!it.classList.contains('endnote-src')) place(it, 'slot'); });
    var end = document.getElementById('endnote');
    ci = 1;
    place(end, 'endslot');
    var n = pages.length;
    pages.forEach(function (p, i) {
      p.querySelector('.foot').innerHTML =
        '<span>2028학년도 수능 대비 통합과학 모의고사 · 2022 개정 교육과정 통합과학1·2</span>' +
        '<span class="pn">' + (i + 1) + '</span>' +
        '<span>' + n + '쪽 중 ' + (i + 1) + '쪽</span>';
      var rn = p.querySelector('.rpn');
      if (rn) rn.textContent = (i + 1);
    });
    document.body.classList.add('laid');
    src.parentNode.removeChild(src);
    window.__pageCount = n;
    window.__layoutDone = true;
  }
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(layout); } else { window.addEventListener('load', layout); }
})();
"""

MAST = """
<div class="mast">
  <div class="mrow1">
    <div class="period">제 4 교시</div>
    <div class="mtitle"><div class="small">2028학년도 대학수학능력시험 대비 모의고사 문제지</div>
      <div class="big">과학탐구 영역</div></div>
    <div class="type">홀수형</div>
  </div>
  <div class="mrow2">
    <div>성명<span class="namebox"></span></div>
    <div>수험 번호<span class="digits"><span></span><span></span><span></span><span></span><span></span><b>–</b><span></span><span></span><span></span></span></div>
  </div>
  <div class="subjbar">
    <div class="subj"><span class="pn1">1</span>통합과학</div>
    <div class="notes">◦ 시험 시간 40분 · 25문항 · 50점 만점<br>
      ◦ 1.5점, 2.5점 문항에는 점수가 표시되어 있습니다. 점수 표시가 없는 문항은 모두 2점입니다.</div>
  </div>
</div>
"""

RUNHEAD = """
<div class="runhead">
  <span class="rl">2028학년도 대학수학능력시험 대비 모의고사</span>
  <span class="rc">과학탐구 영역 (통합과학)</span>
  <span class="rr">홀수형</span>
</div>
"""

ENDNOTE = """
<div id="endnote" class="endnote">
  <b>※ 확인 사항</b><br>
  ◦ 답안지의 해당란에 필요한 내용을 정확히 기입(표기)했는지 확인하시오.
  <div class="disclaimer">이 문제지는 2022 개정 교육과정 통합과학1·통합과학2의 범위에서 수능 형식(25문항, 40분,
  1.5·2·2.5점)에 맞추어 제작한 비공식 모의고사이며, 한국교육과정평가원의 공식 시험지가 아닙니다.</div>
</div>
"""


def bogi_title_fix(s):
    return s.replace('<div class="bogi-t">&lt;보 기&gt;</div>', '<div class="bogi-t"><span>&nbsp;&lt;보 기&gt;&nbsp;</span></div>')


def build_exam():
    qs = "".join(f'<div class="q" id="q{it["no"]}">{bogi_title_fix(it["body"])}</div>' for it in ITEMS)
    doc = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>2028학년도 대학수학능력시험 대비 모의고사 — 과학탐구 영역(통합과학) 문제지</title>
<style>{EXAM_CSS}</style></head>
<body>
{figs.DEFS}
<template id="mast-tpl">{MAST}</template>
<template id="run-tpl">{RUNHEAD}</template>
<div id="book"></div>
<div id="source">{qs}{ENDNOTE}</div>
<script>{LAYOUT_JS}</script>
</body></html>"""
    (OUT / "exam.html").write_text(doc, encoding="utf-8")


# ------------------------------------------------------------------ answers
ANS_CSS = r"""
@page { size: A4; margin: 16mm 15mm 17mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans CJK KR', 'NanumGothic', sans-serif; font-size: 9.4pt; line-height: 1.62; color: #111;
       word-break: keep-all; overflow-wrap: break-word; margin: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1 { font-size: 17pt; margin: 0 0 1mm; letter-spacing: .5pt; }
h1 small { display: block; font-size: 10pt; font-weight: 500; color: #444; letter-spacing: 0; }
h2 { font-size: 12pt; border-bottom: 1.4pt solid #111; padding-bottom: 1mm; margin: 7mm 0 3mm; }
.lead { color: #333; margin: 2mm 0 0; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 0.6pt solid #888; padding: 1.2mm 1.8mm; text-align: center; vertical-align: middle; }
th { background: #eef1f4; font-weight: 700; }
.key td { font-size: 11pt; }
.key .no { background: #f6f6f6; font-weight: 700; font-size: 9.4pt; }
.key .an { font-size: 13pt; font-weight: 700; }
.key .pts { font-size: 8.2pt; color: #555; }
.meta td:nth-child(4) { text-align: left; }
.meta td { font-size: 8.8pt; }
.dist { display: flex; gap: 6mm; flex-wrap: wrap; margin-top: 2mm; }
.dist div { border: 0.6pt solid #aaa; border-radius: 1.5mm; padding: 1.5mm 3mm; background: #fafafa; }
ul.plain { margin: 1mm 0 0; padding-left: 5mm; }
ul.plain li { margin-bottom: 1mm; }
.ex { break-inside: avoid; border: 0.7pt solid #c9ced3; border-radius: 1.5mm; padding: 3mm 4mm 2.5mm; margin: 0 0 3.2mm; }
.ex .hd { display: flex; align-items: baseline; gap: 3mm; border-bottom: 0.6pt dashed #c9ced3; padding-bottom: 1.2mm; margin-bottom: 1.6mm; }
.ex .n { font-size: 12.5pt; font-weight: 900; }
.ex .a { font-size: 11pt; font-weight: 700; background: #111; color: #fff; border-radius: 1mm; padding: 0 2mm; }
.ex .u { color: #333; font-size: 8.8pt; flex: 1; }
.ex .lv { font-size: 8.4pt; color: #333; border: 0.6pt solid #999; border-radius: 1mm; padding: 0 1.6mm; white-space: nowrap; }
.ex p { margin: 0 0 1.3mm; text-align: justify; }
.ex .tag { font-weight: 700; margin-right: 1.5mm; }
.ex ul { margin: 0; padding-left: 0; list-style: none; }
.ex li { margin: 0 0 0.9mm; padding-left: 1.2em; text-indent: -1.2em; text-align: justify; }
.foot-note { margin-top: 6mm; font-size: 8.2pt; color: #444; border-top: 0.6pt solid #bbb; padding-top: 2mm; }
"""

ANALYSIS_POINTS = {
    "bogi": "선지 분석", "students": "학생별 분석", "custom": "풀이",
}


SUBS = str.maketrans({c: f"<sub>{i}</sub>" for i, c in enumerate("₀₁₂₃₄₅₆₇₈₉")})


def build_answers(dist, pts):
    key_rows = []
    for r in range(5):
        nos = range(r * 5 + 1, r * 5 + 6)
        key_rows.append("<tr>" + "".join(
            f'<td class="no">{n}</td><td class="an">{CIRC[ITEMS[n-1]["answer"]-1]}'
            f'<div class="pts">{ITEMS[n-1]["pts"]:g}점</div></td>' for n in nos) + "</tr>")
    key = '<table class="key"><tr>' + "<th>번호</th><th>정답</th>" * 5 + "</tr>" + "".join(key_rows) + "</table>"

    meta_rows = "".join(
        f'<tr><td>{it["no"]}</td><td>{it["unit"].split(" · ")[0]}</td><td>{it["unit"].split(" · ")[1]}</td>'
        f'<td>{it["topic"]}</td><td>{it["pts"]:g}</td><td>{CIRC[it["answer"]-1]}</td><td>{it["level"]}</td></tr>'
        for it in ITEMS)
    meta = ('<table class="meta"><tr><th>번호</th><th>과목</th><th>대단원</th><th>핵심 내용</th><th>배점</th><th>정답</th><th>난이도</th></tr>'
            + meta_rows + "</table>")

    n1 = sum(1 for it in ITEMS if it["unit"].startswith("통합과학1"))
    n2 = len(ITEMS) - n1
    lv = Counter(it["level"] for it in ITEMS)

    ex_blocks = []
    for it in ITEMS:
        notes = "".join(f"<li>{s}</li>" for s in it["stmt_notes"])
        ex_blocks.append(
            f'<div class="ex"><div class="hd"><span class="n">{it["no"]}번</span>'
            f'<span class="a">정답 {CIRC[it["answer"]-1]}</span>'
            f'<span class="u">{it["unit"]} — {it["topic"]}</span>'
            f'<span class="lv">{it["pts"]:g}점 · 난이도 {it["level"]}</span></div>'
            f'<p><span class="tag">[자료 분석]</span>{it["explain"]}</p>'
            f'<p class="tag">[{ANALYSIS_POINTS[it["kind"]]}]</p><ul>{notes}</ul></div>')

    doc = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>2028학년도 수능 대비 통합과학 모의고사 — 정답 및 해설</title>
<style>{ANS_CSS}</style></head><body>
<h1>정답 및 해설<small>2028학년도 대학수학능력시험 대비 모의고사 · 과학탐구 영역(통합과학)</small></h1>
<p class="lead">2022 개정 교육과정 통합과학1·통합과학2 범위 · 25문항 · 40분 · 50점 만점(1.5점 {pts[1.5]}문항, 2점 {pts[2]}문항, 2.5점 {pts[2.5]}문항)</p>

<h2>1. 정답표</h2>
{key}
<div class="dist"><div>정답 분포: {' · '.join(f'{CIRC[k-1]} {dist[k]}개' for k in range(1, 6))}</div>
<div>과목별: 통합과학1 {n1}문항 · 통합과학2 {n2}문항</div>
<div>난이도: 상 {lv['상']} · 중 {lv['중']} · 하 {lv['하']}</div></div>

<h2>2. 출제 방향</h2>
<ul class="plain">
<li><b>시험 체제</b>: 교육부·한국교육과정평가원이 발표한 2028학년도 수능 체제를 따랐다. 통합과학은 25문항, 40분이며, 문항별 배점은 1.5점·2점·2.5점의 3단계이다. 이 모의고사에서는 1.5점 5문항, 2점 15문항, 2.5점 5문항으로 50점 만점이 되도록 구성하였다.</li>
<li><b>출제 범위</b>: 2022 개정 교육과정 통합과학1(과학의 기초 / 물질과 규칙성 / 시스템과 상호작용)과 통합과학2(변화와 다양성 / 환경과 에너지 / 과학과 미래 사회)의 내용 요소만 다루었다. 산화수, 몰 농도, 운동량 보존 법칙, 대기 대순환의 세부 구조, DNA 가닥의 방향성처럼 선택 과목에서 다루는 개념이 있어야 풀리는 문항은 출제하지 않았다.</li>
<li><b>문항 유형</b>: 수능 탐구 영역에서 자주 쓰이는 &lt;보기&gt; 합답형(19문항), 학생 대화형(2문항), 계산·짝짓기형(2문항), 빈칸 짝짓기형(1문항), 실험·자료 해석형을 고르게 배치하였다.</li>
<li><b>고난도 문항</b>: 2.5점 문항(4, 9, 13, 17, 23번)에서는 화학 결합 추론, 수평으로 던진 물체의 운동, 유전 정보 퍼즐, 중화 반응의 이온 수 추론, 변압기와 송전 손실 계산을 다루어 여러 단계의 추론을 요구하였다.</li>
</ul>

<h2>3. 문항 분석표</h2>
{meta}

<h2>4. 문항별 해설</h2>
{''.join(ex_blocks)}
<p class="foot-note">이 자료는 2022 개정 교육과정 통합과학1·2 범위에서 수능 형식에 맞추어 제작한 비공식 모의고사의 정답 및 해설입니다.
한국교육과정평가원의 공식 자료가 아닙니다. 그래프 수치 가운데 대기 중 CO₂ 농도와 기온 편차(20번)는 실제 관측 추세를 단순화한 것이며,
나머지 자료는 문항 풀이를 위해 구성한 가상의 값입니다.</p>
</body></html>"""
    (OUT / "answers.html").write_text(doc.translate(SUBS), encoding="utf-8")


def main():
    dist, pts = resolve_answers()
    build_exam()
    build_answers(dist, pts)
    print("answers:", "".join(CIRC[it["answer"] - 1] for it in ITEMS))
    print("distribution:", dict(sorted(dist.items())), "points:", dict(pts),
          "total:", sum(it["pts"] for it in ITEMS))


if __name__ == "__main__":
    main()
