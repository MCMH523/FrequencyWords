// 문제지(B4 6면)와 정답·해설지(A4)를 HTML로 조판한 뒤 PDF로 출력한다.
//   node build.mjs            → PDF 생성
//   node build.mjs --preview  → PDF + 쪽별 PNG 미리보기(preview/)
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';
import { questions } from './src/questions.mjs';

const require = createRequire(import.meta.url);
const ROOT = path.dirname(fileURLToPath(import.meta.url));
const PREVIEW = process.argv.includes('--preview');

const TITLE_TOP = '2028학년도 대학수학능력시험 대비 모의고사 문제지';
const AREA = '과학탐구 영역';
const SUBJECT = '통합과학';
const EXAM_PDF = '2028학년도_수능_통합과학_모의고사_문제지.pdf';
const ANS_PDF = '2028학년도_수능_통합과학_모의고사_정답및해설.pdf';

// 쪽·단 배치: [왼쪽 단 문항들, 오른쪽 단 문항들]
const LAYOUT = [
  [[1, 2, 3], [4, 5]],
  [[6, 7], [8, 9]],
  [[10, 11], [12, 13]],
  [[14, 15], [16, 17]],
  [[18, 19], [20, 21]],
  [[22, 23], [24, 25]],
];

// <보기> 진위(정답 검증용)
const TRUTH = { 4:'ㄱㄷ', 6:'ㄴㄷ', 7:'ㄱㄴ', 8:'ㄱㄴㄷ', 9:'ㄱㄴ', 10:'ㄱ', 12:'ㄴㄷ', 13:'ㄱㄴ', 15:'ㄷ', 16:'ㄴ',
  17:'ㄴㄷ', 18:'ㄱㄷ', 19:'ㄴㄷ', 20:'ㄴ', 21:'ㄱㄷ', 22:'ㄴ', 23:'ㄱㄷ', 24:'ㄷ', 25:'ㄱㄴ' };

const CIRC = ['①', '②', '③', '④', '⑤'];
const byNo = new Map(questions.map((q) => [q.n, q]));

/* ───────────── 검증 ───────────── */
function verify() {
  const errs = [];
  if (questions.length !== 25) errs.push(`문항 수 ${questions.length}`);
  const total = questions.reduce((a, q) => a + q.pts, 0);
  if (total !== 50) errs.push(`총점 ${total}`);
  const dist = [0, 0, 0, 0, 0];
  for (const q of questions) {
    dist[q.ans - 1]++;
    if (q.bogi) {
      const key = q.choices[q.ans - 1].replace(/[,\s]/g, '');
      if (key !== TRUTH[q.n]) errs.push(`${q.n}번 정답 불일치: 선택지 ${key} / 진위 ${TRUTH[q.n]}`);
      if (q.choices.filter((c) => c.replace(/[,\s]/g, '') === TRUTH[q.n]).length !== 1) errs.push(`${q.n}번 정답 유일성`);
    }
  }
  const placed = LAYOUT.flat(2);
  if (placed.join() !== questions.map((q) => q.n).join()) errs.push('배치 순서 오류');
  const pts = { 1.5: 0, 2: 0, 2.5: 0 };
  for (const q of questions) pts[q.pts]++;
  console.log(`정답 분포 ①~⑤: ${dist.join(', ')} | 배점 1.5/2/2.5점: ${pts[1.5]}/${pts[2]}/${pts[2.5]}문항 | 총점 ${total}`);
  console.log(`정답: ${questions.map((q) => q.ans).join('')}`);
  if (errs.length) throw new Error(errs.join('\n'));
}

// 물결표(～)는 가운데 높이로 그려지는 글꼴로 바꾸고, 앞뒤에서 줄이 나뉘지 않게 한다.
// 로마 숫자(Ⅰ～Ⅳ)는 전각 글리프의 좌우 여백을 줄인다. 두 처리 모두 SVG 안의 글자는 건드리지 않는다.
const tilde = (h) =>
  h
    .split(/(<svg[\s\S]*?<\/svg>)/)
    .map((part) =>
      part.startsWith('<svg')
        ? part
        : part
            .replaceAll('～', '&#8288;<span class="td">～</span>&#8288;')
            .replace(/[ⅠⅡⅢⅣ]/g, (m) => `<span class="rn">${m}</span>`)
    )
    .join('');

