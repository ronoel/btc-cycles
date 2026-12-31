// Regression tests for the page's pure logic, run against index.html itself (no browser, no deps):
//   node scripts/test_page.js [path/to/index.html]
// Each block names the defect it guards. The functions are lifted out of the page's script by name and
// evaluated in an isolated context, so the page is tested as shipped, not a copy of its code.
const fs = require('fs'), vm = require('vm'), path = require('path');
const page = fs.readFileSync(process.argv[2] || path.join(__dirname, '..', 'index.html'), 'utf8');
const js = page.slice(page.lastIndexOf('<script>') + 8, page.lastIndexOf('</script>'));

function grab(name) {                 // `function name(...){...}` or `const name=...;` / `let name=...;`
  const re = name.replace(/[$]/g, '\\$&');
  let i = js.search(new RegExp('\\nfunction ' + re + '\\('));
  if (i >= 0) {
    i += 1; let d = 0, k = js.indexOf('{', i);
    for (; ; k++) { if (js[k] === '{') d++; else if (js[k] === '}' && --d === 0) break }
    return js.slice(i, k + 1);
  }
  const m = js.match(new RegExp('\\n((?:const|let) ' + re + '=[\\s\\S]*?;)\\n'));
  if (!m) throw new Error('not found in page: ' + name);
  return m[1];
}
const li = js.indexOf('const L={'); let d = 0, k = js.indexOf('{', li);
for (; ; k++) { if (js[k] === '{') d++; else if (js[k] === '}' && --d === 0) break }
const ctx = { console };
vm.createContext(ctx);
vm.runInContext('var ' + js.slice(li + 6, k + 1) + ';var lang="en";var dailyK=[];var etfData=null;', ctx);
const need = ['t', 'fmt', 'tf', '$', 'isoD', 'LAD_BANDS', 'ETF_BAR', 'PM', 'etfSt', 'verdictAction', 'pmClampY', 'ATH', 'CYCLE_LOW', 'cycleLow', 'isWeeklyClose', 'fD', 'locOf', 'LOC', 'BAND_FIRED', 'bandFired', 'EXIT', 'exitRun', 'LAD_ALLOC', 'planBought', 'nextRead', 'nextAction', 'FAL', 'falDist', 'ocOldest', 'RPH', 'RP_BREAK', 'rpAt', 'rpLive', 'rpProj', 'rpRange', 'rpAxes', 'BS_FAM', 'RULE'];
let missing = [];
for (const n of need) { try { vm.runInContext(grab(n).replace(/^(const|let) /, 'var '), ctx) } catch (e) { missing.push(n) } }

let fail = 0, pass = 0;
const ok = (cond, msg) => { if (cond) pass++; else { fail++; console.log('FAIL', msg) } };
if (missing.length) { console.log('FAIL missing functions:', missing.join(', ')); process.exit(1) }
const run = c => vm.runInContext(c, ctx);

