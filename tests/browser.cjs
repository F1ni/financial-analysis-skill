// Optional developer check. Requires Chrome and Playwright outside the skill.
const {chromium} = require("playwright");
const assert = require("node:assert/strict");
const path = require("node:path");
const {pathToFileURL} = require("node:url");

(async () => {
  const stem = process.argv[2];
  assert(stem, "Pass a published Cloudflare output stem");
  const browser = await chromium.launch({channel: "chrome"});
  try {
    const ctx = await browser.newContext({offline:true, hasTouch:true});
    const page = await ctx.newPage();
    page.setDefaultTimeout(4500);
    const remote = [];
    page.on("request", r => { if (/^https?:/.test(r.url())) remote.push(r.url()); });
    for (const mode of ["beginner","normal"]) {
      const file = path.resolve(stem + "-" + mode + ".html");
      const teaching = mode === "beginner";
      await page.emulateMedia({media:"screen"});
      await page.goto(pathToFileURL(file).href);
      assert.equal(await page.locator("figure").count(),2);
      assert.equal(await page.locator("details").count(),teaching ? 3 : 0);
      assert.equal(await page.locator("script").count(),0);
      assert(await page.evaluate(() => {
        const ids = [...document.querySelectorAll("[id]")].map(e=>e.id);
        return new Set(ids).size===ids.length && [...document.querySelectorAll('a[href^="#"],[popovertarget]')]
          .every(e=>ids.includes(e.getAttribute("popovertarget") || e.hash.slice(1)));
      }));
      const terms = page.locator(".word");
      const count = await terms.count();
      assert.equal(count,await page.locator(".entry").count());
      assert.equal(count>0,teaching);
      for(const width of [1366,390,320]) {
        await page.setViewportSize({width,height:850});
        assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
        if (!teaching) continue;
        const term = terms.filter({hasText:/^dollar-based net retention$/i}).first();
        await term.evaluate(e=>e.scrollIntoView({block:"center"}));
        if (width===1366) {
          await term.focus();
          await page.keyboard.press("Enter");
        } else await term.tap();
        const panel = page.locator(".meaning:popover-open");
        await panel.waitFor();
        assert(await panel.evaluate(e=>e.scrollWidth<=e.clientWidth+1 && e.getBoundingClientRect().right<=innerWidth+1));
        if (process.env.REPORT_PREVIEW && width!==320)
          await page.screenshot({path:path.resolve(process.env.REPORT_PREVIEW + width + ".png")});
        if(width===1366) {
          await page.keyboard.press("Escape");
          assert(await term.evaluate(e=>e===document.activeElement));
        } else await panel.locator("button").tap();
        assert.equal(await panel.count(),0);
      }
      await page.setViewportSize({width:673,height:960});
      await page.evaluate(()=>document.querySelectorAll("details").forEach(d=>d.open=false));
      await page.emulateMedia({media:"print"});
      assert(await page.evaluate(()=>[...document.querySelectorAll(".word,.meaning")].every(e=>!e.getClientRects().length)
        && [...document.querySelectorAll(".entry")].every(e=>e.getClientRects().length)
        && [...document.querySelectorAll("table")].every(e=>e.getBoundingClientRect().right<=innerWidth+1)));
      const pdf = await page.pdf({format:"A4",printBackground:true});
      assert(pdf.length>10000);
      console.log(mode, count, "definitions,", pdf.length, "A4 bytes");
    }
    assert.deepEqual(remote,[]);
  } finally {
    await browser.close();
  }
})().catch(err=>{console.error(err);process.exitCode=1;});
