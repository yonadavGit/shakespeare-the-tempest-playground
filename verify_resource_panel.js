const path = require("path");
const { chromium } = require("/Users/yon/projects/sefaria/Sefaria-Project/node_modules/playwright");

const fileUrl = "file://" + path.resolve(__dirname, "tempest-sefaria-inspired-reader.html");

async function check(viewport, screenshotName) {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport });
  await page.goto(fileUrl);
  await page.click('.segment[data-ref="1.1.003"]');
  await page.waitForSelector(".resourcePanel.open");
  await page.waitForTimeout(250);
  const metrics = await page.evaluate(() => {
    const panel = document.querySelector(".resourcePanel");
    const panelBox = panel.getBoundingClientRect();
    const actButtons = document.querySelectorAll("#actGrid .chapterButton").length;
    const sceneButtons = document.querySelectorAll("#sceneList .tocButton").length;
    const currentActs = document.querySelectorAll("#actGrid .chapterButton.current").length;
    const currentScenes = document.querySelectorAll("#sceneList .tocButton.current").length;
    return {
      panelVisible: panelBox.width > 0 && panelBox.height > 0,
      panelLeft: panelBox.left,
      panelTop: panelBox.top,
      panelRight: panelBox.right,
      panelBottom: panelBox.bottom,
      viewportWidth: window.innerWidth,
      viewportHeight: window.innerHeight,
      bodyScrollWidth: document.body.scrollWidth,
      actButtons,
      sceneButtons,
      currentActs,
      currentScenes,
    };
  });
  if (!metrics.panelVisible) throw new Error(`${screenshotName}: resource panel is not visible`);
  if (metrics.bodyScrollWidth > metrics.viewportWidth + 1) {
    throw new Error(`${screenshotName}: horizontal overflow ${metrics.bodyScrollWidth} > ${metrics.viewportWidth}`);
  }
  if (metrics.actButtons < 5) throw new Error(`${screenshotName}: expected act buttons`);
  if (metrics.sceneButtons < 9) throw new Error(`${screenshotName}: expected scene buttons`);
  if (metrics.currentActs !== 1) throw new Error(`${screenshotName}: expected one current act`);
  await page.screenshot({ path: screenshotName, fullPage: false });
  await browser.close();
  return metrics;
}

(async () => {
  const mobile = await check({ width: 390, height: 844 }, "mobile-resource-panel-check.png");
  const desktop = await check({ width: 2048, height: 997 }, "desktop-resource-panel-check.png");
  console.log(JSON.stringify({ mobile, desktop }, null, 2));
})().catch(error => {
  console.error(error);
  process.exit(1);
});