const SHIPPED_BF = run('JSON.stringify(BAND_FIRED)');
run('BAND_FIRED=[null,null,null]');   // these verdict tests start from nothing fired
// Verdict at a price between bands or under all of them must not quote the first band as "x% below" with a
// negative x (code review, Nov 10, 2026: $51K read "starts at $57,000, -12% below today").
for (const p of [74000, 60000, 51000, 47000, 43000, 36000, 30000]) {
  const s = run('verdictAction(' + p + ')');
  ok(!/-\d+%/.test(s) && !/−\d+%/.test(s), 'verdict at ' + p + ' has a negative distance: ' + s);
}
ok(/\$57,000, 23% below/.test(run('verdictAction(74000)')), 'verdict at 74000 names the $57K band');
ok(/\$50,000/.test(run('verdictAction(51000)')), 'verdict at 51000 names the next band down ($50K)');
run('BAND_FIRED=' + SHIPPED_BF);
// The shipped offline fallback (Dec 7, 2026 Monday check: the Dec 6 close, $46,428.74, fired probe and core, not
// capitulation): with no candles the core band must not read "waits" and the plan bar shows 65% bought.
run('dailyK=[]');
ok(run('verdictAction(46700)') !== run('tf("hv_band_wait",t("lad")[1].t,$(50000))'), 'shipped BAND_FIRED: core does not wait offline');
ok(run('planBought()') === 65, 'shipped BAND_FIRED: 65% of the plan is bought: ' + run('planBought()'));
ok(run('verdictAction(42000)') === run('tf("hv_band_wait",t("lad")[2].t,$(44000))'), 'shipped BAND_FIRED: capitulation still waits');
// Above a fired band the verdict must name the next band not yet bought (Dec 7, 2026: with probe and core bought, a
// bounce to $51K read "the $50,000 zone starts 2% below" — a tranche already bought).
ok(/\$44,000/.test(run('verdictAction(51000)')) && !/\$50,000/.test(run('verdictAction(51000)')), 'above fired bands, $51K names $44K: ' + run('verdictAction(51000)'));
ok(/\$44,000/.test(run('verdictAction(58000)')), 'above fired bands, $58K names $44K: ' + run('verdictAction(58000)'));
run('BAND_FIRED=[null,null,null]');   // the gate tests below start from nothing fired
// Probe gate (owner, Nov 21, 2026): inside the probe band the page must not say "buys now" until a completed weekly
// (Sunday) close under $57K has printed — the old price-only verdict said it on an intraday dip with zero such closes.
ok(run('verdictAction(54000)') === run('tf("hv_band_wait",t("lad")[0].t,$(57000))'), 'probe band without a weekly close under $57K waits');
{ const D = 864e5, sun = Date.UTC(2026, 10, 22);    // Sun Nov 22, 2026
  run('dailyK=' + JSON.stringify([{ ts: sun - D, close: 55000, low: 54000 }, { ts: sun, close: 56500, low: 55500 }]));
  run('var realNow=Date.now');
  run('Date.now=()=>' + (sun + 12 * 3600e3));        // Sunday noon: the weekly candle is still open
  ok(run('verdictAction(54000)') === run('tf("hv_band_wait",t("lad")[0].t,$(57000))'), 'an open Sunday candle does not fire the probe');
  run('Date.now=()=>' + (sun + D + 3600e3));         // Monday 01:00 UTC: closed at 56,500
  ok(run('verdictAction(54000)') === run('tf("hv_bought",t("lad")[0].t,fD("2026-11-22"))'), 'a completed weekly close under $57K buys the probe');
  run('dailyK=' + JSON.stringify([{ ts: sun, close: 57000.5, low: 55500 }]));
  ok(run('bandFired(0)') === null, 'a weekly close at/above $57K does not fire the probe');
  // Core and capitulation use the same gate (Nov 21 numbers review): no "buys now" in $44-50K without a weekly
  // close under $50K — the old core column needed Puell < 0.5, which today means ~$38K.
  run('dailyK=' + JSON.stringify([{ ts: sun, close: 56500, low: 55500 }]));
  ok(run('verdictAction(47000)') === run('tf("hv_band_wait",t("lad")[1].t,$(50000))'), 'core band without a weekly close under $50K waits');
  ok(run('planBought()') === 20, 'a fired probe is 20% of the plan: ' + run('planBought()'));
  run('dailyK=' + JSON.stringify([{ ts: sun, close: 49000, low: 48000 }]));
  ok(run('verdictAction(47000)') === run('tf("hv_bought",t("lad")[1].t,fD("2026-11-22"))'), 'a weekly close under $50K buys the core');
  ok(run('planBought()') === 65, 'probe and core fired: 65% bought');
  run('dailyK=[]');
  ok(run('planBought()') === 0, 'nothing bought when nothing has fired');
  // Offline (code review, Nov 21): with no candles a band the Monday check recorded as fired must not read
  // "waits", and the plan bar must count it.
  run('dailyK=[];BAND_FIRED=["2026-11-22",null,null]');
  ok(run('verdictAction(54000)') !== run('tf("hv_band_wait",t("lad")[0].t,$(57000))'), 'offline, a typed fired band does not wait');
  ok(run('planBought()') === 20, 'offline, the typed fired probe counts as bought: ' + run('planBought()'));
  run('BAND_FIRED=[null,null,null]');
  // Redesign, Dec 9, 2026: a fired band reads as bought in the firing week too — the verdict said "buys now" right
  // above a plan bar and a price map that already marked the tranche bought. A later re-entry reads the same.
  run('dailyK=' + JSON.stringify([{ ts: sun, close: 56500, low: 55500 }, { ts: sun + 7 * D, close: 62000, low: 60000 }]));
  run('Date.now=()=>' + (sun + 8 * D + 3600e3));     // Monday after the second Sunday
  ok(run('verdictAction(55000)') === run('tf("hv_bought",t("lad")[0].t,fD("2026-11-22"))'), 'a band fired at an earlier close reads as bought');
  run('Date.now=realNow'); }
