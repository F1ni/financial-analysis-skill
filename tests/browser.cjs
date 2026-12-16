// Optional developer check. Requires Chrome and Playwright outside the skill.
const {chromium} = require("playwright");
const assert = require("node:assert/strict");
const path = require("node:path");
const {pathToFileURL} = require("node:url");

(async () => {
  const stem = process.argv[2];
  assert(stem, "Pass a published report stem (without .html)");
  const file = path.resolve(stem.endsWith(".html") ? stem : stem + ".html");
  const browser = await chromium.launch({channel: "chrome"});
  try {
    const ctx = await browser.newContext({offline: true, hasTouch: true});
    const page = await ctx.newPage();
    page.setDefaultTimeout(5000);
    const remote = [];
    page.on("request", r => { if (/^https?:/.test(r.url())) remote.push(r.url()); });

    await page.emulateMedia({media: "screen"});
    await page.goto(pathToFileURL(file).href);
    assert.equal(await page.locator("script").count(), 0, "HTML must remain zero-JS");
    assert(await page.evaluate(() => {
      const ids = [...document.querySelectorAll("[id]")].map(e => e.id);
      return new Set(ids).size === ids.length && [...document.querySelectorAll('a[href^="#"],[popovertarget]')]
        .every(e => ids.includes(e.getAttribute("popovertarget") || e.hash.slice(1)));
    }), "All IDs must be unique and every fragment/popover target must exist");

    // Default state: Warm Light Mode + Study Aids ON
    const lightBg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    assert(lightBg.includes("250, 248, 244"), `Expected warm light bg, got ${lightBg}`);

    const terms = page.locator(".word");
    const termCount = await terms.count();
    assert(termCount > 0, "Expected glossary terms in Study Aids ON default");
    assert.equal(termCount, await page.locator(".entry").count());

    // Toggle Study Aids OFF -> dotted buttons, study notes, and glossary hide; detail blocks stay visible
    await page.locator('label[for="toggle-study"]').click();
    assert.equal(await page.locator(".glossary-section").isVisible(), false);
    assert.equal(await terms.first().isVisible(), false);
    assert.equal(await page.locator(".word-plain").first().isVisible(), true);
    if (await page.locator(".detail-block").count() > 0) {
      assert.equal(await page.locator(".detail-block").first().isVisible(), true);
    }

    // Toggle Study Aids back ON
    await page.locator('label[for="toggle-study"]').click();
    assert.equal(await page.locator(".glossary-section").isVisible(), true);
    assert.equal(await terms.first().isVisible(), true);

    // Toggle Dark Mode ON and back OFF
    await page.locator('label[for="toggle-theme"]').click();
    const darkBg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    assert(darkBg.includes("20, 23, 22"), `Expected dark bg, got ${darkBg}`);
    await page.locator('label[for="toggle-theme"]').click();

    // Responsive overflow & popover checks
    for (const width of [1366, 390, 320]) {
      await page.setViewportSize({width, height: 850});
      assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),
        `Horizontal overflow at ${width}px`);
      const firstTerm = terms.first();
      await firstTerm.evaluate(e => e.scrollIntoView({block: "center"}));
      if (width === 1366) {
        await firstTerm.focus();
        await page.keyboard.press("Enter");
      } else {
        await firstTerm.tap();
      }
      const panel = page.locator(".meaning:popover-open");
      await panel.waitFor();
      assert(await panel.evaluate(e => e.scrollWidth <= e.clientWidth + 1 && e.getBoundingClientRect().right <= innerWidth + 1));
      if (process.env.REPORT_PREVIEW && width !== 320) {
        await page.screenshot({path: path.resolve(process.env.REPORT_PREVIEW + width + ".png")});
      }
      if (width === 1366) {
        await page.keyboard.press("Escape");
      } else {
        await panel.locator("button").tap();
      }
      assert.equal(await panel.count(), 0);
    }

    // Print check
    await page.setViewportSize({width: 673, height: 960});
    await page.emulateMedia({media: "print"});
    assert(await page.evaluate(() =>
      [...document.querySelectorAll(".word,.meaning,.reading-controls")].every(e => !e.getClientRects().length)
      && [...document.querySelectorAll(".entry")].every(e => e.getClientRects().length)
      && [...document.querySelectorAll("table")].every(e => e.getBoundingClientRect().right <= innerWidth + 1)
    ));
    const pdf = await page.pdf({format: "A4", printBackground: true});
    assert(pdf.length > 10000);
    assert.deepEqual(remote, []);
    console.log("Verified:", path.basename(file), "|", termCount, "definitions |", pdf.length, "A4 bytes");
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err); process.exitCode = 1; });
