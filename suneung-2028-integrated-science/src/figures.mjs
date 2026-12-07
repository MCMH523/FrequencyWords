// 문항에 쓰이는 그림(흑백 SVG)과 대화 상자
import { svg, t, iv, line, rect, circle, ellipse, path, poly, arrow, box, hatch } from './svg.mjs';

const G1 = '#d9d9d9'; // 밝은 회색
const G2 = '#bdbdbd';
const G3 = '#8c8c8c';

/* ───────────── 학생 대화 ───────────── */
function studentIcon(i) {
  const head = circle(22, 13, 8.5, { fill: '#fff', sw: 0.9 });
  const body = path('M5,38 Q5,25 22,25 Q39,25 39,38 Z', { fill: G1, sw: 0.9 });
  let hair = '';
  if (i === 0) hair = path('M13.5,12 Q14,3.5 22,4 Q30,3.5 30.5,12 Q26,7.5 22,8 Q17,7.5 13.5,12 Z', { fill: '#333', sw: 0.5 });
  if (i === 1) hair = path('M13,20 Q10,3 22,3.5 Q34,3 31,20 L29.5,12 Q26,7 22,8 Q18,7 14.5,12 Z', { fill: '#333', sw: 0.5 });
  if (i === 2) {
    hair = path('M13.5,11 Q15,3 22,4 Q29,3 30.5,11 Q27,6.5 22,7.5 Q17,6.5 13.5,11 Z', { fill: '#333', sw: 0.5 }) +
      circle(18.6, 13.5, 2.6, { sw: 0.7 }) + circle(25.4, 13.5, 2.6, { sw: 0.7 }) + line(21.2, 13.5, 22.8, 13.5, { sw: 0.7 });
  }
  return `<svg class="stu" xmlns="http://www.w3.org/2000/svg" width="44" height="38" viewBox="0 0 44 38">${body}${head}${hair}</svg>`;
}

export function dialogue(items) {
  return `<div class="dlg">${items
    .map(
      (it, i) =>
        `<div class="dlg-item"><div class="bubble">${it.text}</div>${studentIcon(i)}<div class="stu-name">학생 ${it.name}</div></div>`
    )
    .join('')}</div>`;
}

/* ───────────── 2번: 생태계 구성 요소 ───────────── */
export function figEcosystem() {
  let s = '';
  s += box(6, 50, 86, 50, ['비생물적', '요인'], { size: 12, lh: 16 });
  s += rect(166, 6, 200, 138, { rx: 10 });
  s += t(178, 23, '생물적 요인', { anchor: 'start', size: 11.5 });
  s += box(246, 34, 44, 24, ['A'], { size: 12.5 });
  s += box(190, 104, 44, 24, ['B'], { size: 12.5 });
  s += box(302, 104, 44, 24, ['C'], { size: 12.5 });
  s += arrow(256, 58, 222, 104);
  s += arrow(280, 58, 314, 104);
  s += arrow(234, 116, 302, 116);
  s += arrow(92, 64, 166, 64, { sw: 1.3 });
  s += arrow(166, 88, 92, 88, { sw: 1.3 });
  s += t(129, 58, '㉠', { size: 12.5 });
  s += t(129, 104, '㉡', { size: 12.5 });
  return svg(372, 150, s);
}

/* ───────────── 5번: 규산염 사면체 ───────────── */
export function figTetra() {
  const O = { top: [45, 12], l: [14, 62], r: [76, 62], b: [50, 76] };
  const Si = [46, 48];
  let s = '';
  s += line(...O.top, ...O.l, { sw: 0.7, dash: '3 2' });
  s += line(...O.top, ...O.r, { sw: 0.7, dash: '3 2' });
  s += line(...O.top, ...O.b, { sw: 0.7, dash: '3 2' });
  s += line(...O.l, ...O.b, { sw: 0.7, dash: '3 2' });
  s += line(...O.r, ...O.b, { sw: 0.7, dash: '3 2' });
  s += line(...O.l, ...O.r, { sw: 0.7, dash: '3 2' });
  for (const k of Object.keys(O)) s += line(...Si, ...O[k], { sw: 1.4 });
  for (const k of Object.keys(O)) s += circle(...O[k], 8.5, { fill: '#fff', sw: 1 });
  s += circle(...Si, 5.5, { fill: '#555', sw: 1 });
  s += t(104, 30, '산소', { size: 10.5 });
  s += line(54, 14, 90, 26, { sw: 0.6 });
  s += t(104, 54, '규소', { size: 10.5 });
  s += line(52, 48, 90, 50, { sw: 0.6 });
  return svg(122, 88, s);
}

