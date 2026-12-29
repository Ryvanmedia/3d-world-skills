// The page in the browser that browser.sh keeps open. Gives up after LIMIT seconds, so nothing hangs.
// CDP_PORT picks the debugging port (default 9333).
const { chromium } = require("playwright");
module.exports = async (limit = 80) => {
  setTimeout(() => { console.log("Took too long"); process.exit(2); }, (process.env.LIMIT ?? limit) * 1000);
  const b = await chromium.connectOverCDP(`http://127.0.0.1:${process.env.CDP_PORT ?? 9333}`);
  return b.contexts()[0].pages()[0];
};