run('BAND_FIRED=' + SHIPPED_BF);
// PT/ES dates end in an abbreviation dot ("6 de dez."): a template that ends on {1}. rendered "dez.." (Dec 9, 2026).
for (const lg of ['en', 'pt', 'es']) ok(!/\.\./.test(run('lang="' + lg + '";var _v=verdictAction(47000);lang="en";_v')), 'no doubled period in the ' + lg + ' bought verdict');
// Under every band (redesign, Dec 9, 2026): the old verdict said "only the reserved tranche remains" at $30K with the
// capitulation gate not fired — but that tranche still buys at the next weekly close, and the next-buy line said so
// right under it. "Only the reserve" needs all three bought; "below the last band" needs price under it.
ok(run('verdictAction(30000)') === run('tf("hv_under",t("lad")[2].t,$(44000))'), 'under every band with capitulation unfired: it still buys at the weekly close');
run('BAND_FIRED=["2026-12-06","2026-12-06","2026-12-13"]');
ok(run('verdictAction(30000)') === run('t("hv_none")'), 'all three bought, under the last band: only the reserve is left');
ok(run('verdictAction(60000)') === run('t("na_done")'), 'all three bought, above the bands: does not say "below the last band"');
ok(run('nextAction(60000)') === null && run('planBought()') === 100, 'all three bought: no next action, 100% bought');
run('BAND_FIRED=' + SHIPPED_BF);

// Next-buy line (redesign, Dec 9, 2026): the first tranche not yet bought, its gate, its share, the distance and
// the Monday that reads the next weekly close. Shipped state: probe and core bought Dec 6, capitulation waits.
{ const wed = Date.UTC(2026, 11, 9, 7), na = run('nextAction(48710,' + wed + ')');
  ok(na.i === 2 && na.gate === 44000 && na.alloc === 35 && na.pct === 10, 'next action at $48,710 is capitulation, $44K, 35%, 10% below: ' + JSON.stringify(na));
  ok(na.read === Date.UTC(2026, 11, 14), 'next read from Wed Dec 9 is Mon Dec 14');
  ok(run('nextAction(43000,' + wed + ').pct') <= 0, 'price already under the gate: distance is not positive');
  ok(run('nextRead(' + Date.UTC(2026, 11, 13, 23) + ')') === Date.UTC(2026, 11, 14), 'next read from Sunday is the next day');
  ok(run('nextRead(' + Date.UTC(2026, 11, 14, 0, 30) + ')') === Date.UTC(2026, 11, 21), 'on a Monday the next read is a week out');
  run('dailyK=[];BAND_FIRED=[null,null,null]');
  ok(run('nextAction(74000,' + wed + ').i') === 0 && run('nextAction(74000,' + wed + ').pct') === 23, 'nothing fired: the probe is next, 23% below $74K'); }
run('BAND_FIRED=' + SHIPPED_BF);

// Exit from the wait (owner, Dec 31, 2026): without it the last tranche never bought in a recovery. Four completed
// weekly closes in a row above $56,900 from Jan 3, 2027; one at or under it restarts the count; earlier closes never count.
{ const W = 7 * 864e5, s0 = Date.UTC(2027, 0, 3), set = (cl, from) => run('dailyK=' + JSON.stringify(cl.map((c, j) => ({ ts: from + j * W, close: c, low: c }))));
  run('var realNow2=Date.now;Date.now=()=>' + (s0 + 20 * W));
  set([57000, 57000, 57000], s0);
  ok(run('exitRun().c') === 3 && run('bandFired(2)') === null, 'three closes over the exit level do not buy');
  set([57000, 57000, 57000, 56900, 57000, 57000, 57000], s0);
  ok(run('exitRun().c') === 3 && run('bandFired(2)') === null, 'a close at the level restarts the count');
  set([57000, 57000, 57000, 57000, 50000], s0);
  ok(run('bandFired(2)') === '2027-01-24' && run('planBought()') === 100 && run('nextAction(60000)') === null, 'the fourth close buys the last tranche, latched');
  ok(run('bandFired(0)') === '2027-01-31' || run('bandFired(0)') === '2026-12-06', 'the exit does not touch the probe');
  set([60000, 60000, 60000, 60000, 60000], s0 - 5 * W);
  ok(run('exitRun().c') === 0 && run('bandFired(2)') === null, 'closes before Jan 3, 2027 do not count');
  set([57000, 57000, 57000, 57000, 43000], s0);
  ok(run('bandFired(2)') === '2027-01-24', 'the earlier of the two gates dates the purchase');
  set([57000, 57000, 43000, 57000], s0);
  ok(run('bandFired(2)') === '2027-01-17', 'the $44K gate still buys on its own');
  set([57000, 57000, 57000, 57000], s0);
  run('Date.now=()=>' + (s0 + 3 * W + 12 * 3600e3));
  ok(run('exitRun().c') === 3 && run('bandFired(2)') === null, 'an open Sunday candle does not complete the run');
  run('Date.now=realNow2;dailyK=[]'); }