/* ───────────── 6번: 해양 생물 과의 수 변화 ───────────── */
export function figGeoGraph() {
  const x0 = 62, W = 296, y0 = 146, H = 118;
  const X = (ma) => x0 + ((5.41 - ma) / 5.41) * W;
  const Y = (n) => y0 - (n / 900) * H;
  const data = [
    [5.41, 40], [5.2, 120], [5.0, 190], [4.85, 300], [4.6, 450], [4.47, 470], [4.43, 340], [4.3, 400],
    [4.1, 470], [3.85, 490], [3.72, 400], [3.6, 380], [3.3, 430], [3.0, 450], [2.75, 470], [2.63, 480],
    [2.54, 228], [2.44, 222], [2.3, 280], [2.1, 330], [2.03, 340], [1.99, 260], [1.9, 300], [1.6, 400],
    [1.3, 480], [1.0, 580], [0.82, 635], [0.77, 650], [0.68, 540], [0.6, 560], [0.4, 680], [0.2, 780], [0, 850],
  ];
  let s = '';
  // 축
  s += line(x0, y0, x0 + W, y0, { sw: 1 });
  s += line(x0, y0, x0, y0 - H - 8, { sw: 1 });
  s += line(x0 + W, y0, x0 + W, y0 - H - 8, { sw: 0.6 });
  for (const n of [0, 200, 400, 600, 800]) {
    s += line(x0 - 4, Y(n), x0, Y(n), { sw: 0.8 });
    s += t(x0 - 7, Y(n) + 4, String(n), { anchor: 'end', size: 10.5 });
  }
  s += t(16, y0 - H / 2, '해양 생물 과의 수', { size: 11, rot: -90 });
  // 시대 경계
  for (const b of [2.52, 0.66]) s += line(X(b), y0, X(b), y0 - H - 8, { sw: 0.7, dash: '3 3' });
  // 곡선
  s += poly(data.map(([a, n]) => [X(a), Y(n)]), { closed: false, sw: 1.5, join: 'round' });
  // 대멸종 표시
  for (const [a, n] of [[4.45, 470], [3.79, 490], [2.63, 480], [2.01, 340], [0.77, 650]]) {
    const cx = X(a), cy = Y(n) - 7;
    s += poly([[cx - 4, cy - 7], [cx + 4, cy - 7], [cx, cy]], { fill: '#000', sw: 0 });
  }
  // 가로축 눈금
  for (const [a, lab] of [[5.41, '5.41'], [2.52, '2.52'], [0.66, '0.66'], [0, '0']]) {
    s += line(X(a), y0, X(a), y0 + 4, { sw: 0.8 });
    s += t(X(a), y0 + 15, lab, { size: 10.5 });
  }
  // 시대 구간
  const yb = y0 + 34;
  const span = (a, b, lab) => {
    const xa = X(a) + 2, xb = X(b) - 2, xm = (xa + xb) / 2;
    let o = '';
    const gap = xb - xa > 46 ? 9 : 6.5;
    o += arrow(xm - gap, yb, xa, yb, { sw: 0.8, hl: xb - xa > 46 ? 5 : 4, hw: xb - xa > 46 ? 4 : 3.4 });
    o += arrow(xm + gap, yb, xb, yb, { sw: 0.8, hl: xb - xa > 46 ? 5 : 4, hw: xb - xa > 46 ? 4 : 3.4 });
    o += t(xm, yb + 4.5, lab, { size: 12.5 });
    return o;
  };
  s += span(5.41, 2.52, 'A') + span(2.52, 0.66, 'B') + span(0.66, 0, 'C');
  s += line(X(5.41), yb - 6, X(5.41), yb + 6, { sw: 0.8 });
  s += line(X(2.52), yb - 6, X(2.52), yb + 6, { sw: 0.8 });
  s += line(X(0.66), yb - 6, X(0.66), yb + 6, { sw: 0.8 });
  s += line(X(0), yb - 6, X(0), yb + 6, { sw: 0.8 });
  s += t(x0 + W / 2, yb + 24, '시간(억 년 전)', { size: 11 });
  return svg(372, 208, s);
}

/* ───────────── 7번: 스펙트럼 ───────────── */
export function figSpectrum() {
  const x0 = 58, W = 300;
  const X = (nm) => x0 + ((nm - 400) / 300) * W;
  const strip = (y, label, lines, dark) => {
    let o = t(x0 - 8, y + 14, label, { anchor: 'end', size: 11.5 });
    o += rect(x0, y, W, 20, { fill: dark ? '#262626' : '#e4e4e4', sw: 0.9 });
    for (const nm of lines) o += line(X(nm), y + 0.6, X(nm), y + 19.4, { stroke: dark ? '#fff' : '#000', sw: 1.8 });
    return o;
  };
  let s = '';
  s += strip(6, '수소', [410, 434, 486, 656], true);
  s += strip(36, '헬륨', [447, 502, 588, 668], true);
  s += strip(66, '별 S', [410, 434, 447, 486, 502, 540, 588, 620, 656, 668], false);
  const ya = 98;
  s += line(x0, ya, x0 + W, ya, { sw: 0.9 });
  for (const nm of [400, 450, 500, 550, 600, 650, 700]) {
    const major = nm % 100 === 0;
    s += line(X(nm), ya, X(nm), ya + (major ? 5 : 3), { sw: 0.8 });
    if (major) s += t(X(nm), ya + 17, String(nm), { size: 10.5 });
  }
  s += t(x0 + W / 2, ya + 32, '파장(nm)', { size: 11 });
  return svg(368, 136, s);
}

/* ───────────── 3번: 주기율표 ───────────── */
export function figPeriodic() {
  const groups = ['1', '2', '13', '14', '15', '16', '17', '18'];
  const x0 = 50, y0 = 26, cw = 36, ch = 25;
  let s = '';
  // 머리칸
  s += rect(6, 4, 44, 22, { sw: 0.9, fill: '#eee' });
  s += line(6, 4, 50, 26, { sw: 0.6 });
  s += t(38, 14, '족', { size: 10 });
  s += t(18, 23, '주기', { size: 10 });
  groups.forEach((g, i) => {
    s += rect(x0 + i * cw, 4, cw, 22, { sw: 0.9, fill: '#eee' });
    s += t(x0 + i * cw + cw / 2, 19, g, { size: 11 });
  });
  const cells = { '1-0': 'A', '2-0': 'B', '2-5': 'C', '3-0': 'D', '3-6': 'E' };
  for (let p = 1; p <= 3; p++) {
    s += rect(6, y0 + (p - 1) * ch, 44, ch, { sw: 0.9, fill: '#eee' });
    s += t(28, y0 + (p - 1) * ch + 17, String(p), { size: 11 });
    for (let i = 0; i < 8; i++) {
      if (p === 1 && i > 0 && i < 7) continue;
      s += rect(x0 + i * cw, y0 + (p - 1) * ch, cw, ch, { sw: 0.9 });
      const lab = cells[`${p}-${i}`];
      if (lab) s += t(x0 + i * cw + cw / 2, y0 + (p - 1) * ch + 17.5, lab, { size: 13 });
    }
  }
  return svg(344, 106, s);
}

