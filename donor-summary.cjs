// donor-summary.js -- writes impact-page/donor-summary.json for whatatrip.com/impact.
//
// Nirvan (Dec 15, 2026): the impact page's note says "it wouldn't exist without our N generous
// donors, with donations ranging from $5 to $TOP", where N and TOP must match the donor wall.
// The wall is the only place that counts people exactly (named people once, plus every
// anonymous gift, plus challenge makers and fundraisers), so rather than copy its rules
// we open the live wall in headless Chrome and read what it worked out:
//   window.WAT_DONOR_COUNT   -- the people count the wall shows
//   window.DW_LEVEL_STATS    -- per level: n, given, who[] (lower-case names), min
// The top donor is the one person in the highest level that has anyone in it. If that
// level ever holds more than one person, the largest total in master-donors.json among
// them decides. Anonymous donors are never named.
//
// Needs Google Chrome (preinstalled on GitHub's ubuntu runners) and puppeteer-core.
const fs = require('fs');
const puppeteer = require('puppeteer-core');

const URL = 'https://whatatrip.com/donors';
const OUT = 'impact-page/donor-summary.json';
const CHROME = process.env.CHROME_PATH || '/usr/bin/google-chrome';

(async () => {
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: 'new', args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: 1300, height: 900 });
    await page.goto(URL, { waitUntil: 'networkidle2', timeout: 60000 });
    await page.waitForFunction(
      () => window.WAT_DONOR_COUNT > 0 && window.DW_LEVEL_STATS && Object.keys(window.DW_LEVEL_STATS).length > 0,
      { timeout: 60000 });
    // let the live feed land and the wall repaint once more
    await new Promise(r => setTimeout(r, 4000));
    const wall = await page.evaluate(() => {
      const S = window.DW_LEVEL_STATS, levels = [];
      Object.keys(S).forEach(k => levels.push(Object.assign({ key: k }, S[k])));
      // display names as the wall prints them, keyed by lower-case name
      const names = {};
      document.querySelectorAll('.dw-name').forEach(e => {
        const t = (e.textContent || '').replace(/\s+/g, ' ').trim();
        if (t) names[t.toLowerCase()] = t;
      });
      return { count: window.WAT_DONOR_COUNT, levels, names };
    });

    const levels = wall.levels.filter(l => typeof l.min === 'number');
    const real = w => !/^anon/i.test(w);
    const filled = levels.filter(l => (l.who || []).some(real)).sort((a, b) => b.min - a.min);
    const lowest = levels.slice().sort((a, b) => a.min - b.min)[0];
    const top = filled[0];
    if (!top || !lowest) throw new Error('wall levels missing');

    let who = top.who.filter(real), given = top.given;
    if (who.length > 1) {
      // more than one person in the top level: the master list decides, by each person's own gifts
      const m = JSON.parse(fs.readFileSync('master-donors.json', 'utf8'));
      const tot = {};
      (m.gifts || []).forEach(g => { if (!g.anonymous) { const k = String(g.name).toLowerCase().trim(); tot[k] = (tot[k] || 0) + Number(g.amount || 0); } });
      who.sort((a, b) => (tot[b] || 0) - (tot[a] || 0));
      given = tot[who[0]] || 0;
    }
    const key = who[0];
    const summary = {
      updated: new Date().toISOString(),
      source: URL,
      donors: wall.count,
      smallest_level: { label: lowest.label, min: lowest.min, key: lowest.key },
      top_donor: {
        name: wall.names[key] || key.replace(/\b\w/g, c => c.toUpperCase()),
        slug: key.replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, '-')   /* same as the wall's donorSlug */.replace(/^-|-$/g, ''),
        given: Math.round(given),
        level: top.label
      }
    };
    const prev = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : null;
    const same = prev && JSON.stringify(Object.assign({}, prev, { updated: '' })) === JSON.stringify(Object.assign({}, summary, { updated: '' }));
    if (!same) fs.writeFileSync(OUT, JSON.stringify(summary, null, 2) + '\n');
    console.log(same ? 'donor summary unchanged' : 'donor summary written', JSON.stringify(summary));
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
