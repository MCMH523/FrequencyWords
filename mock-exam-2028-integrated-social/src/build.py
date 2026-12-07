"""Build the exam booklet and the answer/explanation booklet as HTML.

python3 build.py <out_dir>
"""
import os
import sys
from collections import Counter

from items import ITEMS

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..")
KOR = ["ㄱ", "ㄴ", "ㄷ", "ㄹ"]
CIRC = ["①", "②", "③", "④", "⑤"]


def pts_label(p):
    return "2" if p == 2 else str(p)


# ───────────────────────── consistency checks ─────────────────────────
def check():
    for it in ITEMS:
        kind, *rest = it["choices"]
        an = it["analysis"]
        if kind == "bogi":
            stmts, opts = rest
            assert len(stmts) == 4 and len(opts) == 5, it["num"]
            truth = ", ".join(k for k, ok, _ in an if ok)
            assert [k for k, _, _ in an] == KOR, it["num"]
            assert opts[it["answer"] - 1] == truth, (it["num"], opts[it["answer"] - 1], truth)
            assert opts.count(truth) == 1, it["num"]
        else:
            (stmts,) = rest
            assert len(stmts) == 5, it["num"]
            trues = [i for i, (_, ok, _) in enumerate(an) if ok]
            assert trues == [it["answer"] - 1], (it["num"], trues)
    pos = Counter(it["answer"] for it in ITEMS)
    pts = Counter(it["pts"] for it in ITEMS)
    assert all(pos[k] == 5 for k in range(1, 6)), pos
    assert pts[1.5] == 8 and pts[2] == 9 and pts[2.5] == 8, pts
    return pos, pts


# ───────────────────────── exam booklet ─────────────────────────
def render_choices(it):
    kind, *rest = it["choices"]
    if kind == "bogi":
        stmts, opts = rest
        bogi = "".join(f'<p class="hang"><span class="k">{KOR[i]}.</span> {s}</p>' for i, s in enumerate(stmts))
        bogi = f'<div class="bogi"><div class="bogi-t">&lt;보 기&gt;</div>{bogi}</div>'
        top = "".join(f'<span>{CIRC[i]} {o}</span>' for i, o in enumerate(opts[:3]))
        bot = "".join(f'<span>{CIRC[i + 3]} {o}</span>' for i, o in enumerate(opts[3:]))
        return bogi + f'<div class="opts grid"><div class="row">{top}</div><div class="row">{bot}</div></div>'
    (stmts,) = rest
    return '<div class="opts list">' + "".join(
        f'<p class="hang2"><span class="c">{CIRC[i]}</span> {s}</p>' for i, s in enumerate(stmts)) + "</div>"


def render_item(it):
    mark = "" if it["pts"] == 2 else f' <span class="pt">[{pts_label(it["pts"])}점]</span>'
    return (f'<div class="item" id="q{it["num"]}"><p class="stem"><span class="no">{it["num"]}.</span>'
            f'{it["stem"]}{mark}</p>{it["body"]}{render_choices(it)}</div>')