/* ───────────── 문항 → HTML ───────────── */
function renderQuestion(q) {
  const pts = q.pts === 2 ? '' : ` <span class="pts">[${q.pts}점]</span>`;
  let h = `<div class="q" id="q${q.n}"><div class="qno">${q.n}.</div><div class="qbody">`;
  h += `<p class="intro">${q.intro}</p>`;
  if (q.mat) h += `<div class="mat">${q.mat}</div>`;
  h += `<p class="ask">${q.ask}${pts}</p>`;
  if (q.bogi) {
    h += `<div class="bogi"><div class="bogi-t">&lt;보 기&gt;</div>${q.bogi
      .map((b, i) => `<div class="bi"><span>${'ㄱㄴㄷㄹ'[i]}.</span><span>${b}</span></div>`)
      .join('')}</div>`;
  }
  if (q.statements) {
    h += `<div class="schoices">${q.statements
      .map((s, i) => `<div class="sc"><span>${CIRC[i]}</span><span>${s}</span></div>`)
      .join('')}</div>`;
  } else if (q.choiceTable) {
    const ct = q.choiceTable;
    h += `<table class="ct"><tr><td></td>${ct.head.map((x) => `<td><span class="ul">${x}</span></td>`).join('')}</tr>${ct.rows
      .map((r, i) => `<tr><td>${CIRC[i]}</td>${r.map((x) => `<td>${x}</td>`).join('')}</tr>`)
      .join('')}</table>`;
  } else {
    h += `<div class="choices">${q.choices.map((c, i) => `<span class="c">${CIRC[i]} ${c}</span>`).join('')}</div>`;
  }
  h += '</div></div>';
  return tilde(h);
}

const fontLinks = [
  'nanum-myeongjo/400.css', 'nanum-myeongjo/700.css', 'nanum-myeongjo/800.css',
  'noto-serif-kr/400.css', 'noto-serif-kr/700.css',
  'noto-sans-kr/400.css', 'noto-sans-kr/500.css', 'noto-sans-kr/700.css',
]
  .map((f) => `<link rel="stylesheet" href="node_modules/@fontsource/${f}">`)
  .join('\n');

const BASE_CSS = `
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: 'Nanum Myeongjo', 'Noto Serif KR', 'Liberation Serif', serif;
  color: #000; -webkit-print-color-adjust: exact; print-color-adjust: exact;
}
.sans { font-family: 'Noto Sans KR', sans-serif; }
.v { font-family: 'Liberation Serif', 'Times New Roman', serif; font-style: italic; font-size: 1.07em; }
.td { font-family: 'Noto Serif KR', serif; }
.rn { font-family: 'Noto Serif KR', serif; margin: 0 -0.13em; }
.tb + .bul { margin-top: 1.4mm; }
.ul { text-decoration: underline; text-underline-offset: 2.5px; text-decoration-thickness: 0.6px; }
sub, sup { font-size: 0.68em; line-height: 0; }
p { margin: 0; }
svg.fig { max-width: 100%; height: auto; vertical-align: top; }
`;