/* ───────────── 9번: 핀치 부리 크기 분포 ───────────── */
export function figFinch() {
  const ox = 52, oy = 132;
  const before = (x) => 98 * Math.exp(-((x - 92) ** 2) / (2 * 40 * 40));
  // 부리가 클수록 생존율이 높다(생존율은 항상 1보다 작다).
  const survive = (x) => 0.9 / (1 + Math.exp(-(x - 125) / 22));
  const pts = (f) => {
    const o = [];
    for (let x = 4; x <= 236; x += 3) o.push([ox + x, oy - f(x)]);
    return o;
  };
  let s = '';
  s += arrow(ox, oy, ox + 262, oy, { sw: 1 });
  s += arrow(ox, oy, ox, 14, { sw: 1 });
  s += poly(pts(before), { closed: false, sw: 1.5, join: 'round' });
  s += poly(pts((x) => before(x) * survive(x)), { closed: false, sw: 1.5, dash: '5 3', join: 'round' });
  // 범례
  s += line(ox + 150, 26, ox + 174, 26, { sw: 1.5 });
  s += t(ox + 180, 30, '가뭄 전', { size: 10.5, anchor: 'start' });
  s += line(ox + 150, 44, ox + 174, 44, { sw: 1.5, dash: '5 3' });
  s += t(ox + 180, 48, '가뭄에서 살아남은 개체', { size: 10.5, anchor: 'start' });
  s += t(ox - 8, 26, '개체 수', { size: 11, anchor: 'end' });
  s += t(ox + 10, oy + 15, '작다', { size: 10, anchor: 'start' });
  s += t(ox + 250, oy + 15, '크다', { size: 10, anchor: 'end' });
  s += t(ox + 130, oy + 30, '부리 크기', { size: 11 });
  return svg(356, 168, s);
}

/* ───────────── 10번: 판 경계 단면 ───────────── */
export function figPlate() {
  let s = '';
  // 바닷물
  s += path('M6,44 L256,44 L240,85 Q230,81 220,80 L98,72 L90,62 L82,72 L6,80 Z', { fill: '#fff', sw: 0 });
  s += line(6, 44, 256, 44, { sw: 0.8 });
  // 왼쪽 해양판
  s += path('M6,80 L82,72 L82,96 L6,102 Z', { fill: G1, sw: 1 });
  // 오른쪽 해양판(섭입)
  s += path('M98,72 L220,80 Q244,82 262,100 L316,158 L300,166 L248,112 Q236,101 216,101 L98,96 Z', { fill: G1, sw: 1 });
  // 해령에서 상승하는 마그마
  s += path('M82,96 L82,72 L90,62 L98,72 L98,96 Z', { fill: G3, sw: 0.8 });
  // 대륙판
  s += path('M240,85 L256,44 L268,36 L292,36 L302,13 L312,36 L372,36 L372,104 L266,104 L262,100 Q251,88 240,85 Z', { fill: '#eeeeee', sw: 1 });
  // 화산과 마그마
  s += line(302, 36, 302, 128, { sw: 1.1, dash: '3 2' });
  s += path('M302,13 l-5,-7 M302,13 l0,-9 M302,13 l5,-7', { sw: 0.8 });
  // 판의 이동 방향
  s += arrow(66, 85, 28, 88, { sw: 1.2 });
  s += arrow(112, 82, 150, 84.5, { sw: 1.2 });
  s += arrow(266, 118, 294, 148, { sw: 1.2 });
  // 맨틀 물질의 상승
  s += arrow(90, 142, 90, 104, { sw: 1.2 });
  s += path('M90,128 Q72,120 50,119', { sw: 0.9, dash: '3 2' });
  s += path('M90,128 Q108,120 130,119', { sw: 0.9, dash: '3 2' });
  // 기호
  s += t(90, 55, 'A', { size: 13 });
  s += t(228, 68, 'B', { size: 13 });
  s += line(232, 71, 239, 83, { sw: 0.6 });
  s += t(322, 15, 'C', { size: 13 });
  s += t(184, 93.5, '해양판', { size: 10 });
  s += t(338, 74, '대륙판', { size: 10.5 });
  s += t(176, 138, '맨틀', { size: 10.5 });
  s += t(28, 38, '해수면', { size: 9.5 });
  s += line(303, 120, 322, 126, { sw: 0.6 });
  s += t(326, 130, '마그마', { size: 9.5, anchor: 'start' });
  return svg(378, 170, s);
}