EXAM_CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { background: #8a8a8a; font-family: "Noto Serif CJK KR", "NanumMyeongjo", serif; font-size: 9.1pt; line-height: 1.53; color: #000;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; word-break: keep-all; overflow-wrap: anywhere; }
#book { display: flex; flex-direction: column; align-items: center; gap: 8mm; padding: 8mm 0; }
@media print { body { background: #fff; } #book { gap: 0; padding: 0; } }
.page { width: 210mm; height: 297mm; background: #fff; padding: 9mm 12mm 7mm; display: flex; flex-direction: column; position: relative;
  break-after: page; overflow: hidden; box-shadow: 0 1mm 4mm rgba(0,0,0,.35); }
@media print { .page { box-shadow: none; } }
.page:last-child { break-after: auto; }
.sans { font-family: "Noto Sans CJK KR", "NanumGothic", sans-serif; }

/* first-page header */
.h1-top { text-align: center; font-family: "Noto Sans CJK KR", sans-serif; font-size: 10.5pt; font-weight: 700; letter-spacing: .5pt; }
.h1-row { display: flex; align-items: center; justify-content: space-between; margin-top: 2.5mm; }
.period { border: 1.2pt solid #000; padding: 1.2mm 3mm; font-family: "Noto Sans CJK KR", sans-serif; font-weight: 700; font-size: 11pt; }
.title { text-align: center; flex: 1; }
.title .t1 { font-family: "Noto Sans CJK KR", sans-serif; font-weight: 900; font-size: 25pt; letter-spacing: 2pt; line-height: 1.1; }
.title .t2 { display: inline-block; margin-top: 1.2mm; border: 1pt solid #000; border-radius: 4mm; padding: .3mm 5mm; font-family: "Noto Sans CJK KR", sans-serif; font-weight: 700; font-size: 11.5pt; }
.ids { font-family: "Noto Sans CJK KR", sans-serif; font-size: 8.5pt; display: grid; grid-template-columns: auto auto; gap: 1.2mm 2mm; align-items: center; }
.ids .cell { border: .8pt solid #000; height: 6mm; }
.ids .name { width: 26mm; }
.ids .num { display: flex; }
.ids .num span { width: 4.2mm; height: 6mm; border: .8pt solid #000; margin-right: -.8pt; display: inline-block; }
.ids .num i { width: 3mm; text-align: center; font-style: normal; line-height: 6mm; }
.rule2 { border-top: 2.2pt solid #000; border-bottom: .8pt solid #000; height: 2.2mm; margin: 2.5mm 0 2mm; }
.notice { font-size: 8.3pt; line-height: 1.5; margin-bottom: 2mm; font-family: "Noto Sans CJK KR", sans-serif; }
.notice p { margin: 0; }

/* other-page header */
.hdr { display: flex; align-items: flex-end; justify-content: space-between; font-family: "Noto Sans CJK KR", sans-serif; padding-bottom: 1.2mm; }
.hdr .pn { border: 1.1pt solid #000; min-width: 8mm; text-align: center; font-weight: 700; font-size: 11pt; padding: 0 1.5mm; }
.hdr .ht { font-weight: 900; font-size: 15pt; letter-spacing: 1pt; }
.hdr .hs { border: .9pt solid #000; border-radius: 3mm; padding: 0 3mm; font-size: 9pt; font-weight: 700; }
.hdr .side { display: flex; align-items: center; gap: 3mm; }
.hdr-rule { border-top: 2pt solid #000; border-bottom: .7pt solid #000; height: 1.8mm; margin-bottom: 3mm; }

.cols { flex: 1; display: flex; min-height: 0; }
.col { width: 50%; display: flex; flex-direction: column; overflow: hidden; }
.col.l { padding-right: 4.5mm; border-right: .8pt solid #000; }
.col.r { padding-left: 4.5mm; }
.col.spread { justify-content: space-between; }
.foot { height: 6mm; display: flex; align-items: flex-end; justify-content: center; font-family: "Noto Sans CJK KR", sans-serif; font-size: 8.5pt; }
.foot .pnum { border-top: .6pt solid #000; padding: 0 6mm; }

/* items */
.item { padding-bottom: 5.5mm; }
.stem { margin: 0 0 1.6mm; padding-left: 5.2mm; text-indent: -5.2mm; }
.stem .no { font-family: "Noto Sans CJK KR", sans-serif; font-weight: 700; display: inline-block; min-width: 5.2mm; text-indent: 0; }
.stem .pt { font-family: "Noto Sans CJK KR", sans-serif; font-size: 8.6pt; font-weight: 700; white-space: nowrap; }
.box { border: .7pt solid #000; padding: 1.6mm 2.4mm; margin: 1.2mm 0 1.8mm; }
.box p { margin: .3mm 0; }
.box .bx-h { font-weight: 700; margin-top: .8mm; }
.box .center { text-align: center; }
p.hang { padding-left: 4.4mm; text-indent: -4.4mm; margin: .4mm 0; }
.dialog p.hang { padding-left: 7mm; text-indent: -7mm; }
.fig-wrap { margin: 1.2mm 0 1.6mm; text-align: center; }
.fig-wrap svg { width: 100%; height: auto; display: block; }
.fig-wrap.narrow svg { width: 66%; margin: 0 auto; }
table.t { width: 100%; border-collapse: collapse; margin: 1.2mm 0 1.2mm; font-size: 8.7pt; line-height: 1.42; }
table.t th, table.t td { border: .6pt solid #000; padding: .9mm 1.2mm; text-align: center; vertical-align: middle; }
table.t th { font-weight: 700; font-family: "Noto Sans CJK KR", sans-serif; font-size: 8.3pt; }
table.t td.l { text-align: left; }
table.t td.c { text-align: center; }
table.t.left td { text-align: left; }
table.t.left td.c { text-align: center; }
table.t.small { font-size: 8.2pt; }
table.t.yn td:not(.l), table.t .nw { white-space: nowrap; width: 1%; }
table.t.yn td.l { width: auto; }
.tbl-cap { text-align: center; margin: 1.2mm 0 0; font-size: 8.8pt; }
.unit { text-align: right; font-size: 7.8pt; margin: -1mm 0 1mm; }
.note { font-size: 7.9pt; line-height: 1.45; margin: .6mm 0 1.4mm; }
.bogi { border: .7pt solid #000; padding: 2.6mm 2.4mm 1.4mm; margin: 3mm 0 1.6mm; position: relative; }
.bogi-t { position: absolute; top: -2.3mm; left: 50%; transform: translateX(-50%); background: #fff; padding: 0 2mm; font-size: 8.6pt; line-height: 1.2; font-family: "Noto Sans CJK KR", sans-serif; letter-spacing: 1pt; }
.bogi p.hang { padding-left: 4.6mm; text-indent: -4.6mm; }
.bogi .k { display: inline-block; width: 4.6mm; text-indent: 0; }
.opts.grid .row { display: grid; grid-template-columns: repeat(3, 1fr); }
.opts.grid .row span { white-space: nowrap; }
.opts.list p.hang2 { margin: .5mm 0; padding-left: 4.4mm; text-indent: -4.4mm; }
.opts.list .c { display: inline-block; width: 4.4mm; text-indent: 0; }

/* flowcharts */
.flow { margin: 1.5mm 0 2mm; font-size: 8.5pt; line-height: 1.38; }
.flow .fr { display: flex; align-items: center; }
.flow .fq { flex: 1; border: .7pt solid #000; padding: 1mm 2mm; text-align: center; }
.flow .fa { width: 11mm; position: relative; height: 0; border-top: .7pt solid #000; margin-left: 0; }
.flow .fa::after { content: ""; position: absolute; right: -.4mm; top: -1.3mm; border-left: 2mm solid #000; border-top: 1.2mm solid transparent; border-bottom: 1.2mm solid transparent; }
.flow .fa span { position: absolute; left: 0; right: 0; bottom: .6mm; text-align: center; font-size: 8pt; }
.flow .fc { width: 6.6mm; height: 6.6mm; border: .7pt solid #000; border-radius: 50%; text-align: center; line-height: 6.2mm; font-weight: 700; font-family: "Noto Sans CJK KR", sans-serif; margin-left: .8mm; flex: none; }
.flow .fd { width: calc(100% - 18.4mm); height: 5.2mm; position: relative; }
.flow .fd::before { content: ""; position: absolute; left: 50%; top: 0; bottom: .2mm; border-left: .7pt solid #000; }
.flow .fd::after { content: ""; position: absolute; left: calc(50% - 1.2mm); bottom: -.4mm; border-top: 2mm solid #000; border-left: 1.2mm solid transparent; border-right: 1.2mm solid transparent; }
.flow .fd span { position: absolute; left: calc(50% + 1.8mm); top: .4mm; font-size: 8pt; }
.flow .fq-none { flex: 1; display: flex; justify-content: center; }
.flow .fq-none .fc { margin-left: 0; }
.flow .fa-none { width: 11mm; } .flow .fc-none { width: 7.4mm; }
.cap { display: flex; align-items: center; padding-top: 8.5mm; margin: 1mm 0 5mm; font-size: 8.8pt; }
.cap .cb { border: .7pt solid #000; padding: .8mm 2.4mm; flex: none; }
.cap .ca { flex: 1; height: 0; border-top: .7pt solid #000; position: relative; margin: 0 2.2mm 0 1mm; }
.cap .ca::after { content: ""; position: absolute; right: -1.6mm; top: -1.3mm; border-left: 2mm solid #000; border-top: 1.2mm solid transparent; border-bottom: 1.2mm solid transparent; }
.cap .ca i { position: absolute; left: -2mm; right: -2mm; bottom: 1mm; text-align: center; font-style: normal; font-size: 8pt; line-height: 1.25; }

.endnote { margin-top: 2mm; border: .8pt solid #000; padding: 2mm 3mm; font-family: "Noto Sans CJK KR", sans-serif; font-size: 8.6pt; }
.endnote b { display: block; margin-bottom: .6mm; }
.disclaimer { font-size: 7.3pt; line-height: 1.4; color: #333; margin-top: .8mm !important; }
"""

PAGINATE_JS = r"""
function makePage(n){
  const p = document.createElement('div'); p.className = 'page';
  if (n === 1) {
    p.innerHTML = document.getElementById('first-header').innerHTML;
  } else {
    const even = n % 2 === 0;
    const pn = `<span class="pn">${n}</span>`;
    const title = `<span class="ht">사회탐구 영역</span><span class="hs">통합사회</span>`;
    p.innerHTML = `<div class="hdr">${even ? `<div class="side">${pn}${title}</div><div></div>` : `<div></div><div class="side">${title}${pn}</div>`}</div><div class="hdr-rule"></div>`;
  }
  const cols = document.createElement('div'); cols.className = 'cols';
  cols.innerHTML = '<div class="col l"></div><div class="col r"></div>';
  p.appendChild(cols);
  const f = document.createElement('div'); f.className = 'foot';
  f.innerHTML = `<span class="pnum">${n}</span>`;
  p.appendChild(f);
  return p;
}
function fits(col){ return col.scrollHeight <= col.clientHeight + 1; }
function paginate(){
  const src = document.getElementById('src');
  const nodes = Array.from(src.children);
  const book = document.getElementById('book');
  let n = 0, cols = [], ci = 0;
  const used = [];
  function newPage(){ n++; const p = makePage(n); book.appendChild(p); cols = Array.from(p.querySelectorAll('.col')); ci = 0; used.push(...cols); }
  newPage();
  for (const node of nodes) {
    for (;;) {
      const col = cols[ci];
      col.appendChild(node);
      if (fits(col) || col.children.length === 1) break;
      col.removeChild(node);
      ci++; if (ci >= cols.length) newPage();
    }
  }
  // spread items vertically in every filled column except the final one
  const filled = used.filter(c => c.children.length > 0);
  filled.slice(0, -1).forEach(c => { if (c.children.length > 1) c.classList.add('spread'); });
  src.remove();
  document.getElementById('first-header').remove();
  window.__pages = n; window.__ready = true;
}
document.fonts.ready.then(() => requestAnimationFrame(() => paginate()));
"""


def exam_html():
    first_header = """
<div class="h1-top">2028학년도 대학수학능력시험 대비 모의고사 문제지</div>
<div class="h1-row">
  <div class="period">제 4 교시</div>
  <div class="title"><div class="t1">사회탐구 영역</div><div class="t2">통합사회</div></div>
  <div class="ids">
    <span>성명</span><span class="cell name"></span>
    <span>수험 번호</span><span class="num"><span></span><span></span><span></span><span></span><span></span><span></span><i>–</i><span></span><span></span></span>
  </div>
</div>
<div class="rule2"></div>
<div class="notice">
<p>◦ 문제지의 해당란에 성명과 수험 번호를 정확히 쓰시오.</p>
<p>◦ 답안지의 해당란에 성명과 수험 번호를 쓰고, 또 수험 번호를 정확히 표기하시오.</p>
<p>◦ 문항에 따라 배점이 다릅니다. 1.5점, 2.5점 문항에는 점수가 표시되어 있습니다. 점수 표시가 없는 문항은 모두 2점입니다. (25문항 · 40분 · 50점 만점)</p>
<p class="disclaimer">※ 이 문제지는 2022 개정 교육과정 ‘통합사회1’, ‘통합사회2’ 범위에서 2028학년도 수능 체제에 맞추어 제작한 모의고사로, 한국교육과정평가원의 공식 문제지가 아닙니다. 국가명을 밝히지 않은 통계는 실제 자료를 재구성하거나 가상으로 구성한 것입니다.</p>
</div>"""
    body = "\n".join(render_item(it) for it in ITEMS)
    end = """<div class="endnote"><b>※ 확인 사항</b>◦ 답안지의 해당란에 필요한 내용을 정확히 기입(표기)했는지 확인하시오.</div>"""
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>2028학년도 수능 대비 모의고사 — 사회탐구 영역(통합사회) 문제지</title>
<style>{EXAM_CSS}</style></head>
<body>
<div id="first-header" hidden>{first_header}</div>
<div id="book"></div>
<div id="src" style="position:absolute;left:-9999px;top:0;width:88mm">{body}<div class="tail">{end}</div></div>
<script>{PAGINATE_JS}</script>
</body></html>"""


# ───────────────────────── answer booklet ─────────────────────────
ANS_CSS = r"""
@page { size: A4; margin: 14mm 14mm 14mm; }
* { box-sizing: border-box; }
body { font-family: "Noto Sans CJK KR", "NanumGothic", sans-serif; font-size: 9.4pt; line-height: 1.6; color: #111; margin: 0;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; word-break: keep-all; overflow-wrap: anywhere; }
.wrap { max-width: 182mm; margin: 0 auto; padding: 6mm 0; }
@media print { .wrap { padding: 0; } }
h1 { font-size: 17pt; margin: 0 0 1mm; letter-spacing: .5pt; }
.sub { color: #444; margin: 0 0 5mm; font-size: 9.6pt; }
h2 { font-size: 12pt; border-bottom: 1.4pt solid #111; padding-bottom: 1mm; margin: 7mm 0 3mm; }
table { width: 100%; border-collapse: collapse; font-size: 8.8pt; }
th, td { border: .6pt solid #555; padding: 1.2mm 1.6mm; vertical-align: middle; }
th { background: #eee; font-weight: 700; }
table.key td, table.key th { text-align: center; }
table.key td.ans { font-size: 11pt; font-weight: 700; }
table.plan td { text-align: left; }
table.plan td.c { text-align: center; white-space: nowrap; }
.summary { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; margin: 3mm 0 0; }
.summary div { border: .6pt solid #999; padding: 2mm 3mm; font-size: 8.8pt; }
.summary b { display: block; font-size: 9.4pt; margin-bottom: .6mm; }
.q { break-inside: avoid; border: .6pt solid #bbb; border-radius: 1.5mm; padding: 3mm 4mm; margin: 0 0 3.5mm; }
.q-h { display: flex; justify-content: space-between; align-items: baseline; gap: 4mm; border-bottom: .6pt solid #ccc; padding-bottom: 1.2mm; margin-bottom: 1.6mm; }
.q-h .n { font-size: 11pt; font-weight: 800; }
.q-h .a { font-size: 11pt; font-weight: 800; }
.q-h .meta { color: #444; font-size: 8.4pt; flex: 1; }
.q p { margin: .8mm 0; }
.lab { display: inline-block; font-weight: 700; background: #111; color: #fff; font-size: 7.8pt; padding: 0 1.6mm; border-radius: .8mm; margin-right: 1.6mm; }
ul.an { list-style: none; padding: 0; margin: 1mm 0 0; }
ul.an li { padding-left: 13mm; text-indent: -13mm; margin: .6mm 0; }
.ok { font-weight: 700; }
.mk { display: inline-block; width: 13mm; text-indent: 0; }
.foot-note { color: #444; font-size: 8.4pt; margin-top: 6mm; }
"""


def answers_html(pos, pts):
    key_rows = []
    for half in (ITEMS[:13], ITEMS[13:]):
        nums = "".join(f"<th>{it['num']}</th>" for it in half)
        ans = "".join(f"<td class='ans'>{CIRC[it['answer'] - 1]}</td>" for it in half)
        sc = "".join(f"<td>{pts_label(it['pts'])}</td>" for it in half)
        pad = "" if len(half) == 13 else "<th></th>" * (13 - len(half))
        padd = "" if len(half) == 13 else "<td></td>" * (13 - len(half))
        key_rows.append(f"<tr><th>문항</th>{nums}{pad}</tr><tr><th>정답</th>{ans}{padd}</tr><tr><th>배점</th>{sc}{padd}</tr>")
    key = "<table class='key'>" + "".join(key_rows) + "</table>"

    plan_rows = "".join(
        f"<tr><td class='c'>{it['num']}</td><td class='c'>{it['subj']}</td><td>{it['unit']}</td>"
        f"<td>{it['std']}</td><td>{it['content']}</td><td>{it['kind']}</td>"
        f"<td class='c'>{pts_label(it['pts'])}</td><td class='c'>{CIRC[it['answer'] - 1]}</td></tr>"
        for it in ITEMS)
    plan = ("<table class='plan'><tr><th>번호</th><th>과목</th><th>단원</th><th>관련 성취기준</th><th>핵심 내용</th>"
            f"<th>문항 유형</th><th>배점</th><th>정답</th></tr>{plan_rows}</table>")

    n1 = sum(1 for it in ITEMS if it["subj"] == "통합사회1")
    n2 = len(ITEMS) - n1
    n_int = sum(1 for it in ITEMS if "통합형" in it["kind"] or it["std"].count("[") > 1)
    summary = f"""<div class="summary">
<div><b>문항 구성</b>통합사회1 {n1}문항 · 통합사회2 {n2}문항<br>두 단원 이상을 묶은 통합형 문항 {n_int}문항</div>
<div><b>배점 구성</b>1.5점 {pts[1.5]}문항 · 2점 {pts[2]}문항 · 2.5점 {pts[2.5]}문항<br>총 50점 · 시험 시간 40분</div>
<div><b>정답 분포</b>{' · '.join(f'{CIRC[k - 1]} {pos[k]}개' for k in range(1, 6))}</div>
</div>"""

    qs = []
    for it in ITEMS:
        lis = "".join(
            f"<li><span class='mk'>{lab} {'(○)' if ok else '(×)'}</span>{'<span class=ok>' if ok else ''}{txt}{'</span>' if ok else ''}</li>"
            for lab, ok, txt in it["analysis"])
        qs.append(f"""<div class="q">
<div class="q-h"><span class="n">{it['num']}번</span><span class="meta">{it['subj']} · {it['unit']} · {it['std']} · {pts_label(it['pts'])}점</span><span class="a">정답 {CIRC[it['answer'] - 1]}</span></div>
<p><span class="lab">출제 의도</span>{it['intent']}</p>
<p><span class="lab">해설</span>{it['explain']}</p>
<ul class="an">{lis}</ul>
</div>""")

    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>2028학년도 수능 대비 모의고사 — 통합사회 정답 및 해설</title>
<style>{ANS_CSS}</style></head>
<body><div class="wrap">
<h1>2028학년도 대학수학능력시험 대비 모의고사</h1>
<p class="sub">사회탐구 영역(통합사회) · 정답 및 해설 · 2022 개정 교육과정 통합사회1·2 범위</p>
<h2>정답표</h2>
{key}
{summary}
<h2>출제 설계표(이원목적분류표)</h2>
{plan}
<h2>문항별 해설</h2>
<p class='sub'>(○)는 옳은 진술, (×)는 옳지 않은 진술입니다. 선택지형 문항은 (○) 진술이 정답이고, &lt;보기&gt;형 문항은 (○) 진술의 조합이 정답입니다.</p>
{''.join(qs)}
<p class="foot-note">※ 성취기준 코드는 2022 개정 교육과정(교육부 고시 제2022-33호) 사회과 ‘통합사회1’, ‘통합사회2’의 체계를 따른 것입니다. ‘국가명을 밝히지 않은 통계’는 실제 자료를 바탕으로 재구성하거나 가상으로 구성한 것입니다. 이 모의고사는 한국교육과정평가원의 공식 문제지가 아닙니다.</p>
</div></body></html>"""


if __name__ == "__main__":
    pos, pts = check()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "exam.html"), "w", encoding="utf-8") as f:
        f.write(exam_html())
    with open(os.path.join(OUT, "answers.html"), "w", encoding="utf-8") as f:
        f.write(answers_html(pos, pts))
    print("answer positions:", dict(sorted(pos.items())), "points:", dict(pts))
    print("key:", " ".join(f"{it['num']}{CIRC[it['answer'] - 1]}" for it in ITEMS))