for (const g of ['en', 'pt', 'es'])
  ok(run('L.' + g + '.fal.length') === 4 && run('L.' + g + '.fal_d.length') === 4 && /56[.,]9/.test(run('L.' + g + '.lad[2].c')), g + ': four falsifiers, exit rule in the plan');
// Falsifier tripwires: each distance measures one leg (price, week, count) of the falsifier at the same index of `fal`.
{ const d = run('falDist({p:48710,w:61,act:7,low:40832.87})');
  ok(d.length === run('t("fal").length'), 'one distance per falsifier: ' + d.length);
  ok(d[0].v === 85 && !d[0].hit, '$90K is +85%: ' + d[0].v);
  ok(d[1].v === 9 && !d[1].hit, 'week 70 is 9 weeks from week 61: ' + d[1].v);
  ok(d[2].v === 38 && !d[2].hit, '$30K is 38% below: ' + d[2].v);
  ok(d[3].v === 7 && d[3].hit === false, 'signal count passes through and never reads as reached');
  ok(d.every(x => x.m >= 0 && x.m <= 1), 'meters stay within 0..1');
  const h = run('falDist({p:127000,w:71,act:0,low:29000})');
  ok(h[0].hit && h[1].hit && h[2].hit && h.every(x => x.m >= 0 && x.m <= 1), 'reached levels are flagged and meters clamp');
  ok(run('falDist({p:48710,w:61,act:7,low:29500})')[2].hit, 'a cycle low under $30K counts even after a bounce'); }

// The on-chain stale badge names the oldest reading (Dec 7, 2026: CoinMetrics fills four series to Dec 6 while
// SOPR/Puell/STH stay at Nov 30 — the badge read the realized-price date and would have said Dec 6).
ok(run('ocOldest({realized_price:{d:"2026-12-06"},sopr:{d:"2026-11-30"},nupl:{d:"2026-12-06"}})') === '2026-11-30', 'stale badge uses the oldest on-chain date');
ok(run('ocOldest({})') === null, 'ocOldest of nothing is null');

// The now marker must stay on the drawn scale (code review: $100K drew over the ATH caption).
ok(run('pmClampY(-40)') === run('PM.top') && run('pmClampY(900)') === run('PM.bot') && run('pmClampY(200)') === 200, 'price-map now marker is clamped');

// ETF status: one rule and one threshold for the checklist row (code review: a since-retired card was a hand-set
// 'off' while the row read the live figure).
ok(run('etfSt(1.6)') === 'on' && run('etfSt(0.2)') === 'part' && run('etfSt(-1.55)') === 'off', 'etfSt thresholds');
ok(run('etfSt(ETF_BAR)') === 'on', 'etfSt uses ETF_BAR');

// The price map's cycle low is the lowest daily LOW since the ATH, live from dailyK, not a typed constant: the
// constant read "Cycle low, Jul 1" at $57,800 after Binance printed $57,778 on Nov 20, 2026 (interim check, Nov 21).
// A lower low from before the ATH must not count.
const seedLow = run('CYCLE_LOW.p'), newLow = seedLow - 1000;   // independent of the typed seed
run('dailyK=' + JSON.stringify([{ ts: Date.UTC(2024, 1, 1), close: 43000, low: 42000 },
  { ts: Date.UTC(2026, 10, 21), close: seedLow, low: newLow }, { ts: Date.UTC(2026, 10, 22), close: seedLow + 500, low: seedLow + 100 }]));
let cl = run('cycleLow()');
ok(cl.p === newLow && cl.ts === Date.UTC(2026, 10, 21), 'cycle low tracks a new post-ATH daily low: ' + JSON.stringify(cl));
run('dailyK=[]');
cl = run('cycleLow()');
ok(cl.p === run('CYCLE_LOW.p') && cl.ts === Date.parse(run('CYCLE_LOW.d')), 'cycle low falls back to the seed without candles');