/* ───────────── 12번: 화학 결합 모형 ───────────── */
function shellElectrons(cx, cy, r, angles) {
  let o = '';
  for (const a of angles) {
    const rad = (a * Math.PI) / 180;
    o += circle(cx + r * Math.cos(rad), cy - r * Math.sin(rad), 2.3, { fill: '#000', sw: 0 });
  }
  return o;
}
export function figBond() {
  let s = '';
  const pairs = (c) => [c - 9, c + 9];
  const eight = [...pairs(0), ...pairs(90), ...pairs(180), ...pairs(270)];
  const ion = (cx, cy, label, charge) => {
    let o = circle(cx, cy, 11, { sw: 0.8 }) + circle(cx, cy, 25, { sw: 0.8 });
    o += shellElectrons(cx, cy, 11, [90, 270]);
    o += shellElectrons(cx, cy, 25, eight);
    o += t(cx, cy + 4, label, { size: 11.5 });
    o += path(`M${cx - 29},${cy - 31} h-5 v62 h5`, { sw: 1 });
    o += path(`M${cx + 29},${cy - 31} h5 v62 h-5`, { sw: 1 });
    o += t(cx + 37, cy - 26, charge, { size: 10, anchor: 'start' });
    return o;
  };
  s += ion(48, 52, 'A', '2+');
  s += ion(142, 52, 'B', '2−');
  s += t(95, 104, '(가) AB', { size: 11.5 });
  // (나) C2B
  const bx = 288, by = 52;
  s += circle(bx, by, 11, { sw: 0.8 }) + circle(bx, by, 26, { sw: 0.8 });
  s += shellElectrons(bx, by, 11, [90, 270]);
  s += shellElectrons(bx, by, 26, [...pairs(90), ...pairs(270)]);
  s += t(bx, by + 4, 'B', { size: 11.5 });
  for (const sign of [-1, 1]) {
    const cx = bx + sign * 35;
    s += circle(cx, by, 15, { sw: 0.8 });
    s += t(cx + sign * 3, by + 4, 'C', { size: 11.5 });
    const ex = bx + sign * 23.2;
    s += circle(ex, by - 4.2, 2.3, { fill: '#000', sw: 0 }) + circle(ex, by + 4.2, 2.3, { fill: '#000', sw: 0 });
  }
  s += t(bx, 104, `(나) C<tspan font-size="8.5" dy="3">2</tspan><tspan dy="-3">B</tspan>`, { size: 11.5 });
  return svg(360, 110, s);
}

/* ───────────── 13번: 시험관 ───────────── */
export function figTubes() {
  const tube = (x, label, sub, bubbles) => {
    let o = '';
    o += path(`M${x},30 L${x},86 A11,11 0 0 0 ${x + 22},86 L${x + 22},30 Z`, { fill: '#ededed', sw: 0 });
    o += path(`M${x},8 L${x},86 A11,11 0 0 0 ${x + 22},86 L${x + 22},8`, { sw: 1 });
    o += line(x - 3, 8, x + 25, 8, { sw: 1 });
    o += line(x, 30, x + 22, 30, { sw: 0.7 });
    if (bubbles) {
      for (const [bx, by, r] of [[6, 80, 2.2], [14, 72, 2.6], [8, 62, 2], [16, 54, 2.4], [7, 46, 2.6], [15, 38, 2], [10, 27, 2.6], [16, 22, 2], [6, 20, 1.8]]) {
        o += circle(x + bx, by, r, { fill: '#fff', sw: 0.7 });
      }
    }
    o += t(x + 11, 112, label, { size: 12 });
    o += t(x + 11, 126, sub, { size: 9.5 });
    return o;
  };
  let s = tube(40, 'A', '(증류수)', false) + tube(150, 'B', '(감자즙)', true);
  return svg(212, 130, s);
}

/* ───────────── 14번: 별의 내부 구조 ───────────── */
export function figStars() {
  let s = '';
  const pol = (cx, cy, r, deg) => [cx + r * Math.cos((deg * Math.PI) / 180), cy + r * Math.sin((deg * Math.PI) / 180)];
  // (가)
  const a = { cx: 66, cy: 68 };
  const fa = ['#f3f3f3', G1, G3];
  [56, 36, 17].forEach((r, i) => { s += circle(a.cx, a.cy, r, { fill: fa[i], sw: 0.9 }); });
  const la = [[46, -46, '수소', 22], [26, -8, '헬륨', 64], [7, 30, '탄소', 106]];
  for (const [r, deg, lab, ly] of la) {
    const [px, py] = pol(a.cx, a.cy, r, deg);
    s += line(px, py, 136, ly, { sw: 0.6 });
    s += circle(px, py, 1.3, { fill: '#000', sw: 0 });
    s += t(140, ly + 4, lab, { size: 10.5, anchor: 'start' });
  }
  s += t(a.cx, 142, '(가)', { size: 11.5 });
  // (나)
  const b = { cx: 258, cy: 68 };
  const fb = ['#f6f6f6', '#e6e6e6', '#d2d2d2', '#b8b8b8', '#989898', '#666'];
  [60, 50, 40, 30, 20, 10].forEach((r, i) => { s += circle(b.cx, b.cy, r, { fill: fb[i], sw: 0.9 }); });
  const lb = [[55, -52, '수소', 12], [45, -32, '헬륨', 34], [35, -20, '탄소', 56], [25, -4, '산소', 78], [15, 10, '규소', 100], [4, 96, '철', 122]];
  for (const [r, deg, lab, ly] of lb) {
    const [px, py] = pol(b.cx, b.cy, r, deg);
    s += line(px, py, 334, ly, { sw: 0.6 });
    s += circle(px, py, 1.3, { fill: '#000', sw: 0 });
    s += t(338, ly + 4, lab, { size: 10.5, anchor: 'start' });
  }
  s += t(b.cx, 142, '(나)', { size: 11.5 });
  return svg(372, 148, s);
}

