// Generates the world map (item 7) as an SVG fragment.
// Usage: node map.js <path-to-node_modules> > map.svg
const path = require('path');
const nm = process.argv[2];
const topo = require(path.join(nm, 'world-atlas/countries-110m.json'));
const { feature, mesh } = require(path.join(nm, 'topojson-client'));
const d3 = require(path.join(nm, 'd3-geo'));

const W = 340, H = 130;
const countries = feature(topo, topo.objects.countries);
const land = { type: 'FeatureCollection', features: countries.features.filter(f => f.properties.name !== 'Antarctica') };
const projection = d3.geoEquirectangular()
  .center([0, 12])
  .scale(54)
  .translate([W / 2, H / 2]);
const pathGen = d3.geoPath(projection);
const borders = mesh(topo, topo.objects.countries, (a, b) => a !== b);

const r = (n) => Math.round(n * 10) / 10;
let out = [];
out.push(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" class="fig map">`);
out.push(`<rect x="0.5" y="0.5" width="${W - 1}" height="${H - 1}" fill="#fff" stroke="#000" stroke-width="0.8"/>`);
out.push(`<defs><clipPath id="mapclip"><rect x="1" y="1" width="${W - 2}" height="${H - 2}"/></clipPath></defs>`);
out.push(`<g clip-path="url(#mapclip)">`);
// graticule lines every 30 degrees
for (let lat = -60; lat <= 60; lat += 30) {
  const [x0, y] = projection([-179.9, lat]);
  const [x1] = projection([179.9, lat]);
  out.push(`<line x1="${r(x0)}" y1="${r(y)}" x2="${r(x1)}" y2="${r(y)}" stroke="#888" stroke-width="${lat === 0 ? 0.7 : 0.4}" stroke-dasharray="${lat === 0 ? '' : '2 2'}"/>`);
}
for (let lon = -150; lon <= 180; lon += 30) {
  const [x, y0] = projection([lon, 85]);
  const [, y1] = projection([lon, -85]);
  out.push(`<line x1="${r(x)}" y1="${r(y0)}" x2="${r(x)}" y2="${r(y1)}" stroke="#888" stroke-width="${lon === 0 ? 0.7 : 0.4}" stroke-dasharray="${lon === 0 ? '' : '2 2'}"/>`);
}
out.push(`<path d="${pathGen(land)}" fill="#d4d4d4" stroke="none"/>`);
out.push(`<path d="${pathGen(borders)}" fill="none" stroke="#fff" stroke-width="0.35"/>`);
out.push(`</g>`);
// axis labels
const [, yEq] = projection([0, 0]);
out.push(`<text x="4" y="${r(yEq - 2)}" font-size="7" font-family="Noto Sans CJK KR">0°</text>`);
const [x0m] = projection([0, 0]);
out.push(`<text x="${r(x0m + 2)}" y="${H - 4}" font-size="7" font-family="Noto Sans CJK KR">0°</text>`);
// marked places
const pts = [
  ['A', [45, 23.5], [6, -4]],
  ['B', [78.5, 22], [6, -3]],
  ['C', [101, 15.5], [6, 4]],
  ['D', [-102, 23.5], [-13, -4]],
];
for (const [label, ll, off] of pts) {
  const [x, y] = projection(ll);
  out.push(`<circle cx="${r(x)}" cy="${r(y)}" r="2.6" fill="#000"/>`);
  out.push(`<text x="${r(x + off[0])}" y="${r(y + off[1])}" font-size="11" font-weight="700" font-family="Noto Sans CJK KR">${label}</text>`);
}
out.push(`</svg>`);
process.stdout.write(out.join('\n'));