const EXAM_CSS = `
@page { size: 257mm 364mm; margin: 0; }
body { font-size: 10.3pt; line-height: 1.6; }
.page {
  width: 257mm; height: 364mm; padding: 11mm 14mm 9mm; display: flex; flex-direction: column;
  page-break-after: always; break-after: page; overflow: hidden; position: relative; background: #fff;
}
.page:last-child { page-break-after: auto; break-after: auto; }

/* 1면 머리 */
.hd1-top { text-align: center; font-size: 12.5pt; letter-spacing: 0.02em; font-weight: 700; }
.hd1-main { display: flex; align-items: center; justify-content: space-between; margin-top: 2.2mm; }
.period { border: 1pt solid #000; border-radius: 3.2mm; padding: 1mm 4.2mm 1.3mm; font-size: 13pt; font-weight: 700; width: 34mm; text-align: center; }
.area { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 25pt; letter-spacing: 0.04em; line-height: 1.2; }
.area .subj { font-size: 17pt; letter-spacing: 0; margin-left: 1mm; }
.pgbox1 { width: 34mm; text-align: right; }
.pgbox1 span { display: inline-block; font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 22pt; line-height: 1; border: 1pt solid #000; padding: 1.4mm 4mm 2mm; }
.idrow { display: flex; justify-content: center; align-items: center; gap: 12mm; margin-top: 3.2mm; font-size: 11pt; }
.idf { display: flex; align-items: center; gap: 2.5mm; }
.namebox { display: inline-block; width: 42mm; height: 8.4mm; border: 0.7pt solid #000; }
.numbox { display: inline-flex; }
.numbox i { display: inline-block; width: 7mm; height: 8.4mm; border: 0.7pt solid #000; border-left-width: 0; }
.numbox i:first-child { border-left-width: 0.7pt; }
.numbox b { display: inline-block; width: 5mm; text-align: center; font-weight: 400; line-height: 8.4mm; }
.notes { border-top: 1.6pt solid #000; border-bottom: 0.7pt solid #000; margin-top: 3.2mm; padding: 1.6mm 2mm 1.7mm; font-size: 9.3pt; line-height: 1.55; }
.notes div { display: flex; }
.notes div span:first-child { flex: 0 0 1.3em; }

/* 2면 이후 머리 */
.hd { display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 1.6pt solid #000; padding-bottom: 1.6mm; }
.hd .side { width: 40mm; font-size: 11.5pt; font-weight: 700; display: flex; align-items: flex-end; }
.hd .side.r { justify-content: flex-end; }
.hd .num { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 19pt; line-height: 1; }
.hd .c { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 17pt; letter-spacing: 0.06em; line-height: 1.15; }
.hd .sj { font-size: 11.5pt; }

/* 본문 2단 */
.cols { flex: 1; display: flex; min-height: 0; margin-top: 3.4mm; }
.col { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; padding-right: 5.2mm; }
.col + .col { border-left: 0.6pt solid #000; padding-left: 5.2mm; padding-right: 0; }
.sp { flex: 1 1 0; min-height: 5mm; }
.sp.last { flex-grow: 1.2; min-height: 2mm; }

/* 꼬리 */
.ft { display: flex; justify-content: center; align-items: center; margin-top: 2.2mm; position: relative; height: 7mm; }
.ft .pg { display: inline-flex; border: 0.7pt solid #000; font-family: 'Noto Sans KR', sans-serif; font-size: 9.5pt; line-height: 1; }
.ft .pg span { padding: 1.3mm 3mm 1.5mm; }
.ft .pg span + span { border-left: 0.7pt solid #000; }
.ft .note { position: absolute; left: 0; bottom: 0.6mm; font-size: 7.6pt; color: #333; font-family: 'Noto Sans KR', sans-serif; }
.ft .note.r { left: auto; right: 0; }

/* 문항 */
.q { display: flex; align-items: flex-start; flex: 0 0 auto; }
.qno { flex: 0 0 8.8mm; font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 11.6pt; line-height: 1.42; }
.qbody { flex: 1; min-width: 0; }
.intro, .ask { text-align: justify; word-break: break-all; }
.mat { margin: 1.8mm 0 1.6mm; }
.pts { white-space: nowrap; }
.figc { text-align: center; margin: 1.2mm 0; line-height: 0; }
.box { border: 0.6pt solid #000; padding: 1.9mm 2.6mm 2mm; text-align: justify; word-break: break-all; }
.box::after { content: ''; display: block; clear: both; }
.exp-h { margin-top: 0.4mm; }
.exp-h:not(:first-child) { margin-top: 1.2mm; }
.step, .bul, .bi, .sc { display: flex; text-align: justify; word-break: break-all; }
.step > span:first-child { flex: 0 0 2.25em; }
.bul > span:first-child { flex: 0 0 1.3em; }
.step > span:last-child, .bul > span:last-child, .bi > span:last-child, .sc > span:last-child { flex: 1; min-width: 0; }
.exp-row { display: flex; align-items: center; gap: 1mm; }
.exp-row > div { flex: 1; min-width: 0; }
.exp-row .step { text-align: left; }
.exp-row svg { flex: 0 0 auto; }
.floatfig { float: right; margin: 0.6mm 0 0.6mm 2.4mm; text-align: center; line-height: 0; }
.floatfig .cap { font-size: 8.6pt; line-height: 1.4; }
.tb { border-collapse: collapse; width: 100%; margin: 1.3mm 0 0.4mm; font-size: 9.5pt; text-align: center; line-height: 1.38; word-break: keep-all; }
.tb th, .tb td { border: 0.5pt solid #000; padding: 1.15mm 1mm 1.2mm; font-weight: 400; }
.mat > .tb { margin-top: 0; }
.bogi { border: 0.6pt solid #000; position: relative; margin: 4.3mm 0 2.6mm; padding: 3mm 2.6mm 1.7mm; }
.bogi-t { position: absolute; top: -0.82em; left: 50%; transform: translateX(-50%); background: #fff; padding: 0 2.4mm; font-size: 9.8pt; white-space: nowrap; letter-spacing: 0.08em; }
.bi > span:first-child { flex: 0 0 1.75em; }
.choices { display: flex; justify-content: space-between; padding-right: 5mm; }
.choices .c { white-space: nowrap; }
.schoices { margin-top: 1.4mm; }
.sc > span:first-child { flex: 0 0 1.6em; }
.ct { border-collapse: collapse; margin: 1.4mm 0 0 0; }
.ct td { padding: 0 5.5mm 0 0; text-align: center; line-height: 1.62; }
.ct td:first-child { padding-right: 3.4mm; }

/* 대화 */
.dlg { display: flex; justify-content: space-between; align-items: stretch; gap: 2.4mm; margin: 2mm 0 0.6mm; }
.dlg-item { flex: 1 1 0; min-width: 0; display: flex; flex-direction: column; align-items: center; }
.bubble { position: relative; width: 100%; flex: 1 0 auto; min-height: 17mm; border: 0.6pt solid #000; border-radius: 3mm; padding: 1.5mm 1.9mm 1.7mm; font-size: 9.3pt; line-height: 1.46; display: flex; align-items: center; word-break: keep-all; text-align: left; }
.bubble::after { content: ''; position: absolute; left: 50%; bottom: -1.45mm; width: 2.6mm; height: 2.6mm; background: #fff; border-right: 0.6pt solid #000; border-bottom: 0.6pt solid #000; transform: translateX(-50%) rotate(45deg); }
.stu { margin-top: 2.6mm; flex: 0 0 auto; }
.stu-name { font-size: 9.2pt; line-height: 1.3; margin-top: 0.5mm; }
.box + .dlg { margin-top: 2.6mm; }

/* 확인 사항 */
.confirm { flex: 0 0 auto; border-top: 0.6pt solid #000; padding-top: 1.6mm; font-size: 9.4pt; line-height: 1.55; }
.confirm .h { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; }
.confirm div { display: flex; }
.confirm div span:first-child { flex: 0 0 1.3em; }
`;