/* ───────────── 15번: 자유 낙하와 수평으로 던진 물체 ───────────── */
export function figGrid() {
  const x0 = 34, y0 = 26, c = 14.5, cols = 12, rows = 16;
  const P = (i, j) => [x0 + i * c, y0 + j * c];
  let s = '';
  for (let i = 0; i <= cols; i++) s += line(x0 + i * c, y0, x0 + i * c, y0 + rows * c, { stroke: '#9a9a9a', sw: 0.5 });
  for (let j = 0; j <= rows; j++) s += line(x0, y0 + j * c, x0 + cols * c, y0 + j * c, { stroke: '#9a9a9a', sw: 0.5 });
  // 수평면
  const gy = y0 + rows * c;
  s += hatch(x0 - 6, gy, cols * c + 12, 7);
  s += line(x0 - 6, gy, x0 + cols * c + 6, gy, { sw: 1.4 });
  s += t(x0 + cols * c + 12, gy + 5, '수평면', { size: 10.5, anchor: 'start' });
  // A, B 위치
  const A = [[1, 0], [1, 1], [1, 4], [1, 9]];
  const B = [[3, 0], [5, 1], [7, 4], [9, 9]];
  for (const [i, j] of A) s += circle(...P(i, j), 4.6, { fill: '#000', sw: 0 });
  for (const [i, j] of B) s += circle(...P(i, j), 5.4, { fill: '#a9a9a9', sw: 1 });
  s += t(P(1, 0)[0], y0 - 10, 'A', { size: 12.5 });
  s += t(P(3, 0)[0], y0 - 10, 'B', { size: 12.5 });
  s += arrow(P(3, 0)[0] + 8, y0, P(3, 0)[0] + 30, y0, { sw: 1.1, hl: 6, hw: 4.5 });
  // 눈금 간격 표시
  const [dx, dy] = P(cols, 2);
  s += line(dx + 5, dy, dx + 11, dy, { sw: 0.7 });
  s += line(dx + 5, dy + c, dx + 11, dy + c, { sw: 0.7 });
  s += arrow(dx + 8, dy + c / 2 - 0.5, dx + 8, dy, { sw: 0.7, hl: 3.5, hw: 3 });
  s += arrow(dx + 8, dy + c / 2 + 0.5, dx + 8, dy + c, { sw: 0.7, hl: 3.5, hw: 3 });
  s += t(dx + 15, dy + c / 2 + 4, '5 cm', { size: 10, anchor: 'start' });
  // 높이 표시
  s += arrow(x0 - 14, y0 + (rows * c) / 2 - 16, x0 - 14, y0, { sw: 0.7, hl: 5, hw: 4 });
  s += arrow(x0 - 14, y0 + (rows * c) / 2 + 16, x0 - 14, gy, { sw: 0.7, hl: 5, hw: 4 });
  s += line(x0 - 19, y0, x0 - 9, y0, { sw: 0.7 });
  s += t(x0 - 14, y0 + (rows * c) / 2 + 4, '80 cm', { size: 10, rot: -90 });
  return svg(264, 276, s);
}

/* ───────────── 16번: 평상시와 엘니뇨 시기 ───────────── */
function cloud(cx, cy, k = 1) {
  const p = `M${cx - 16 * k},${cy + 6 * k} a6,6 0 0 1 ${2 * k},${-11 * k} a8,8 0 0 1 ${14 * k},${-4 * k} a7,7 0 0 1 ${12 * k},${4 * k} a6,6 0 0 1 ${2 * k},${11 * k} Z`;
  return path(p, { fill: '#fff', sw: 0.9 });
}
export function figElNino() {
  const panel = (ox, normal) => {
    let o = '';
    const sy = 52, by = 116, xl = ox + 20, xr = ox + 160;
    // 바다
    o += rect(xl, sy, xr - xl, by - sy, { fill: '#fff', sw: 0 });
    // 따뜻한 해수층
    const wl = normal ? 36 : 24, wr = normal ? 8 : 21;
    o += poly([[xl, sy], [xr, sy], [xr, sy + wr], [xl, sy + wl]], { fill: G2, sw: 0.8 });
    // 육지
    o += poly([[ox, 40], [ox + 13, 40], [xl, sy], [xl, by], [ox, by]], { fill: '#efefef', sw: 0.9 });
    o += poly([[ox + 180, 40], [ox + 167, 40], [xr, sy], [xr, by], [ox + 180, by]], { fill: '#efefef', sw: 0.9 });
    o += line(xl, sy, xr, sy, { sw: 1 });
    o += line(ox, by, ox + 180, by, { sw: 1 });
    o += t(ox + 62, sy + 15, '따뜻한 해수', { size: 9.5 });
    o += t(ox + 76, by - 8, '찬 해수', { size: 9.5 });
    // 용승
    if (normal) {
      o += arrow(xr - 9, by - 6, xr - 9, sy + 13, { sw: 1.6, hl: 7, hw: 6 });
      o += arrow(xr - 22, by - 6, xr - 22, sy + 17, { sw: 1.6, hl: 7, hw: 6 });
    } else {
      o += arrow(xr - 10, by - 6, xr - 10, by - 24, { sw: 0.8, hl: 5, hw: 4 });
    }
    // 무역풍
    if (normal) {
      o += arrow(ox + 150, 42, ox + 56, 42, { sw: 2.4, hl: 10, hw: 8 });
      o += t(ox + 112, 34, '무역풍', { size: 9.5 });
      o += cloud(ox + 42, 22);
    } else {
      o += arrow(ox + 126, 42, ox + 92, 42, { sw: 1, hl: 6, hw: 4.5 });
      o += t(ox + 146, 45.5, '무역풍', { size: 9.5 });
      o += cloud(ox + 104, 22);
    }
    o += t(ox + 34, by + 14, '서태평양', { size: 9.5 });
    o += t(ox + 146, by + 14, '동태평양', { size: 9.5 });
    o += t(ox + 90, by + 31, normal ? '(가)' : '(나)', { size: 11.5 });
    return o;
  };
  return svg(376, 150, panel(2, true) + panel(194, false));
}