// Under-the-Realized-Price section (Dec 12, 2026). The past-bottom table is generated, so check it is whole and
// that the replay arithmetic reproduces the owner's figures: 2018's -31.0% on day 26 against a $51,039 RP is
// $35,217 on Dec 30, 2026; the 2011 (-57.7%) and 2015 (-43.6%) replays land under the $30K falsifier.
ok(run('RPH.map(e=>e.y).join()') === '2011,2015,2018,2022', 'RPH holds the four bottoms: ' + run('RPH.map(e=>e.y).join()'));
ok(run('RPH.every(e=>e.s.length===431&&e.r.length&&e.b>0&&e.lo<=e.e)'), 'RPH episodes are complete');
{ const pr = run('rpProj(51039.46)'), q18 = pr.find(q => q.y === '2018');
  ok(Math.round(q18.p) === 35217 && new Date(q18.d).toISOString().slice(0, 10) === '2026-12-30', '2018 replay: ' + JSON.stringify(q18));
  ok(pr.filter(q => q.fal).map(q => q.y).join() === '2011,2015', 'replays under $30K: ' + pr.filter(q => q.fal).map(q => q.y).join()); }
ok(JSON.stringify(run('rpRange(e=>e.lo)')) === '[26,149]', 'ranges skip the muted 2011 bottom: ' + JSON.stringify(run('rpRange(e=>e.lo)')));
// The replay chart's now dot must stay on the plot: at the offline fallback price ($71K) and past the chart's
// default end the axes widen (the first draft fixed them at $19-66K and day -10..200).
{ const ax = run('rpAxes(260,71000,false)'), ax2 = run('rpAxes(8,47000,true)');
  ok(ax.P1 > 71000 && ax.x1 >= 260, 'replay axes widen for the now dot: ' + JSON.stringify(ax));
  ok(ax2.P0 <= 19000 && ax2.P1 === 66000 && ax2.x1 === 170, 'replay axes default: ' + JSON.stringify(ax2)); }
// rpAt interpolates between known points and holds flat past either end
ok(run('rpAt([[0,100],[10,200]],5)') === 150 && run('rpAt([[0,100],[10,200]],-3)') === 100 && run('rpAt([[0,100],[10,200]],99)') === 200, 'rpAt interpolation');
ok(run('rpAt([],5)') === null, 'rpAt of nothing is null');
// rpLive scores completed closes only, each against its own day's RP: a close back above splits the run, and the
// candle still open (ts + 1 day > now) does not count — the page's last candle is the live price, not a close.
{ const D = 864e5, a = Date.parse(run('RP_BREAK')), pts = [[a, 100], [a + 10 * D, 90]];
  const k = [{ ts: a - D, close: 95 }, { ts: a, close: 99 }, { ts: a + D, close: 80 }, { ts: a + 2 * D, close: 120 }, { ts: a + 3 * D, close: 90 }, { ts: a + 4 * D, close: 10 }];
  const lv = run('rpLive(' + JSON.stringify(k) + ',' + JSON.stringify(pts) + ',' + (a + 4 * D + 3600e3) + ')');
  ok(lv.n === 3 && JSON.stringify(lv.runs) === '[[0,1],[3,3]]', 'rpLive runs: ' + JSON.stringify(lv));
  ok(lv.w.d === 1 && Math.abs(lv.w.r - (80 / 99 - 1)) < 1e-9 && lv.day === 4, 'rpLive worst close uses that day\'s RP: ' + JSON.stringify(lv.w)); }

// Every checklist row belongs to a family and the other way round, in all three languages; 15 rows, because
// falsifier #5 is worded "8 of the 15". Realized cap replaced the exchange-reserve row on Dec 23, 2026.
for (const g of ['en', 'pt', 'es'])
  ok(run('L.' + g + '.bs.map(b=>b.k).sort().join()') === run('Object.keys(BS_FAM).sort().join()'), g + ': bs rows match BS_FAM');
ok(run('L.en.bs.length') === 15, 'the checklist has 15 rows');
ok(run('BS_FAM.rcap') === 'cap' && run('BS_FAM.resv') === undefined, 'realized cap in, exchange reserves out');
ok(run('RULE.rcap ? [-6.65,-3,-0.1,0,2,null].map(x=>RULE.rcap({rcap:x})).join() : ""') === 'on,part,part,off,off,', 'RULE.rcap thresholds');
ok(run('PM.depth') === 0.8, 'price map marks 20% under the average cost');

console.log(fail ? fail + ' failed, ' + pass + ' passed' : 'OK ' + pass + ' passed');
process.exit(fail ? 1 : 0);
