// 흑백 선화(線畵) 그림을 만들기 위한 SVG 도우미 함수 모음

export const FONT = "'Nanum Myeongjo','Noto Serif KR','Liberation Serif',serif";
export const ITALIC = "'Liberation Serif','Times New Roman',serif";

const r2 = (n) => Math.round(n * 100) / 100;

export function svg(w, h, body, o = {}) {
  const cls = o.cls ? ` ${o.cls}` : '';
  return `<svg class="fig${cls}" xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="${FONT}" font-size="12" fill="#000">${body}</svg>`;
}

// 글자. o: size, anchor(start|middle|end), bold, it(이탤릭 변수), fill, rot
export function t(x, y, s, o = {}) {
  const a = [`x="${r2(x)}"`, `y="${r2(y)}"`, `text-anchor="${o.anchor || 'middle'}"`];
  if (o.size) a.push(`font-size="${o.size}"`);
  if (o.bold) a.push('font-weight="700"');
  if (o.it) a.push('font-style="italic"', `font-family="${ITALIC}"`);
  if (o.fill) a.push(`fill="${o.fill}"`);
  if (o.rot) a.push(`transform="rotate(${o.rot} ${r2(x)} ${r2(y)})"`);
  return `<text ${a.join(' ')}>${s}</text>`;
}

// 이탤릭 변수 조각(tspan)
export const iv = (s) => `<tspan font-style="italic" font-family="${ITALIC}">${s}</tspan>`;

function strokeAttrs(o = {}) {
  const a = [`stroke="${o.stroke || '#000'}"`, `stroke-width="${o.sw ?? 1}"`];
  if (o.dash) a.push(`stroke-dasharray="${o.dash}"`);
  if (o.cap) a.push(`stroke-linecap="${o.cap}"`);
  if (o.join) a.push(`stroke-linejoin="${o.join}"`);
  return a.join(' ');
}

export function line(x1, y1, x2, y2, o = {}) {
  return `<line x1="${r2(x1)}" y1="${r2(y1)}" x2="${r2(x2)}" y2="${r2(y2)}" ${strokeAttrs(o)}/>`;
}

export function rect(x, y, w, h, o = {}) {
  const rx = o.rx ? ` rx="${o.rx}"` : '';
  return `<rect x="${r2(x)}" y="${r2(y)}" width="${r2(w)}" height="${r2(h)}"${rx} fill="${o.fill || 'none'}" ${strokeAttrs(o)}/>`;
}

export function circle(cx, cy, r, o = {}) {
  return `<circle cx="${r2(cx)}" cy="${r2(cy)}" r="${r2(r)}" fill="${o.fill || 'none'}" ${strokeAttrs(o)}/>`;
}

export function ellipse(cx, cy, rx, ry, o = {}) {
  return `<ellipse cx="${r2(cx)}" cy="${r2(cy)}" rx="${r2(rx)}" ry="${r2(ry)}" fill="${o.fill || 'none'}" ${strokeAttrs(o)}/>`;
}

export function path(d, o = {}) {
  return `<path d="${d}" fill="${o.fill || 'none'}" ${strokeAttrs(o)}/>`;
}

export function poly(points, o = {}) {
  const p = points.map(([x, y]) => `${r2(x)},${r2(y)}`).join(' ');
  const tag = o.closed === false ? 'polyline' : 'polygon';
  return `<${tag} points="${p}" fill="${o.fill || 'none'}" ${strokeAttrs(o)}/>`;
}

// 화살표: 머리를 다각형으로 직접 그린다(마커 미사용).
export function arrow(x1, y1, x2, y2, o = {}) {
  const hl = o.hl ?? 7;
  const hw = o.hw ?? 5;
  const dx = x2 - x1;
  const dy = y2 - y1;
  const len = Math.hypot(dx, dy) || 1;
  const ux = dx / len;
  const uy = dy / len;
  const bx = x2 - ux * hl;
  const by = y2 - uy * hl;
  const nx = -uy;
  const ny = ux;
  const head = `<polygon points="${r2(x2)},${r2(y2)} ${r2(bx + nx * hw / 2)},${r2(by + ny * hw / 2)} ${r2(bx - nx * hw / 2)},${r2(by - ny * hw / 2)}" fill="${o.stroke || '#000'}"/>`;
  let out = line(x1, y1, bx, by, o) + head;
  if (o.both) {
    const cx = x1 + ux * hl;
    const cy = y1 + uy * hl;
    out = line(cx, cy, bx, by, o) + head +
      `<polygon points="${r2(x1)},${r2(y1)} ${r2(cx + nx * hw / 2)},${r2(cy + ny * hw / 2)} ${r2(cx - nx * hw / 2)},${r2(cy - ny * hw / 2)}" fill="${o.stroke || '#000'}"/>`;
  }
  return out;
}

// 글자가 들어 있는 상자. lines: 문자열 배열
export function box(x, y, w, h, lines, o = {}) {
  const size = o.size || 11;
  const lh = o.lh || size + 3;
  const n = lines.length;
  const y0 = y + h / 2 - ((n - 1) * lh) / 2 + size * 0.36;
  let out = rect(x, y, w, h, { rx: o.rx, fill: o.fill || '#fff', sw: o.sw ?? 1, dash: o.dash });
  lines.forEach((s, i) => {
    out += t(x + w / 2, y0 + i * lh, s, { size, bold: o.bold });
  });
  return out;
}

// 빗금(지면·벽 표현)
export function hatch(x, y, w, h, o = {}) {
  const step = o.step || 5;
  let out = '';
  for (let k = -h; k < w; k += step) {
    const xa = Math.max(x, x + k);
    const ya = y + h - Math.max(0, -k);
    const xb = Math.min(x + w, x + k + h);
    const yb = y + h - (xb - (x + k));
    if (xb > xa) out += line(xa, ya, xb, yb, { sw: 0.6 });
  }
  return out;
}