/* ───────────── 17번: 태양 에너지의 전환 ───────────── */
export function figSunFlow() {
  let s = '';
  s += box(4, 58, 54, 36, ['태양', '에너지'], { size: 11, lh: 14 });
  s += line(58, 76, 68, 76, { sw: 1 });
  s += line(68, 24, 68, 128, { sw: 1 });
  // (가)
  s += arrow(68, 24, 126, 24);
  s += t(97, 18, '광합성', { size: 10 });
  s += t(97, 38, '(가)', { size: 10.5 });
  s += box(126, 8, 68, 32, ['생물의', '화학 에너지'], { size: 10.5, lh: 13 });
  s += arrow(194, 24, 210, 24);
  s += box(210, 12, 54, 24, ['화석 연료'], { size: 10.5 });
  s += arrow(264, 24, 314, 24);
  s += t(288, 18, '화력 발전', { size: 10 });
  s += box(314, 12, 60, 24, ['전기 에너지'], { size: 10.5 });
  // (나)
  s += arrow(68, 76, 126, 76);
  s += t(97, 70, '물의 증발', { size: 10 });
  s += t(97, 90, '(나)', { size: 10.5 });
  s += box(126, 60, 84, 32, ['높은 곳에 있는', '물의 ㉠'], { size: 10.5, lh: 13 });
  s += arrow(210, 76, 314, 76);
  s += t(262, 70, '수력 발전', { size: 10 });
  s += box(314, 64, 60, 24, ['전기 에너지'], { size: 10.5 });
  // (다)
  s += arrow(68, 128, 314, 128);
  s += t(190, 122, '태양 전지', { size: 10 });
  s += t(97, 142, '(다)', { size: 10.5 });
  s += box(314, 116, 60, 24, ['전기 에너지'], { size: 10.5 });
  return svg(378, 148, s);
}

/* ───────────── 18번: 질산 은 수용액과 구리줄 ───────────── */
export function figBeaker() {
  let s = '';
  s += path('M12,40 L12,100 Q12,106 18,106 L72,106 Q78,106 78,100 L78,40 Z', { fill: '#ededed', sw: 0 });
  s += path('M8,12 L12,16 L12,100 Q12,106 18,106 L72,106 Q78,106 78,100 L78,16 L82,12', { sw: 1.1 });
  s += line(12, 40, 78, 40, { sw: 0.7 });
  // 구리줄(나선)
  s += path('M45,2 L45,46 q-9,3 0,7 q9,3 0,7 q-9,3 0,7 q9,3 0,7 q-9,3 0,7 q9,3 0,7 l0,6', { sw: 1.6 });
  s += line(48, 24, 98, 24, { sw: 0.6 });
  s += t(101, 28, '구리 선', { size: 10.5, anchor: 'start' });
  s += line(70, 84, 98, 84, { sw: 0.6 });
  s += t(101, 82, '질산 은', { size: 10.5, anchor: 'start' });
  s += t(101, 95, '수용액', { size: 10.5, anchor: 'start' });
  return svg(142, 112, s);
}

/* ───────────── 19번: 전자기 유도 ───────────── */
export function figInduction() {
  let s = '';
  // 자석
  s += rect(26, 34, 40, 22, { fill: G2, sw: 1 });
  s += rect(66, 34, 40, 22, { fill: '#fff', sw: 1 });
  s += t(46, 49.5, 'S', { size: 12.5 });
  s += t(86, 49.5, 'N', { size: 12.5 });
  s += arrow(46, 22, 86, 22, { sw: 1.2, both: true });
  s += t(66, 71, '막대자석', { size: 10 });
  // 코일
  const cx0 = 158, n = 8, gap = 11;
  s += rect(cx0 - 4, 27, (n - 1) * gap + 8, 36, { fill: '#f4f4f4', sw: 0.7 });
  for (let i = 0; i < n; i++) s += ellipse(cx0 + i * gap, 45, 6, 21, { sw: 1.1 });
  s += t(cx0 + ((n - 1) * gap) / 2, 16, '코일', { size: 10 });
  // 도선과 검류계
  const xa = cx0, xb = cx0 + (n - 1) * gap;
  s += path(`M${xa},66 L${xa},94 L${(xa + xb) / 2 - 12},94`, { sw: 1 });
  s += path(`M${xb},66 L${xb},94 L${(xa + xb) / 2 + 12},94`, { sw: 1 });
  s += circle((xa + xb) / 2, 94, 12, { fill: '#fff', sw: 1.1 });
  s += t((xa + xb) / 2, 98.5, 'G', { size: 12.5 });
  s += t((xa + xb) / 2 + 20, 111, '검류계', { size: 10, anchor: 'start' });
  return svg(300, 116, s);
}

