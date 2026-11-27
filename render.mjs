// Render page.html (1024x1024) to entry.png via Playwright Chromium (headless).
// Usage: node render.mjs [out.png]
// Exit 1 on console errors or vertical overflow of .page.
import { chromium } from 'playwright-core';
import { writeFileSync } from 'node:fs';

const out = process.argv[2] || (process.env.HOME + '/workspace/makefun/news-image-20261127-v4push/entry.png');
const url = 'file://' + process.env.HOME + '/workspace/makefun/news-image-20261127-v4push/page.html';
const exe = process.env.HOME + '/.cache/ms-playwright/chromium-1148/chrome-linux/chrome';
const browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1024, height: 1024 }, deviceScaleFactor: 1 });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));
await page.goto(url, { waitUntil: 'load' });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);
const metrics = await page.evaluate(() => {
  const el = document.querySelector('.page');
  return { scrollH: el.scrollHeight, scrollW: el.scrollWidth, clientH: el.clientHeight };
});
console.log('metrics:', JSON.stringify(metrics));
const buf = await page.screenshot({ type: 'png' });
writeFileSync(out, buf);
console.log(out + ': ' + buf.length + ' bytes, console errors: ' + errors.length + (errors.length ? ' -> ' + errors.join(' | ') : ''));
await browser.close();
process.exit(errors.length || metrics.scrollH > 1024 ? 1 : 0);