function numBoxes() {
  return `<span class="numbox">${'<i></i>'.repeat(5)}<b>―</b>${'<i></i>'.repeat(4)}</span>`;
}

function examHtml() {
  const total = LAYOUT.length;
  const pages = LAYOUT.map((cols, pi) => {
    const no = pi + 1;
    let head;
    if (no === 1) {
      head = `<div class="hd1">
        <div class="hd1-top">${TITLE_TOP}</div>
        <div class="hd1-main">
          <div class="period">제 4 교시</div>
          <div class="area">${AREA}<span class="subj">(${SUBJECT})</span></div>
          <div class="pgbox1"><span>1</span></div>
        </div>
        <div class="idrow">
          <div class="idf"><span>성명</span><span class="namebox"></span></div>
          <div class="idf"><span>수험 번호</span>${numBoxes()}</div>
        </div>
        <div class="notes">
          <div><span>○</span><span>문제지의 해당란에 성명과 수험 번호를 정확히 쓰시오.</span></div>
          <div><span>○</span><span>답안지의 해당란에 성명과 수험 번호를 쓰고, 또 수험 번호와 답을 정확히 표시하시오.</span></div>
          <div><span>○</span><span>문항에 따라 배점이 다릅니다. 1.5점 문항과 2.5점 문항에만 점수가 표시되어 있습니다. 점수 표시가 없는 문항은 모두 2점입니다.</span></div>
        </div>
      </div>`;
    } else if (no % 2 === 0) {
      head = `<div class="hd"><div class="side"><span class="num">${no}</span></div><div class="c">${AREA}</div><div class="side r"><span class="sj">(${SUBJECT})</span></div></div>`;
    } else {
      head = `<div class="hd"><div class="side"><span class="sj">(${SUBJECT})</span></div><div class="c">${AREA}</div><div class="side r"><span class="num">${no}</span></div></div>`;
    }
    const colHtml = cols
      .map((nums, ci) => {
        const isLastCol = no === total && ci === 1;
        const body = nums
          .map((n, k) => renderQuestion(byNo.get(n)) + `<div class="sp${k === nums.length - 1 ? ' last' : ''}"></div>`)
          .join('');
        const confirm = isLastCol
          ? `<div class="confirm"><div class="h">* 확인 사항</div><div><span>○</span><span>답안지의 해당란에 필요한 내용을 정확히 기입(표기)했는지 확인하시오.</span></div></div>`
          : '';
        return `<div class="col" data-col="${no}-${ci + 1}">${body}${confirm}</div>`;
      })
      .join('');
    const note = no === 1 || no === total
      ? `<span class="note${no % 2 === 0 ? '' : ' r'}">※ 2022 개정 교육과정 통합과학1·2 범위의 학습용 모의고사입니다.</span>`
      : '';
    return `<section class="page" data-page="${no}">${head}<div class="cols">${colHtml}</div>
      <div class="ft"><span class="pg"><span>${no}</span><span>${total}</span></span>${note}</div></section>`;
  }).join('\n');
  return `<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>${TITLE_TOP} - ${AREA}(${SUBJECT})</title>
${fontLinks}
<style>${BASE_CSS}${EXAM_CSS}</style></head><body>${pages}</body></html>`;
}