/* ───────────── 20번: 생태계 평형 회복 과정 ───────────── */
export function figPyramids() {
  const pw = 40, th = 13, baseY = 46;
  const eq = [40, 26, 13]; // 평형 상태의 생산자, 1차 소비자, 2차 소비자
  const pyr = (x, ws) => {
    let o = '';
    const cx = x + pw / 2;
    ws.forEach((w, i) => {
      const y = baseY - (i + 1) * th;
      const changed = w !== eq[i];
      o += rect(cx - w / 2, y, w, th, { fill: changed ? G2 : '#f2f2f2', sw: 0.9 });
      if (changed) o += rect(cx - eq[i] / 2, y, eq[i], th, { sw: 0.6, dash: '2 2' });
    });
    return o;
  };
  const blank = (x, lab) => rect(x + 1, baseY - 3 * th, pw - 2, 3 * th, { rx: 4, sw: 0.9, dash: '3 2' }) + t(x + pw / 2, baseY - (3 * th) / 2 + 4.5, lab, { size: 12 });
  const x0 = 60, step = 55.4;
  const xs = [0, 1, 2, 3, 4, 5].map((i) => x0 + i * step);
  let s = '';
  s += pyr(xs[0], eq);
  s += pyr(xs[1], [40, 36, 13]);
  s += blank(xs[2], '(가)');
  s += pyr(xs[3], [30, 21, 19]);
  s += blank(xs[4], '(나)');
  s += pyr(xs[5], eq);
  for (let i = 0; i < 5; i++) s += arrow(xs[i] + pw + 2.5, baseY - 19.5, xs[i + 1] - 2.5, baseY - 19.5, { sw: 0.9, hl: 5, hw: 4 });
  // 영양 단계 이름(첫 피라미드)
  const cx = xs[0] + pw / 2;
  ['생산자', '1차 소비자', '2차 소비자'].forEach((nm, i) => {
    const y = baseY - (i + 0.5) * th;
    s += line(cx - eq[i] / 2, y, 52, y, { sw: 0.5 });
    s += t(50, y + 3.5, nm, { size: 9.5, anchor: 'end' });
  });
  const caps = [['평형 상태'], ['1차 소비자', '증가'], [], ['1차 소비자', '감소'], [], ['평형 회복']];
  caps.forEach((c, i) => c.forEach((ln, k) => { s += t(xs[i] + pw / 2, baseY + 15 + k * 12.5, ln, { size: 10 }); }));
  return svg(378, 78, s);
}

/* ───────────── 21번: 유전 정보의 흐름 ───────────── */
export function figGene() {
  const x0 = 104, dx = 24;
  const X = (i) => x0 + i * dx;
  const s1 = ['T', 'A', 'C', 'C', 'G', 'A', '㉠', 'T', 'T'];
  const s2 = ['A', 'T', 'G', 'G', 'C', 'T', 'G', 'A', 'A'];
  const rna = ['A', 'U', 'G', '㉡', 'C', 'U', 'G', 'A', 'A'];
  let s = '';
  const rowLetters = (arr, y) => arr.map((ch, i) => t(X(i), y, ch, { size: 12.5 })).join('');
  // DNA
  s += t(22, 36, 'DNA', { size: 11.5 });
  s += t(64, 24, 'Ⅰ', { size: 11.5 });
  s += t(64, 52, 'Ⅱ', { size: 11.5 });
  s += line(x0 - 14, 8, X(8) + 14, 8, { sw: 2 });
  s += line(x0 - 14, 60, X(8) + 14, 60, { sw: 2 });
  for (let i = 0; i < 9; i++) {
    s += line(X(i), 8, X(i), 12, { sw: 0.8 });
    s += line(X(i), 56, X(i), 60, { sw: 0.8 });
    s += line(X(i), 28, X(i), 39, { sw: 0.7, dash: '2 2' });
  }
  s += rowLetters(s1, 24.5) + rowLetters(s2, 52.5);
  s += line(42, 20, 54, 20, { sw: 0.6 }) + line(42, 48, 54, 48, { sw: 0.6 }) + line(42, 20, 42, 48, { sw: 0.6 });
  // (가)
  s += arrow(X(4), 66, X(4), 86, { sw: 1.2 });
  s += t(X(4) + 10, 80, '(가)', { size: 11, anchor: 'start' });
  // RNA
  s += t(22, 103, 'RNA', { size: 11.5 });
  s += line(x0 - 14, 109, X(8) + 14, 109, { sw: 2 });
  for (let i = 0; i < 9; i++) s += line(X(i), 105, X(i), 109, { sw: 0.8 });
  s += rowLetters(rna, 102);
  // (나)
  s += arrow(X(4), 115, X(4), 135, { sw: 1.2 });
  s += t(X(4) + 10, 129, '(나)', { size: 11, anchor: 'start' });
  // 단백질
  s += t(26, 152, '단백질', { size: 11.5 });
  const names = ['메싸이오닌', '㉢', '글루탐산'];
  names.forEach((nm, k) => {
    const cx = X(3 * k + 1);
    s += box(cx - 31, 140, 62, 20, [nm], { size: 10.5, rx: 9 });
    if (k < 2) s += line(cx + 31, 150, cx + 41, 150, { sw: 1 });
  });
  return svg(336, 166, s);
}

