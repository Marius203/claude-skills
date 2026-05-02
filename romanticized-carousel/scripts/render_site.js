/**
 * render_site.js — headless browser capture for romanticized carousel.
 *
 * Usage (from Claude's bash):
 *   node render_site.js <URL> <OUTPUT_DIR>
 *
 * Works with:
 *   - Claude Artifact URLs (claudeusercontent.com) — direct Playwright (web_fetch is blocked for these)
 *   - Vercel deployments (*.vercel.app or custom domain on Vercel) — direct Playwright
 *   - Any public live URL
 *   - For Vercel with deployment protection: use the Vercel tool get_access_to_vercel_url FIRST
 *     to create a bypass URL, then pass that URL here.
 *
 * What it does:
 *   1. Navigate at 1600x1000 @ 2x density
 *   2. Wait for networkidle + font load
 *   3. Scroll top-to-bottom in 400px steps with 180ms delays (triggers lazy-loaded images)
 *   4. Capture full-page screenshot
 *   5. For each element with an ID, capture it individually (cleaner than cropping full-page)
 *   6. Dump DOM measurements so the composition step has exact coordinates
 *
 * Output in OUTPUT_DIR:
 *   fullpage.png
 *   section_<id>.png   (one per element with an ID)
 *   dom_map.json       (DOM structure with positions)
 */

const { chromium } = require('/home/claude/.npm-global/lib/node_modules/playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const [, , URL, OUT_DIR] = process.argv;
  if (!URL || !OUT_DIR) {
    console.error("Usage: node render_site.js <URL> <OUT_DIR>");
    process.exit(1);
  }
  fs.mkdirSync(OUT_DIR, { recursive: true });

  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 1600, height: 1000 },
    deviceScaleFactor: 2,
  });
  const page = await ctx.newPage();

  console.log(`[render] navigating to ${URL}`);
  await page.goto(URL, { waitUntil: "networkidle", timeout: 60000 });
  await page.waitForTimeout(3500);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(1200);

  // Scroll through to trigger lazy-loaded images
  console.log("[render] scrolling to warm up lazy loading");
  await page.evaluate(async () => {
    await new Promise((resolve) => {
      let y = 0;
      const tick = () => {
        window.scrollTo(0, y);
        y += 400;
        if (y < document.body.scrollHeight) setTimeout(tick, 180);
        else resolve();
      };
      tick();
    });
  });
  await page.waitForTimeout(2500);
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(1200);

  // Full-page capture
  console.log("[render] capturing full page");
  await page.screenshot({ path: path.join(OUT_DIR, "fullpage.png"), fullPage: true });

  // Enumerate all elements with IDs; capture each
  const domMap = await page.evaluate(() => {
    const items = [];
    document.querySelectorAll('[id]').forEach(el => {
      const r = el.getBoundingClientRect();
      items.push({
        id: el.id,
        tag: el.tagName,
        y: Math.round(r.top + window.pageYOffset),
        h: Math.round(r.height),
        w: Math.round(r.width),
        textPreview: (el.innerText || '').replace(/\s+/g, ' ').slice(0, 120),
      });
    });
    // Also enumerate <main>'s direct children for sites without IDs
    const main = document.querySelector('main');
    const mainChildren = [];
    if (main) {
      Array.from(main.children).forEach((c, i) => {
        const r = c.getBoundingClientRect();
        mainChildren.push({
          idx: i,
          tag: c.tagName,
          cls: (c.className || '').toString().slice(0, 80),
          y: Math.round(r.top + window.pageYOffset),
          h: Math.round(r.height),
          textPreview: (c.innerText || '').replace(/\s+/g, ' ').slice(0, 120),
        });
      });
    }
    return { items, mainChildren };
  });
  fs.writeFileSync(path.join(OUT_DIR, "dom_map.json"), JSON.stringify(domMap, null, 2));

  // Per-section screenshots (prefer by ID, fall back to main-child indexing)
  for (const item of domMap.items) {
    const el = await page.$(`#${CSS.escape(item.id)}`);
    if (!el) continue;
    try {
      await page.evaluate((id) => document.getElementById(id)?.scrollIntoView({ block: 'start' }), item.id);
      await page.waitForTimeout(900);
      await el.screenshot({ path: path.join(OUT_DIR, `section_${item.id}.png`) });
      console.log(`[render] captured #${item.id} (${item.h}px tall)`);
    } catch (e) {
      console.error(`[render] failed to capture #${item.id}: ${e.message}`);
    }
  }

  await browser.close();
  console.log("[render] done");
})();