/* ───────────── 정답 및 해설 ───────────── */
const ANS_CSS = `
@page { size: A4; margin: 15mm 15mm 14mm; }
body { font-size: 9.4pt; line-height: 1.58; }
h1 { font-family: 'Noto Sans KR', sans-serif; font-size: 16pt; text-align: center; margin: 0; letter-spacing: 0.02em; }
.sub { text-align: center; font-family: 'Noto Sans KR', sans-serif; font-size: 11.5pt; font-weight: 500; margin: 1.2mm 0 4mm; }
h2 { font-family: 'Noto Sans KR', sans-serif; font-size: 11.5pt; margin: 6mm 0 2mm; border-bottom: 1.2pt solid #000; padding-bottom: 1mm; }
table { border-collapse: collapse; width: 100%; }
.key td, .key th { border: 0.5pt solid #000; text-align: center; padding: 1.1mm 0; font-size: 9.6pt; }
.key th { background: #eee; font-family: 'Noto Sans KR', sans-serif; font-weight: 500; font-size: 8.8pt; }
.key td.a { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 11pt; }
.info { font-size: 8.9pt; margin-top: 1.5mm; color: #222; }
.expl { columns: 2; column-gap: 8mm; column-rule: 0.4pt solid #999; }
.e { break-inside: avoid; margin-bottom: 2.6mm; text-align: justify; word-break: break-all; }
.e .h { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; font-size: 9.6pt; }
.e .h .u { font-weight: 400; font-size: 8.3pt; color: #333; margin-left: 1.5mm; }
.e .ans { font-family: 'Noto Sans KR', sans-serif; font-weight: 700; }
.scope td, .scope th { border: 0.5pt solid #000; padding: 0.55mm 1.6mm; font-size: 8.6pt; line-height: 1.36; }
.scope th { background: #eee; font-family: 'Noto Sans KR', sans-serif; font-weight: 500; }
.scope td.c { text-align: center; white-space: nowrap; }
.foot { margin-top: 4mm; font-size: 8.4pt; color: #333; font-family: 'Noto Sans KR', sans-serif; }
`;