/* ───────────── 23번: 탄소 순환 ───────────── */
export function figCarbon() {
  let s = '';
  s += box(142, 8, 56, 26, ['A'], { size: 12.5 });
  s += box(24, 80, 56, 26, ['B'], { size: 12.5 });
  s += box(260, 80, 56, 26, ['C'], { size: 12.5 });
  s += box(142, 142, 56, 26, ['지권'], { size: 12 });
  s += arrow(141, 26, 66, 78, { sw: 1.1 });
  s += arrow(82, 82, 150, 36, { sw: 1.1 });
  s += t(88, 44, '㉠', { size: 12.5 });
  s += t(128, 72, '㉡', { size: 12.5 });
  s += arrow(199, 26, 274, 78, { sw: 1.1 });
  s += t(250, 44, '㉢', { size: 12.5 });
  s += arrow(274, 108, 200, 150, { sw: 1.1 });
  s += t(252, 140, '㉣', { size: 12.5 });
  s += arrow(170, 142, 170, 36, { sw: 1.1 });
  s += t(182, 98, '㉤', { size: 12.5 });
  return svg(340, 174, s);
}

/* ───────────── 24번: 충돌과 힘-시간 그래프 ───────────── */
export function figImpulse() {
  let s = '';
  const scene = (oy, name, speed, buf) => {
    let o = '';
    const fy = oy + 46;
    o += line(4, fy, 170, fy, { sw: 1.1 });
    o += rect(160, oy + 6, 10, 40, { fill: '#fff', sw: 0 });
    o += hatch(160, oy + 6, 10, 40, { step: 4 });
    o += rect(160, oy + 6, 10, 40, { sw: 1 });
    // 완충 장치
    o += rect(136, oy + 20, 24, 20, { fill: G1, sw: 1 });
    o += t(148, oy + 34.5, buf, { size: 11.5 });
    // 수레
    o += rect(28, oy + 20, 44, 20, { fill: '#fff', sw: 1.1 });
    o += circle(38, oy + 42.5, 3.5, { fill: '#fff', sw: 1 });
    o += circle(62, oy + 42.5, 3.5, { fill: '#fff', sw: 1 });
    o += t(50, oy + 34.5, name, { size: 12 });
    o += t(50, oy + 14, '2 kg', { size: 10 });
    o += arrow(78, oy + 30, 108, oy + 30, { sw: 1.2 });
    o += t(96, oy + 22, speed, { size: 10.5 });
    return o;
  };
  s += scene(2, 'A', '3 m/s', 'P');
  s += scene(64, 'B', iv('v'), 'Q');
  s += t(88, 150, '(가)', { size: 11.5 });
  // (나) 그래프
  const ox = 226, oy = 112, sx = 110 / 0.6, sy = 90 / 60;
  const X = (v) => ox + v * sx, Y = (v) => oy - v * sy;
  s += arrow(ox, oy, ox + 134, oy, { sw: 1 });
  s += arrow(ox, oy, ox, 6, { sw: 1 });
  for (const v of [0.2, 0.4, 0.6]) {
    s += line(X(v), oy, X(v), oy + 4, { sw: 0.8 });
    s += t(X(v), oy + 15, v.toFixed(1), { size: 10 });
  }
  for (const v of [20, 40, 60]) {
    s += line(ox - 4, Y(v), ox, Y(v), { sw: 0.8 });
    s += t(ox - 7, Y(v) + 3.5, String(v), { size: 10, anchor: 'end' });
  }
  s += t(ox - 6, oy + 13, '0', { size: 10 });
  s += line(ox, Y(60), X(0.1), Y(60), { sw: 0.6, dash: '2 2' });
  s += line(ox, Y(40), X(0.3), Y(40), { sw: 0.6, dash: '2 2' });
  s += poly([[X(0), Y(0)], [X(0.1), Y(60)], [X(0.2), Y(0)]], { closed: false, sw: 1.5, join: 'round' });
  s += poly([[X(0), Y(0)], [X(0.3), Y(40)], [X(0.6), Y(0)]], { closed: false, sw: 1.5, dash: '5 3', join: 'round' });
  s += t(X(0.1) + 12, Y(60) + 6, 'A', { size: 12 });
  s += t(X(0.3) + 14, Y(40) + 2, 'B', { size: 12 });
  s += t(ox + 4, 10, '힘(N)', { size: 10.5, anchor: 'start' });
  s += t(ox + 138, oy + 30, '시간(s)', { size: 10.5, anchor: 'end' });
  s += t(ox + 62, 150, '(나)', { size: 11.5 });
  return svg(372, 156, s);
}

/* ───────────── 25번: 에너지 전환과 효율 ───────────── */
export function figEfficiency() {
  let s = '';
  const y = 8, h = 34;
  s += box(2, y, 66, h, ['운동 에너지', '100 J'], { size: 10.5, lh: 14 });
  s += arrow(68, y + h / 2, 84, y + h / 2);
  s += box(84, y, 48, h, ['발전기'], { size: 11, rx: 8, sw: 1.6, fill: '#ededed' });
  s += arrow(132, y + h / 2, 148, y + h / 2);
  s += box(148, y, 66, h, ['전기 에너지', '㉠ J'], { size: 10.5, lh: 14 });
  s += arrow(214, y + h / 2, 230, y + h / 2);
  s += box(230, y, 42, h, ['전구'], { size: 11, rx: 8, sw: 1.6, fill: '#ededed' });
  s += arrow(272, y + h / 2, 288, y + h / 2);
  s += box(288, y, 60, h, ['빛에너지', '15 J'], { size: 10.5, lh: 14 });
  s += arrow(108, y + h, 108, 66);
  s += box(74, 66, 68, h, ['열에너지 등', '40 J'], { size: 10.5, lh: 14 });
  s += arrow(251, y + h, 251, 66);
  s += box(217, 66, 68, h, ['열에너지 등', '㉡ J'], { size: 10.5, lh: 14 });
  return svg(352, 104, s);
}
