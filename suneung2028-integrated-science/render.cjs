// Render exam.html and answers.html to PDF (and optional PNG page previews).
// Usage: node render.cjs [--png <dir>] [--scale <n>]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const EXAM_PDF = '2028_수능대비_통합과학_모의고사_문제지.pdf';
const ANS_PDF = '2028_수능대비_통합과학_모의고사_정답및해설.pdf';

(async () => {
  const args = process.argv.slice(2);
  const pngDir = args.includes('--png') ? args[args.indexOf('--png') + 1] : null;
  const scale = args.includes('--scale') ? Number(args[args.indexOf('--scale') + 1]) : 1;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: scale });
  const page = await ctx.newPage();
  page.on('console', (m) => { if (m.type() === 'error') console.error('console:', m.text()); });
  page.on('pageerror', (e) => console.error('pageerror:', e.message));

  await page.emulateMedia({ media: 'print' });
  await page.goto('file://' + path.join(DIR, 'exam.html'));
  await page.waitForFunction(() => window.__layoutDone === true, null, { timeout: 30000 });
  const n = await page.evaluate(() => window.__pageCount);
  const overflow = await page.evaluate(() => Array.from(document.querySelectorAll('.col')).map((c, i) => [i, c.scrollHeight - c.clientHeight]).filter(([, d]) => d > 1));
  console.log('exam pages:', n, overflow.length ? 'OVERFLOW ' + JSON.stringify(overflow) : 'no overflow');
  await page.pdf({ path: path.join(DIR, EXAM_PDF), preferCSSPageSize: true, printBackground: true });
  if (pngDir) {
    fs.mkdirSync(pngDir, { recursive: true });
    const pages = await page.$$('.page');
    for (let i = 0; i < pages.length; i++) {
      await pages[i].screenshot({ path: path.join(pngDir, `exam-p${i + 1}.png`) });
    }
  }

  await page.goto('file://' + path.join(DIR, 'answers.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(DIR, ANS_PDF), preferCSSPageSize: true, printBackground: true,
    displayHeaderFooter: true, headerTemplate: '<div></div>',
    footerTemplate: '<div style="width:100%;text-align:center;font-size:8px;color:#555;font-family:\'Noto Sans CJK KR\',sans-serif">통합과학 모의고사 정답 및 해설 · <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  if (pngDir) {
    await page.emulateMedia({ media: 'screen' });
    await page.setViewportSize({ width: 794, height: 1123 });
    await page.screenshot({ path: path.join(pngDir, 'answers-full.png'), fullPage: true });
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
