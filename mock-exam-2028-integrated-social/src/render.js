// Render exam.html and answers.html to PDF (and optional PNG previews of exam pages).
// Usage: node render.js <dir-with-html> [preview-dir]
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = path.resolve(process.argv[2] || '..');
  const previewDir = process.argv[3];
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: 1 });

  await page.goto('file://' + path.join(dir, 'exam.html'));
  await page.waitForFunction(() => window.__ready === true, null, { timeout: 30000 });
  const n = await page.evaluate(() => window.__pages);
  const overflow = await page.evaluate(() =>
    Array.from(document.querySelectorAll('.col')).filter(c => c.scrollHeight > c.clientHeight + 1)
      .map(c => Array.from(c.querySelectorAll('.item')).map(i => i.id).join(',')));
  console.log('exam pages:', n, overflow.length ? 'OVERFLOW in ' + overflow.join(' | ') : 'no overflow');
  const placement = await page.evaluate(() => Array.from(document.querySelectorAll('.page')).map((p, i) =>
    `p${i + 1}: ` + Array.from(p.querySelectorAll('.col')).map(c => '[' + Array.from(c.querySelectorAll('.item')).map(x => x.id.slice(1)).join(' ') + ']').join(' ')));
  console.log(placement.join('\n'));
  await page.pdf({ path: path.join(dir, '2028_통합사회_모의고사_문제지.pdf'), preferCSSPageSize: true, printBackground: true });
  if (previewDir) {
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: path.join(previewDir, `exam-p${i + 1}.png`) });
    }
  }

  await page.goto('file://' + path.join(dir, 'answers.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(dir, '2028_통합사회_모의고사_정답및해설.pdf'), preferCSSPageSize: true, printBackground: true });
  await browser.close();
})();