function answersHtml() {
  const rows = [];
  for (let r = 0; r < 5; r++) {
    let head = '<tr>';
    let ans = '<tr>';
    let pts = '<tr>';
    head += '<th style="width:9%">문항</th>';
    ans += '<th>정답</th>';
    pts += '<th>배점</th>';
    for (let c = 0; c < 5; c++) {
      const q = questions[r * 5 + c];
      head += `<th>${q.n}</th>`;
      ans += `<td class="a">${CIRC[q.ans - 1]}</td>`;
      pts += `<td>${q.pts}</td>`;
    }
    rows.push(head + '</tr>' + ans + '</tr>' + pts + '</tr>');
  }
  // 한 줄에 25문항을 5문항씩 5단으로 배열
  let key = '<table class="key"><tr>';
  for (let c = 0; c < 5; c++) key += '<th>문항</th><th>정답</th><th>배점</th>';
  key += '</tr>';
  for (let r = 0; r < 5; r++) {
    key += '<tr>';
    for (let c = 0; c < 5; c++) {
      const q = questions[c * 5 + r];
      key += `<td>${q.n}</td><td class="a">${CIRC[q.ans - 1]}</td><td>${q.pts}</td>`;
    }
    key += '</tr>';
  }
  key += '</table>';
  const expl = questions
    .map(
      (q) => `<div class="e"><div class="h">${q.n}번 <span class="ans">정답 ${CIRC[q.ans - 1]}</span><span class="u">[${q.pts}점] ${q.topic}</span></div>${q.exp}</div>`
    )
    .join('');
  const scope = `<table class="scope"><tr><th style="width:8%">문항</th><th style="width:44%">과목 및 영역</th><th>평가 내용</th><th style="width:8%">배점</th></tr>${questions
    .map((q) => `<tr><td class="c">${q.n}</td><td>${q.unit}</td><td>${q.topic}</td><td class="c">${q.pts}</td></tr>`)
    .join('')}</table>`;
  return `<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>정답 및 해설 - ${AREA}(${SUBJECT})</title>
${fontLinks}
<style>${BASE_CSS}${ANS_CSS}</style></head><body>
<h1>2028학년도 대학수학능력시험 대비 모의고사 정답 및 해설</h1>
<div class="sub">${AREA}(${SUBJECT})</div>
<h2>정답표</h2>
${key}
<div class="info">※ 25문항, 50점 만점(1.5점 7문항, 2점 11문항, 2.5점 7문항) / 시험 시간 40분 / 5지선다형</div>
<h2>문항별 해설</h2>
<div class="expl">${tilde(expl)}</div>
<h2>문항별 출제 범위</h2>
${scope}
<div class="foot">※ 이 자료는 2022 개정 교육과정 통합과학1·통합과학2를 출제 범위로 하여 학습용으로 제작한 모의고사이며, 실제 대학수학능력시험 문항이 아닙니다.</div>
</body></html>`;
}

/* ───────────── 출력 ───────────── */
async function main() {
  verify();
  fs.writeFileSync(path.join(ROOT, 'exam.html'), examHtml());
  fs.writeFileSync(path.join(ROOT, 'answers.html'), answersHtml());

  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: PREVIEW ? 2 : 1 });
  const page = await ctx.newPage();

  await page.goto(pathToFileURL(path.join(ROOT, 'exam.html')).href);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const report = await page.evaluate(() => {
    const out = [];
    for (const col of document.querySelectorAll('.col')) {
      const qs = [...col.querySelectorAll('.q')];
      const used = qs.reduce((a, q) => a + q.getBoundingClientRect().height, 0);
      const h = col.clientHeight;
      out.push({ col: col.dataset.col, colH: Math.round(h), used: Math.round(used), over: col.scrollHeight > col.clientHeight + 1, free: Math.round(h - used), each: qs.map((q) => `${q.id.slice(1)}:${Math.round(q.getBoundingClientRect().height)}`).join(' ') });
    }
    return out;
  });
  let over = false;
  for (const r of report) {
    if (r.over) over = true;
    console.log(`단 ${r.col}: 높이 ${r.colH}px, 문항 ${r.used}px, 여백 ${r.free}px [${r.each}]${r.over ? '  ← 넘침!' : ''}`);
  }
  await page.pdf({ path: path.join(ROOT, EXAM_PDF), preferCSSPageSize: true, printBackground: true });
  if (PREVIEW) {
    fs.mkdirSync(path.join(ROOT, 'preview'), { recursive: true });
    const secs = await page.$$('.page');
    for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: path.join(ROOT, 'preview', `exam-p${i + 1}.png`) });
    const cols = await page.$$('.col');
    for (const c of cols) {
      const id = await c.getAttribute('data-col');
      await c.screenshot({ path: path.join(ROOT, 'preview', `col-${id}.png`) });
    }
  }

  await page.goto(pathToFileURL(path.join(ROOT, 'answers.html')).href);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  await page.pdf({ path: path.join(ROOT, ANS_PDF), preferCSSPageSize: true, printBackground: true });
  await browser.close();
  console.log(over ? '경고: 넘치는 단이 있습니다.' : '완료');
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
