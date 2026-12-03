const { chromium } = require("playwright");
const { mkdir } = require("node:fs/promises");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

async function main() {
  const [html, outdir] = process.argv.slice(2);
  const pageUrl = pathToFileURL(path.resolve(html));
  await mkdir(outdir, { recursive: true });

  const browser = await chromium.launch({ executablePath: process.env.CHROME });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
    for (let frame = 0; frame < 4; frame++) {
      pageUrl.hash = "t=" + frame;
      await page.goto(pageUrl.href);
      await page.reload();
      await page.screenshot({ path: path.join(outdir, frame + ".png") });
    }
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
