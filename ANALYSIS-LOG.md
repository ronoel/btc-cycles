# Analysis Log

Dated record of the analytical work behind the report: what was found, how it was
verified, and what changed as a result. Newest first.

**Why this file exists.** The report's credibility rests on not quietly retro-editing
thresholds and conclusions. That only works if there is a durable record of what was
concluded, when, and on what evidence — including findings that never reached the UI
and calculations that only became a single tooltip sentence.

**Where knowledge lives:**

| File | Holds |
|---|---|
| `index.html` (i18n objects + `?` tooltips) | the conclusions, thresholds and methodology as the reader sees them |
| `MAINTENANCE.md` | how to keep it accurate: refresh cadence, per-key checklists, signal conventions, trigger changelog, event-driven rewrite rules |
| **`ANALYSIS-LOG.md`** (this file) | why the conclusions are what they are: the calculations, the numbers behind them, rejected hypotheses, data limitations |
| git history | the diffs, one commit per analytical change, with the reasoning in the message |

Rule of thumb: a **conclusion** goes in `index.html`; a **procedure or convention**
goes in `MAINTENANCE.md`; the **derivation, the counter-argument you tested, or the
thing you decided *not* to change** goes here.

---

## 2026-12-31 (owner decisions) — the 35% gets an exit: four weekly closes over $56,900; falsifier #1 retired; verdict odds move to Deribit

Owner asked for the recommendation to rest on numbers, then approved all three changes. Data: CoinMetrics daily closes and MVRV,
Jan 2011 – Dec 30, 2026 ($49,853.65, MVRV 1.011).

**Test.** Every day with a fall of 50%+ from the ATH and MVRV 0.90–1.15, by cycle; BTC bought relative to buying that day (1.00).
Price levels are ratios to that day: −14% ($44K from $51,130), +11.3% ($56.9K).

| Rule for the tranche | 2011 (143 d) | 2013–15 (187 d) | 2017–19 (42 d) | 2021–23 (159 d) | Mean of 4 |
|---|---|---|---|---|---|
| Only the −14% weekly close (the rule until today) | 0.34 | 1.01 | 0.26 | 1.01 | 0.66 |
| −14%, else market after 90 days | 0.82 | 1.14 | 0.64 | 1.11 | 0.93 |
| −14%, else market after 180 days | 0.66 | 1.13 | 0.65 | 1.14 | 0.90 |
| **−14%, or 4 weekly closes over +11.3%** | 0.88 | 1.14 | 0.86 | 1.13 | **1.00** |
| Same, but half of it (Fable's form) | 0.61 | 1.08 | 0.56 | 1.07 | 0.83 |
| Half now, half at −14% | 0.67 | 1.01 | 0.63 | 1.00 | 0.83 |

- The old rule never bought in 73 / 19 / 81 / 18% of those days. The exit **ties with buying now**, it does not beat it: it saves in long
  falls (+13–14%) and costs in fast rebounds (−12–14%).
- Not safe: the exit came first on 216 of 531 days, and on 14 of those it bought **before** the cycle low. Falls within a year of an exit
  buy reached −35 to −77%.
- In-sample, N = 4, overlapping days, one level and one count tried in this form; rules picked with the outcomes known.

**Where this cycle stands.** Fall to the lowest close −66% (past −77 to −93%); 25 days under the Realized Price (134–304); lowest MVRV 0.83
(0.42–0.75); 425 days from peak to low (163–406). Of ten earlier returns over the Realized Price after 14+ of 30 days under it, five fell
14%+ on a weekly close within 180 days; only 2022 made a new low after its first return.

**Break-even.** The $44K gate buys 16% more BTC than $51,130; a miss followed by a buy at $60K costs 15%, so waiting needs a ~48% chance of
firing. Estimates: 53–58% by March (simulation, overstates), 45–55% by June (Fable, judgement). Close to a coin flip.

**Changed.** (1) `EXIT` / `exitRun()`: the full 35% at the first weekly close < $44,000 or after four in a row > $56,900 from the Jan 3, 2027
close. Supersedes the Nov 21 "no release rule"; a buy on strength again, for this tranche only. (2) Falsifier #1 (new high before Q1 2027)
expired unfired, left the page; the others keep their numbers here. (3) `hv_odds_*`: Deribit P(< $40K at Mar 26, 2027) 20%, from the
39K/42K put spread, because the Polymarket 2026 contract resolves Jan 1. The capitulation row lost its Oct 29 Binance-theft clause.
Bands, allocation and the $44K gate are unchanged.

**Rendered after the Dec 30 on-chain close** (BTC $51,004): stage Too early, 1 of 4 families, 4 of 15 active, 6 partial (was Approaching, 2 / 6 / 4
this morning). NUPL and MVRV-Z left ACTIVE as price is back over the Realized Price. No plan rule reads the stage.

## 2026-12-31 (research pass + Dec 27 gate read) — Capitulation not fired ($49,282); BTC back over the average cost on a short squeeze; Mt. Gox moved 34,358 BTC; Fable second read: hold 65%, keep the 35% gate, end state for the 35% is an open gap; plan unchanged

Owner asked to update data, news and calendar, re-analyse and give the new recommendation, with Fable analysing too. `an_asof`,
`ev_asof` → Dec 31. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed.** Market reads Dec 31
03:55–04:15 UTC. One sonnet subagent (press + calendar), one Fable `reviewer` (facts and rules only, conclusion withheld).
Disclosure: the assistant is built by Anthropic, whose lock-up dates are calendar rows.

**Gate (capitulation, 35%): not fired.** Binance weekly close Dec 21–27 **$49,282.20** > $44,000. Next print Jan 3 close
(`cap_gate` rolled): Deribit 3JAN27 put spread 43K/45K gives ~1%. Daily closes Dec 28 49,024.36, Dec 29 48,074.98, Dec 30
49,999.98; Dec 31 high 51,691.63, spot ~$51.2K.

**Measured directly:**
- CoinMetrics Dec 29: RP $49,303, MVRV 0.975, NUPL −0.026, Z −0.041. Closed back under RP Dec 26–29 after Dec 25; the Dec 30 close is
  over it again. Realized cap 30 d −6.85%. BGeometrics SOPR 0.927 / Puell 0.534 / STH-MVRV 0.822 end Dec 23 (`stale: onchain`).
- Rendered: Approaching, 2 of 4 families, **6 of 15 active, 4 partial**. NUPL and MVRV-Z still score the Dec 29 close: with a reading
  over RP they leave ACTIVE and Valuation can go dark. That is the feed catching up, not news.
- Hash ribbons gap −3.75% Dec 25 → −2.34% Dec 30. Retarget Dec 27 −5.94%; next est. +6.6% ~Jan 9, 30% into the epoch (weak estimate).
- LTH supply 14,259,378 (Dec 30): −1,746,595 over 30 d, −2,599,725 from the Jul 24 peak, −46,952 since Dec 25.
- Coinbase premium raw −0.102% on Dec 30, 21 negative closes in a row; USDT-adjusted +0.007%.
- Funding 7-day %/8h: Binance 0.0060, COIN-M 0.0042, Bybit 0.0030, OKX 0.0029. Binance OI 111.4K → 119.0K BTC Dec 21–31. DVOL 58.4. F&G 19.
- ETF (Farside, $M): Dec 28 +147.8, Dec 29 −12.7; Dec 30 +61.9 without IBIT. `etf` d20 −1.56 from −5.21 on Dec 15: **mostly roll-off** —
  Dec 17–29 sums to +$66M. The next two rows to leave are −716 and −536, so d20 rises ~$1.25B with no buying at all.
- Polymarket: year-end ↓$40K 0.05 (one day left, no information); January +25bp 88.5; recession by end-2027 29. **No 2027 price event
  listed yet**: the verdict figure needs a new contract once this one resolves on Jan 1.
- Deribit put spreads, P(< $40K / < $44K / > $50K / > $55K): Jan 29 8 / 17 / 57 / 31; Mar 26 20 / 28 / 53 / 38; Jun 25 28 / 35 / 51 / 40.
- Chance of **any** weekly close < $44K, driftless lognormal at 55–65% IV, weekly steps: 21–27% by Jan 24, 53–58% by Mar 28, 67–72% by
  Jun 27. Its terminal odds run above the options' (34–37% vs 28% in March), so it overstates.

**Fable's read (summary):** direction undecidable; ~40% (30–50%) for a new low by Jun 30, 2027, judgement; ~45–55% that the gate fires by
then. Hold the 65%; do not buy the 35% at $51K; do not sell. Waiting is a fair bet, not an edge. Real gap: the 35% has no end state.
Idea: half of it after four weekly closes over the 155-day buyers' cost ($56.9K). It also flagged the d20 roll-off above.
Checked here: its doubt on the $50,000 close (Binance 49,999.98, real) and the ETF sum (+$66M).

**Test of that idea.** CoinMetrics daily closes; clock starts at the first close under RP after each ATH; N Sundays in a row over the
line. The 155-day cost series is free only from Aug 2022, so a 155-day average of price stands in for it (same 2022 dates).

| 4 weekly closes over | 2011 | 2015 | 2018 | 2022 |
|---|---|---|---|---|
| Realized Price | after the low | **before, then −54%** | after | **before, then −35%** |
| 50-day average | after | **before, −53%** | after | **before, −35%** |
| 155-day average | after, 2.99× low | after, 1.77× | after, 1.62× | after, 1.46× |

The 155-day form never fired before the low in four episodes, but bought 46–199% over it and still saw later falls of 4–32%. N = 4, in-sample,
proxy, twelve variants tried. It limits a total miss; it is not cheap. **Not adopted: it would bring back a buy-on-strength
rule the owner retired on Dec 9, so it is an owner decision.**

**Short-term call (registered, no edge claimed, no plan rule).** Binance daily close of **Jan 14, 2027** (15JAN27 put spreads, expiry 8 h
later): **< $44K 10%, $44–48K 18%, $48–52K 28%, > $52K 44%.** Scored Jan 15. The Dec 17 call (Dec 31 close) is scored Jan 1, the
Dec 26 call (Jan 7 close) Jan 8.

**Subagent (secondary unless marked):** FOMC minutes Dec 30 (primary): "almost all participants judged that further increases in the target
range for the federal funds rate would likely be appropriate". Dec 30–31 rise: short squeeze, ~$118M liquidated in 4 h, ~$110M shorts,
no confirmed trigger. **Mt. Gox moved 34,358 BTC (~$1.66B) to new wallets on Dec 28** (CoinDesk), no sale seen. Strategy 8-K Dec 28
(primary): no BTC bought or sold, USD Reserve $3.64B + cash $1.14B, $300.0M ATM, $242.6M STRC bought back. Coinbase loss $87.5M, company
cash only. No hack > $100M, depeg or failure found (limited search). CLARITY dies with the 119th Congress. S&P 500 7,331.44 on Dec 30
(FRED), third fall in a row.

**Calendar:** `fomc_min3` deleted; `genius` (Jan 18, statute text at govinfo: 18 months after Jul 18, 2025, or earlier), `fomc_min4` (Feb 17,
three-week rule) and `retail_jan` (Feb 17, Census) added: 41 → 43 rows. **Correction:** `ustr301` was titled a comment deadline; the Federal
Register notice gives Jan 5 as the deadline to request to appear at the hearings. Re-checked by the subagent: Jan 5 – Feb 4 rows. Logged
only, no publisher date: Strategy (~Feb 4), Coinbase (~Feb 11), Nvidia (~Feb 24) earnings; main ANT lock-up (~May 17).

**Review.** Better: price over the average cost, ETF outflows stopped, miners' gap narrowing, long-term holders selling less. Not better: no net
new ETF demand, US premium, a Fed still hiking, price under the 50-day ($53.6K) and recent buyers' cost ($56.9K). Hold 65%, keep 35% on
the gate. Falsifiers: none fired; #1 (new ATH before Q1 2027) expires tonight unfired and its row needs an owner decision.

**Edited (en/pt/es):** `bs` `hash`, `lth`, `cbp`, `fund`/`puell` fallbacks; `mac` Fed, ETF, Recession, Trade, Geopolitics, Crypto shock,
Strategy, Stocks; `hv_odds_*`; `EVENTS` + `ev`.
**Checked:** `test_page.js` 73 passed, `test_build_data.py` 13 OK; parity 122/122, no orphan events; headless Chrome render in EN, PT, ES.
**Not done:** OG card, Mt. Gox/LTH wallet trace, CME odds at source, calendar rows after Feb 4 (stand on Dec 23).

---

## 2026-12-26 (research pass) — BTC back at the average cost ($49.4K): valuation signals fade, 7 → 4 of 15 active; three of four past reclaims were followed by a lower low; Polymarket $40K 17% → 4%; plan unchanged

Owner asked to update, review the analysis, check the calendar and give the recommendation. `an_asof`, `ev_asof` → Dec 26. **No band,
allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed.** Market reads Dec 26 12:53 UTC. One sonnet subagent (press +
calendar). Disclosure: the assistant is built by Anthropic, whose lock-up dates are calendar rows.

**Gate (capitulation, 35%):** not readable yet; the week closes Dec 27, read Dec 28. Spot $49,253. Deribit put spread (43K/45K, 28DEC):
P(< $44K) 0.7%. Daily closes: Dec 23 47,067.71, Dec 24 49,212.94, Dec 25 49,907.12 (H 50,704.68).

**Measured directly:**
- CoinMetrics Dec 25: RP $49,442, MVRV 1.009, NUPL +0.009, Z +0.015: **first close back over the Realized Price since Dec 4** (21 closes
  under). Realized cap 30 d −6.74%. BGeometrics SOPR 0.990 / Puell 0.60 / STH-MVRV 0.811 end Dec 19 (`stale: onchain`).
- Rendered: Approaching, 2 of 4 families, **4 of 15 active, 6 partial** (7 / 3 on Dec 23). Valuation stays lit at 2.5 of 4, with spot
  $180 under RP: noise can switch it off, which would read as one family lit.
- Hash ribbons gap −2.63% Dec 22 → **−3.75% Dec 25**, widest of the run. Retarget est. −6.8% ~Dec 27.
- LTH supply 14,306,330 (Dec 25): −1,741,401 over 30 d, −2,552,773 from the Jul 24 peak; Dec 23 −85,914.
- Coinbase premium raw −0.138 / −0.064 / −0.068% on Dec 23–25, 16 negative closes in a row; USDT-adjusted −0.021 / −0.005 / +0.007%.
- Funding, last / 7-day %/8h: Binance USDT-M 0.0089 / 0.0066, COIN-M 0.0033 / 0.0048, Bybit linear −0.0083 / 0.0050, inverse
  −0.0001 / 0.0047, OKX USDT −0.0011 / 0.0040, USD 0.0046 / 0.0058. DVOL 60.9 (65.8 Dec 23). F&G 15.
- `etf` (Dec 24): d5 +0.02, d20 −2.51. Strategy KPI: 855,000 BTC, mNAV 1.027, 45.2 months. No new Treasury buyback since Dec 22.
- Polymarket: ↓$40K **3.75**, ↑$55K 12.4; January +25bp **88.5**; recession by end-2027 30.
- Deribit put spreads, P(< $40K / < $44K / > $50K / > $55K): Jan 29 14 / 25 / 48 / 25; Mar 26 25 / 33 / 48 / 34.

**Does a reclaim of the Realized Price mean the low is in? Not on the record.** CoinMetrics daily closes, first close back at or over RP
after each episode's first close under, against the lowest close to that point:

| Episode | Back over RP | Bounce | Lowest close in the next 400 days |
|---|---|---|---|
| 2011 | day 11 | +30% | −56% under the earlier low |
| 2014–15 | day 4 | +10% | −46% |
| 2018–19 | day 134 | +54% | no lower low |
| 2022 | day 35 | +17% | −17% |
| 2026 | day 21 | +16% | open |

The one reclaim that held came after 134 days; the three quick ones (4–35 days) failed. N = 4, first-reclaim definition fixed before the
result was seen, windows as in `EPISODES`. Not a probability: options put ~1 in 3 on under $44K at the end of March.

**Short-term call (registered, no edge claimed, no plan rule).** Binance daily close of **Jan 7, 2027** (8JAN27 put spreads, expiry 8 h
later): **< $44K 15%, $44–48K 24%, $48–52K 31%, > $52K 30%.** Scored Jan 8. The Dec 17 call (Dec 31 close) runs on, scored Jan 1.

**Subagent (secondary unless marked):** ETF Dec 23 +$19.8M, Dec 24 +$281.7M. Dec 25 Deribit expiry delivered at $49,697.15 (primary);
notional $9.3–10.6B, max pain ~$60K: price did not go there. US–China truce extended Jan 10 → Jul 10, 2027 (Al Jazeera). Claims 181K;
durable goods −1.6%; new home sales −11.1%. Coinbase deposit exploit Dec 25: company cash only, est. $80–86M, unconfirmed: under the
$100M bar. Brent $90.80 Dec 24. No Strategy 8-K after Dec 21 (EDGAR). Not found: Strategy earnings date, new Fed remarks.

**Calendar:** `deribit4` deleted; `retail_dec` (Jan 15, Census, primary) and `deribit_jan` (Jan 29, 84,326 BTC open) added; FOMC minutes
Dec 30 now press-sourced (Newsquawk, search summary; not on the Fed page): 40 → 41 rows. Re-checked by the subagent: rows from Dec 30 to
Feb 5; BLS, BEA, Census, Fed, ECB, BoJ at the publisher. ANT tranches secondary this time. Rows after Feb 5 stand on Dec 23.

**Review.** Better: price, stocks, two ETF inflow days, the truce, odds of a new low before year-end. Not better: miners, long-term
holders, US premium, a January hike ~88% priced. No supply or flow signal confirms the rebound. That supports holding the 65% bought,
not chasing with the 35%, and not selling. Falsifiers: none fired.

**Edited (en/pt/es):** `bs` `hash`, `lth`, `cbp`, `fund`/`puell` fallbacks; `mac` Fed, ETF, Recession, Trade, Geopolitics, Crypto shock,
Strategy, Stocks; `hv_odds_*`; `EVENTS` + `ev`.
**Checked:** `test_page.js` 73 passed; parity 122/122, no orphan events; headless Chrome render in EN, PT, ES. **Not done:** OG card,
LTH/exchange wallet trace, CME odds at source.

---

## 2026-12-23 (owner decision) — Realized-cap change replaces the exchange-reserve row; 20%-under-cost line on the price map

Owner approved the three proposals of the research-pass entry below. Prospective from Dec 23, 2026; **no band, allocation, gate or
falsifier wording changed, and the plan does not read either item.**

- **In: `rcap`**, capitulation family, LIVE. Realized cap (CoinMetrics market cap ÷ MVRV) against the reading dated exactly 30 days
  earlier; < −3% ACTIVE, < 0 PARTIAL. −3% is the approved bar; the PARTIAL bar is the assistant's default. Now −6.65% (Dec 22): ACTIVE.
- **Out: `resv`** (exchange reserves + stablecoin ratio), supply & flows family. Its last reading is in the entry below.
- **Effect on the count, disclosed:** 6 → 7 of 15 active, 4 → 3 partial. Capitulation was lit before (4.0 of 5) and stays lit (5.0 of
  6); supply & flows stays dark (0 of 4) but now needs 2.5 of 4 instead of 3 of 5. Stage unchanged: APPROACHING, 2 of 4 families.
  Falsifier #5 keeps "8 of the 15"; the swap adds one active signal to its tally on day one, by choice of row and not by market move.
- **Price map:** a line at 0.80 × Realized Price ($39,709 on Dec 22). Correction to the entry below: the map already drew the 0.75–0.85
  range ("On-chain floor"), so the depth was not missing, only the exact mark; the bracket stays.
- **Tests:** `rcap30` value, falling realized cap at constant price, missing 30-days-ago row; row/family parity, 15 rows, thresholds.
- **Checked:** `test_page.js` 73 passed (3 of the new checks fail on the previous page), `test_build_data.py` 13 OK; headless Chrome
  render in EN, PT and ES (PT at 500 px, ES at 1280 px).

---

## 2026-12-23 (research pass + Dec 20 gate read) — Capitulation not fired ($46,443); indicator review: realized-cap change and MVRV depth proposed, exchange reserves now measurable; Polymarket $40K 39% → 17%; calendar extended to May 13, 2027; plan unchanged

Owner asked to review the project, find new price-relevant information, update the calendar, review the indicators (are there better
ones we do not use) and give the new recommendation. Research pass: `an_asof`, `ev_asof` → Dec 23. **No band, allocation, gate,
threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed; no signal added or removed.** Market reads Dec 23 15:02–15:04 UTC. One sonnet
subagent (press + calendar). Disclosure: the assistant is built by Anthropic, which appears below as a news item and a calendar row.

**Gate (capitulation, 35%): not fired.** Binance weekly close Dec 14–20 **$46,442.97** > $44,000 (week low $42,507.00, Dec 16). Next
print Dec 27 close (`cap_gate` row rolled). Deribit put spreads (43K/45K): P(< $44K) 10.6% on 27DEC, 22.9% on 1JAN → **~12%** for the
Dec 27 close. Daily closes: Dec 21 45,047.52, Dec 22 48,033.77 (H 49,588), Dec 23 ~46.8K.

**SpaceX index-buy anchor (Dec 11 scenario, item 1): miss**, scored as registered: the lowest low of Dec 6–20 is Dec 16, not Dec 12–13.
Items 2–3 stay open; mapping not void. **Dec 17 short-term call** (Dec 31 close) still running, scored Jan 1.

**Measured directly:**
- CoinMetrics Dec 22: RP $49,636, MVRV 0.969 (0.91 Dec 21), NUPL −0.032, Z −0.050. BGeometrics SOPR/Puell/STH-MVRV end Dec 16.
- Hash ribbons Down since Nov 24; gap −0.45% Dec 14 → **−2.63% Dec 22**. Next retarget est. −5.6% ~Dec 27 (Dec 17 entry had +5.1%).
- LTH supply 14,415,265 (Dec 22): −1,684,876 over 30 d, −2,443,837 from the Jul 24 peak; daily falls 2–31K on Dec 19–22.
- Coinbase premium raw −0.1194% on Dec 22, 13 closes negative in a row; USDT-adjusted +0.008% (around zero).
- SSR 4.04; stablecoin supply $278.5B. Funding 7-day +0.0053%/8h; DVOL 65.8; F&G 10. `etf` (Dec 22) d5 −0.65, d20 −3.50.
- Treasury buybacks +$0.897B Dec 17, +$6.0B Dec 22 → $38.8B Dec 2–22 (fiscaldata).
- Strategy (KPI API): 855,000 BTC, mNAV 1.028, 45.2 months of dividends in USD assets.
- Polymarket: year-end touch ↓$40K **16.75**, ↓$35K 3.95, ↑$55K 7.05; January +25bp 87.5; recession by end-2027 30.5.
- Deribit put spreads: Jan 29 P(< $40K) 20.5%, < $44K 35.5%, > $50K 37%, > $55K 17%; Mar 26 < $40K ~32%, < $44K ~40%, > $50K ~41%.

**Exchange reserves are no longer unmeasured.** CoinMetrics community serves `SplyExNtv`, `FlowInExNtv`, `FlowOutExNtv` free (2011 → now).
Dec 22: 2,427,382 BTC, −10.1% over 30 d, but in jumps: net flow Dec 10 −206K, Dec 11 −180K, Dec 12 +88K, Dec 16–18 −244K; the Dec 21
stock fell 76K with net flow of 17 BTC, i.e. a re-labelling. On Dec 10 (−197K), 16 (−105K) and 17 (−148K) LTH supply fell on the same
days, which fits custodians moving old coins; the Dec 6 LTH drop (−366K) has no such match. Inference, no wallet trace. `resv` stays
PARTIAL (two weeks of jumps is not a multi-month decline); text now quotes the figure. **And the signal does not discriminate:**
90-day change < 0 was on for 1,622 days, 12% of them within 90 days of a bottom against 14% for any random day.

**Indicator review.** Test on CoinMetrics daily data, Jul 2011 → Oct 6, 2025, bottoms Nov 18 2011, Jan 14 2015, Dec 15 2018, Nov 21
2022. "Near" = share of signal days within ±90 d of a bottom (random day: 14%). **In-sample, N = 4, windows overlap; thresholds tried
after seeing the data** — evidence for a prospective proposal, not a calibration.

| Candidate | Days on | Near | Bottoms | Now |
|---|---|---|---|---|
| Spot < RP (in use) | 775 | 63% | 4/4 | on |
| Puell < 0.5 (in use) | 269 | 74% | 4/4 | off (0.60) |
| Fall > 55% (in use) | 2,395 | 30% | 4/4 | on |
| Hash ribbons Down (precondition of a row in use) | 791 | 31% | 4/4 | on |
| Exchange 90-day change < 0 (in use, `resv`) | 1,622 | 12% | 2/4 | on |
| **Realized cap 30-day change < −3%** | 309 | 66% | 4/4 | **on (−6.65%)** |
| Realized cap 30-day change < −5% | 103 | 80% | 2/4 | on |
| **MVRV < 0.85** | 377 | 73% | 4/4 | off (closed 0.83 on Dec 5 only) |
| Mayer < 0.7 / < 0.6 | 463 / 188 | 70% / 79% | 4/4, 3/4 | off (0.70, low 0.60) |
| Weekly RSI < 35 | 336 | 68% | 4/4 | on (27.4) |

- **Realized cap** ($1,070B → $999B in 30 days, −$71B; trough −6.97% Dec 17) is the strongest signal the page lacks: it measures losses
  actually taken and it is derivable from the feed already used (market cap ÷ MVRV). It does **not** date the low: the three earlier
  episodes under −5% were each followed by a lower low, 74% (2011), 9% (2018) and 24% (Jun 2022) below the first print.
- **MVRV depth**: all four bottoms closed under **0.80** (0.39 / 0.56 / 0.69 / 0.75); this cycle's lowest close is 0.83. At today's RP
  0.80 is $39.7K and 0.75 is $37.2K, inside or just under the capitulation band. The current `mvrv` row fires at Z < 0 and cannot show this.
- Mayer and weekly RSI repeat what price already says; no case for a row.
- Weakest rows in use: `resv` (above) and `cbp`, whose raw reading is mostly the USDT discount.
- **Proposed to the owner, not done:** add realized-cap 30-day < −3%, prospectively; show MVRV 0.80 as a depth line; retire `resv`.
  Adding or removing a row changes a family's majority test and falsifier #5's "8 of 15", hence an owner decision.

**Subagent (secondary unless marked primary):** ECB +25bp to 2.75%; BoE held 4% (5–4, hike expected); BoJ +25bp to 1.5%. Nov PCE
3.8% y/y, core 3.4%; Q3 GDP 4.3% (BEA, primary). Consumer confidence 92.2 vs 101.6 expected. January hike 85% (CME, Dec 22). ETF
Dec 17 −$89M, Dec 18 +$13M, Dec 21 −$217M, Dec 22 −$77M. Strategy 8-K Dec 21 (SEC, primary): +1,500 BTC, no sales, USD Reserve $3.66B
+ cash $1.08B. Dec 22 rally to $49.6K: press calls it a short squeeze in thin trade after Anthropic published 222 Claude-written
cryptography notes; causation unproven. CLARITY cloture failed Sep 15 (49–50), no 2027 date. No hack > $100M, depeg or failure Dec
17–22 (Paribu ~$13M). Iran: three tankers hit mines Dec 23. Brent quotes conflict ($88–94).

**Calendar:** six landed rows deleted; ten added (ANT tranches Jan 5 and Jan 19, PCE/GDP Jan 28 and Feb 25, refunding Feb 3, CR Mar 19,
Deribit Mar 26, April NFP/CPI/PPI May 7/12/13): 36 → 40 rows. Opened by the assistant: BEA 2027 schedule, Treasury refunding notice.
Read by the subagent only (SEC and BLS refused the assistant's fetch): ANT 424B4 (303M Dec 15 and Jan 5, 353M Jan 19 and Feb 2 = 1.31B,
against the press "1.63B in five tranches", dropped from the page), BLS May dates. No date found: Strategy and Nvidia earnings, debt
limit, MSCI 2027 review.

**Review.** Selling at a loss is now of bottom size, but depth (MVRV 0.83 vs < 0.80), miners (gap widening) and US demand (ETF,
premium) have not turned, and a January hike is ~85% priced. That supports both halves of the plan: 65% bought, 35% waiting under $44K.
Known cost of waiting: if $40,833 was the low, the 35% never buys (owner accepted, Nov 21). Falsifiers: none fired.

**Edited (en/pt/es):** `bs` `r` for `hash`, `lth`, `resv`, `cbp`, `fund`/`puell` fallbacks; `mac` Fed, Liquidity, ETF, Recession,
Geopolitics, Crypto shock, Strategy, Stocks (**`e` h → m**: S&P +6.6% off its Dec 15 low); `hv_odds_*`; `EVENTS` + `ev`. MAINTENANCE:
snapshot label, calendar end, free exchange-reserve source, trigger changelog.
**Checked:** `test_page.js` 66 passed; `test_build_data.py` 12 OK; `test_build_og_card.py` 3 OK; parity 121/121, no orphan events;
staleness sweep clean; headless Chrome render (EN) shows the new readings. **Not done:** PT/ES render, LTH/exchange wallet trace, OG card.

---

## 2026-12-17 (research pass) — LTH supply −1.51M BTC in 30 days; hash ribbons still Down but narrowing; Strategy mNAV back to 1.01; calendar re-checked and extended to Apr 29, 2027; plan unchanged

Owner asked for the full pass right after the interim check below (cadence overdue: weekly since the close under $57K, last
pass Dec 1). `an_asof` → Dec 17, `ev_asof` → Dec 17. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW`
changed; no new probability beyond the interim's.** One sonnet subagent (macro rows + calendar, publisher pages where reachable).
Market reads and the short-term call: see the interim entry below, same morning.

**Measured directly:**
- **Hash ribbons (BGeometrics `hashribbons`):** Down every day since Nov 24. sma30/sma60 gap −2.34% Nov 30 → widest −3.02% Dec 4 →
  −0.45% Dec 14 → −1.39% Dec 16 (1.39 = 998.90 vs 1,012.98 ×10⁶). No recovery cross yet; `st` stays partial (the Down run is
  the precondition, the cross after it is the signal). mempool.space: Dec 12 retarget −7.18%; next est. **+5.13% ~Dec 25** (36% of
  epoch) — blocks fast again, miners not capitulating further.
- **LTH supply (BGeometrics):** **14,676,633 (Dec 16)**, lowest since Mar 18, 2026; −1,511,947 over 30 days (Nov 16 16,188,580);
  −2,182,469 from the Jul 24 peak. Steepest days: **Dec 6 −366,105**, Dec 10 −197,005, Dec 12 −119,831. The Dec 6 drop is the day
  after the $40.8K low. **Not attributed:** a one-day move that size can be an exchange/custodian moving old coins (cf. the Aug 12
  event-contamination rule) — no wallet trace done. Read as LTH distribution into the low unless shown otherwise. `st` off.
- **SSR (BGeometrics `ssr`):** 3.67 (Dec 16), from 4.95 Nov 30; stablecoin supply flat $279.8B Dec 1 → Dec 17 (DefiLlama
  `stablecoincharts/all`), so the fall is price.
- **Coinbase premium (raw daily close, Coinbase BTC-USD vs Binance BTCUSDT; USDT-adjusted in brackets):** the Sep 4 negative
  streak broke **Dec 9 +0.0118%** (+0.032), then negative Dec 10–16, 7 in a row; Dec 15 −0.155 (−0.011), Dec 16 −0.127 (+0.005).
  Adjusted hovers around zero: the raw discount is mostly the USDT discount (0.9986–0.9993).
- **Strategy (api.strategy.com/btc/bitcoinKpis, Dec 17 03:58):** mNAV **1.0097**; 853,500 BTC; annual dividends $1.30B;
  USD months of dividends 41.8 (→ USD assets ≈ $4.53B, consistent with The Block's $3.68B reserve + $0.85B cash). 8-K Dec 16:
  STRC held at 12.00%, January dividends declared. mNAV under 1 at Nov 20/27 closes (Dec 1 entry), now ~1: the escalation
  watch eases, no sale.
- **Treasury buybacks (fiscaldata `buybacks_operations`):** Dec 2 $6.0B + Dec 8 $0.91B liquidity support; Dec 3 and Dec 16 $12.5B
  each cash management → $31.9B Dec 2–16 (Dec 17 operation pending). Cash-management buybacks are the mid-December tax-date
  pattern, not a policy change.

**Subagent (secondary unless marked primary):**
- USTR (primary, ustr.gov Nov 25 release): comments/requests to appear due **Jan 5, 2027**; hearings **Jan 25, 2027**; no
  effective date; Mexico/Norway undetermined. Dec 11 Mexico 301 determination not opened.
- Recession: no December figure; Nov 18 tracker ~20–25% for 2027 (Kalshi/Polymarket). The 2026 contract is moot two weeks out.
- Brent ~$87.95 Dec 17 (tradingeconomics, contract unstated), −4.3% m/m; Iran attacks on shipping near Hormuz since late Sep.
  OPEC+ Nov 29: Q1 2027 targets kept, no 2027 quotas.
- BoE/ECB (Dec 17) and BoJ (Dec 18) not yet announced at read time.
- Calendar (primary): BEA PCE Dec 23 confirmed; BLS 2027 NFP/CPI/PPI Jan–Mar confirmed; FOMC Jan 26–27, Mar 16–17, Apr 27–28;
  ECB Feb 4, Mar 18, Apr 29; BoJ Jan 22, Mar 18, Apr 28; S&P rebalance Dec 21 (adds LNG, ROIV; drops ARE, MOS); Mt. Gox deadline
  Oct 31, 2027. FOMC minutes Dec 30 not on the Fed page (3-week rule; `s:'d'` kept). ANT tranches (Dec 15 303M, Jan 5 303M,
  Jan 19 353M, Feb 2 353M) and NDX entry Dec 21: secondary only.
- Later 2027 meeting dates for the next extension — FOMC Jun 8–9, Jul 27–28, Sep 14–15, Oct 26–27, Nov 16–17; ECB Jun 9–10,
  Jul 21–22, Sep 8–9, Oct 27–28, Dec 15–16; BoJ Jun 10–11, Jul 21–22, Sep 21–22, Oct 28–29, Dec 16–17 (subagent, publisher
  calendars).

**Review.** Nothing here moves a band or the gate. What changed in substance: (1) long-term holders sold hard into the
December low — the opposite of the "LTH absorbing" read a bottom needs, though a single-day print may be custodial; (2) hash
ribbons came within 0.45% of a recovery cross on Dec 14 and then reopened — the cross, if it comes after a Down run this long,
is the classic miner-capitulation-over signal; (3) the Strategy forced-sale risk eased (mNAV ~1, 42 months of dividend cover,
dividends held). Plan stays: 65% deployed Dec 6; 35% on a weekly close < $44K (Dec 20 ~25–30%).

**Edited (en/pt/es):** `bs` `r` for `hash`, `lth`, `resv`, `cbp` and the `fund`/`puell` fallbacks; `mac` Liquidity, Recession,
Trade, Geopolitics, Strategy; `ev` `ustr301` why; `EVENTS` + `ev`: `pce_feb`, `nfp_mar`, `cpi_mar`, `ppi_mar`, `fomc_apr`,
`boj_apr`, `ecb_apr`, `pce_mar` (28 → 36 rows; US releases 12:30 UTC after the Mar 14 DST change, ECB Apr 29 12:15 UTC CEST);
`an_asof`, `ev_asof`. MAINTENANCE: calendar end → Apr 29, Strategy average cost.
**Checked:** `node scripts/test_page.js` 66 passed; parity 121/121, `bs`/`mac` logic fields equal, 36 EVENTS all with text, no
orphan text; sweep for "87 in a row", "16,005,973", "4.95", "$91", "2.3%", "39 months", "12.0B" → 0 text hits; headless Chrome
DOM dump shows the new rows. **Not done:** exchange reserves (paid), LTH Dec 6 wallet attribution, BoE/ECB/BoJ outcomes, ANT
tranches at a primary source, OG card (no window/thesis change, so not required).

---

## 2026-12-17 (interim check) — BTC traded inside the capitulation band ($42,507 Dec 16) but no weekly close under $44K yet; Dec 20 gate ~25–30% (options); Polymarket $40K 25% → 39%; short-term call registered to Dec 31; plan unchanged

Owner asked to update and give the new recommendation. **Interim check, not a research pass:** `an_asof` stays Dec 1,
`ev_asof` stays Nov 10. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed.** Reads Dec 17
03:50–04:10 UTC. One sonnet subagent (press). Disclosure as before: the assistant is built by Anthropic.

**Gate (capitulation, 35%): not fired.** Binance BTCUSDT daily: Dec 14 C 45,740.22 (L 45,055); Dec 15 C 44,306.35 (L 43,675);
Dec 16 C 44,038.03 (**L 42,507.00**); Dec 17 03:50 $45,068. Intraday inside $38–44K on Dec 15–16, but the trigger is a
*weekly* close under $44,000 — next and only print this week: **Dec 20 close**. `BAND_FIRED` stays Dec 6, Dec 6, null.
No new cycle low ($40,832.87, Dec 5 holds).

**Dec 20 gate, market-implied (skew-inclusive this time):** Deribit put marks at 43K/45K, centred spread → digital P(< $44K)
18DEC 23.8%, 25DEC 34.8%; linear in time to Dec 21 00:00 UTC → **~28%**, stated **~25–30%**. The strike-IV lognormal gave
39.5% (IV 71% interpolated): near the money the skew term (≈ −7 vol pts per $1K on 18DEC) is no longer a 1–3 point haircut as
on Dec 11, so the method changed to put spreads. P(close < $40K) ~6% lognormal.

**SpaceX index-buy anchor (Dec 11 scenario, item 1): miss confirmed** — the Dec 16 low $42,507.00 is under both the Dec 12–13
lows and the Dec 6 low; scored formally Dec 21 as registered. Mapping not void (no new cycle low).

**Market:** funding 7-day avg +0.003%/8h (flat); DVOL 71.6 (66.4 Dec 13). On-chain (CoinMetrics, Dec 15): RP $50,675, MVRV 0.875,
NUPL −0.143, Z −0.206; spot ~11% under RP; STH realized price $60,635. BGeometrics SOPR 0.958 / Puell 0.610 / STH-MVRV 0.790
dated Dec 9 (`stale: onchain`). `etf` (Dec 15): d5 −0.60, d20 −5.21, d60 −6.73, YTD −7.09. Polymarket (Gamma, Dec 17 ~03:52 UTC,
open contracts, year-end touch): ↓$45K no longer open (touched), **↓$40K 38.75**, ↓$35K 12.45, ↓$30K 4.95, ↓$25K 2.75;
↑$55K 11.5, ↑$60K 3.7. S&P 500 (Yahoo): Dec 14 6,984.58, Dec 15 6,893.46, Dec 16 6,974.08. ANT (Yahoo): Dec 14 $123.21,
Dec 15 $129.22, Dec 16 $131.40 — up through its lock-up while BTC fell.

**Press (subagent, secondary, not re-verified):** ETF Dec 10 −$41.1M, Dec 11 −$197.2M, Dec 14 −$289M, Dec 15 −$250.8M prelim.
(The Block; Decrypt via Yahoo: ~−$778M over four sessions); Dec 16 not found. Strategy (The Block, Dec 14, week Dec 7–13): +500
BTC (~$23.8M), 853,500 BTC, avg cost ~$75,392; sold ~$364.9M MSTR via ATM and spent $307.2M buying back STRC; USD Reserve
$3.68B — **lower than the $4.5B the `mac` Strategy row cites; row not edited (secondary source, mNAV not found)**. No failure,
depeg or exploit > $100M Dec 11–16 (largest Hylo $5.2M). Nov PPI (Dec 15): headline −0.1% m/m vs −0.2% exp., core +0.4% m/m
(hot); retail sales flat. January hike: Kalshi ~70% (Dec 11), Polymarket ~77% (Dec 13); post-PPI odds not found. CR signed
Dec 12 (through Mar 19). BoE ~80% / ECB ~97% priced for +25bp Dec 17; BoJ hike to 1.5% expected Dec 18. Fear & Greed 5–6
(Dec 15–16, index unnamed). Dec 15–16 fall attributed to hike bets, ETF outflows, liquidations (figures conflict $223M–$480M).

**Short-term call (horizon Dec 31; registered, no plan rule).** Read: **no directional edge; the market prices a wide range
centred on today with downside skew.** Buckets for the **Dec 31 daily close (Binance)**, from Deribit 1JAN27 put spreads
(±$1K around each strike, risk-neutral, no edge claimed): **< $40K 19%, $40–44K 19%, $44–50K 42%, > $50K 20%.** Also record
whether the Dec 5 low $40,832.87 breaks by Dec 31. Scored Jan 1, 2027. Prior calls: Nov 12 "miss, deeper"; Dec 1 outcome in its
31% bucket (Brier worse than flat).

**Review.** The plan already holds the answer: 65% deployed Dec 6, 35% waits for a weekly close under $44K. Two closes landed
$38–306 above the line, so Sunday is close to a coin flip weighted against firing (~25–30%). Nothing argues for changing the
trigger mid-week: the rule is a weekly close precisely so an intraday wick ($42.5K) does not fire it. Risk cluster: BoE/ECB
Dec 17, BoJ Dec 18, Dec 20 close, ANT NDX entry Dec 21.

**Falsifiers (hand-checked, not rendered):** none fired — no ATH, low $40,833 > $30K, week 70 is Feb 8, 2027.

**Edited (en/pt/es):** `mac` Fed policy (Jan hike ~70–77%, hot core PPI), ETF flows (four outflow sessions, ~−$778M), Crypto
shock (window to Dec 16), Stocks (Dec 15–16 closes); `hv_odds_n` 25% → 39%, `hv_odds_v` → Dec 17. `EVENTS`: `ant_lock` and
`ppi_nov` (Dec 15) deleted with their `ev` text (30 → 28 rows).
**Checked:** `node scripts/test_page.js` 66 passed; parity 121/121, `mac` `e`/`k` and `bs` `k`/`st` equal, `ev` ids equal, 28
EVENTS all with text, no orphan text; sweep for "7,066"/"7.066", "Dec 1–13"/"1–13 dez"/"1 al 13 dic" → 0 hits; remaining "25%"
hits are bp/CSS/epoch text, not the old odds. **Not done:** headless render; `bs` static rows (the `hash` row still says "next
retarget ~Dec 12", now past); Strategy mNAV and USD reserve; BoE/ECB/BoJ outcomes. **A full research pass is overdue** — §2
cadence is weekly since the close under $57K, last pass Dec 1.

---

## 2026-12-14 (Monday check + interim) — Dec 13 weekly close $47,601.21: capitulation not fired; Dec 1 short-term call scored (outcome in its 31% bucket); Polymarket $40K 36% → 25%; plan unchanged

Owner asked to run the updates and give the conclusion. **Interim check + Monday gate read, not a research pass:** `an_asof`
stays Dec 1, `ev_asof` stays Nov 10. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed; no new
probability.** Reads Dec 13 21:38–23:59 UTC; gate read Dec 14 00:01 UTC. One sonnet subagent (press; thin, several items not found).
Disclosure as before: the assistant is built by Anthropic.

**Gate (capitulation, 35%): not fired.** Binance BTCUSDT Dec 7–13 weekly close **$47,601.21** (Dec 13 daily: O 47,625.37,
H 48,745.12, L 47,440.44) > $44,000. `BAND_FIRED` stays Dec 6, Dec 6, null. Next print Dec 20 close (`cap_gate` row rolled to
Dec 20). Week range $45,649–51,100: no new cycle low ($40,832.87, Dec 5).

**Dec 1 short-term call, scored as registered:** stated < $57K 31%, $57–64K 45%, > $64K 24% → outcome **< $57K** (the 31% bucket);
$55,130 broke Dec 3 (yes). Three-bucket Brier 0.74 vs 0.67 for a flat 1/3 prior: worse than no forecast. Second short-term call in
a row that missed deeper (Nov 12 "miss, deeper"). The call claimed no edge and used option-implied odds; both times the realised
path ran past the risk-neutral downside. No rule drawn from N = 2.

**SpaceX index-buy anchor (Dec 11 scenario, item 1):** formally scored Dec 21, but already decided **miss** — Dec 6 low $42,938.99
(and Dec 11 $45,649.23) sit under the Dec 12–13 lows ($46,941.81 / $47,440.44), so they cannot be the lowest of Dec 6–20.

**Market (read Dec 13 ~21:40 UTC):** Binance $47,955; funding 7-day avg +0.0002%/8h (flat); DVOL 66.4. On-chain (CoinMetrics,
Dec 12): RP $50,932, MVRV 0.934, NUPL −0.071, Z −0.109; spot ~6% under RP. BGeometrics rows (SOPR 0.981, Puell 0.605, STH-MVRV
0.711) still dated Dec 6 (`stale: onchain`). `etf` (Dec 11): d5 +0.57, d20 −4.85. Polymarket (Gamma, Dec 13 21:39 UTC, open
contracts, year-end touch): ↓$45K 64.5, **↓$40K 24.65**, ↓$35K 9.65, ↓$30K 4.55, ↓$25K 2.05; ↑$55K 26, ↑$60K 8.5, ↑$65K 2.85,
↑$70K 1.7. S&P 500 Dec 11 close 7,066.17 (+0.3%; Yahoo). ANT closes Dec 10 $116.20, Dec 11 $121.64 (Yahoo).

**Press (subagent, secondary):** CR passed the Senate Dec 11 (82–14 per GovExec, through Mar 19); signature not confirmed, no
lapse reported. January hike ~70% (Kalshi, Dec 11; Polymarket ~74%). ETF Dec 10 −$40.8M (press); Dec 11 figure found was likely
a 2025 article, not used. Strategy: nothing after the Dec 7 8-K. No exploit/depeg/failure > $100M Dec 11–13 found. ANT NDX entry
Dec 21 per Nasdaq via press (one outlet still disputes); ~303M-share lock-up Dec 15. BoJ: no odds newer than Dec 1 (~70–93%).
Fear & Greed: not found.

**Review.** A quiet week inside the $44–51K range the options priced on Dec 11; the close landed in the ~85% middle bucket.
The year-end odds of a $40K touch fell from 36% to 25% with two weeks less time, not on new information. Nothing argues for
changing the plan: probe + core (65%) fired Dec 6; the 35% capitulation tranche waits for a weekly close under $44K.
Next risk cluster Dec 15–18: ANT lock-up + PPI (Dec 15), BoE/ECB (Dec 17), BoJ (Dec 18); NDX entry Dec 21.

**Falsifiers (hand-checked, not rendered):** none fired — no ATH, low $40,833 > $30K, week 70 is Feb 8, 2027.

**Edited (en/pt/es):** `mac` Fed policy (Jan hike ~70%, Kalshi Dec 11), ETF flows, Crypto shock (window to Dec 13), Stocks (Dec 11
close); `hv_odds_n` 36% → 25%, `hv_odds_v` → Dec 13. `EVENTS`: `retarget7` (Dec 12) deleted with its `ev` text (31 → 30 rows);
`cap_gate` moved Dec 13 → Dec 20.
**Checked:** `node scripts/test_page.js` 66 passed; parity 121/121, `mac` `e`/`k` and `bs` `k`/`st` equal, `ev` ids equal, no
orphan text; sweep for "36%" / "69%" / "Dec 1–9" → 0 hits. **Not done:** headless render, `bs` static rows, Strategy mNAV, BoE odds.

---

## 2026-12-12 (page section) — "Under the average cost": past bottoms under the Realized Price, replayed on 2026

Owner asked how deep and how long past cycles closed under the Realized Price and how long after the first close under the
low came; liked the "if 2026 repeats" replay and asked for it as a section. **No band, gate, threshold or falsifier changed.**

**Data:** CoinMetrics community daily (PriceUSD, CapMVRVCur), RP = price ÷ MVRV, daily closes; `scripts/build_rp_episodes.py`.

| Bottom | First close under | Low (close) | Low vs RP | Days to low | Closes under | Last close under (day) |
|---|---|---|---|---|---|---|
| 2011 | 2011-09-09 | 2011-11-18 | −57.7% (worst −61.3% Oct 19) | 70 | 152 | 212 |
| 2015 | 2014-10-04 | 2015-01-14 | −43.6% | 102 (13 from the Jan 1 re-break) | 304 | 383 |
| 2018 | 2018-11-19 | 2018-12-15 | −31.0% | 26 | 134 | 133 |
| 2022 | 2022-06-13 | 2022-11-09 | −24.6% | 149 (3 from the Nov 6 re-break) | 179 | 213 |
| 2026 | 2026-12-04 | 2026-12-05 so far | −17.2% | — | 8 (to Dec 11) | — |

2018 reads 134 closes under against 133 in the Dec 6 entry: a CoinMetrics revision, not a method change. Mar 2020 (6 closes,
−12.3%) left out as a crash, not a cycle bottom. Ranges on the page are over 2015/2018/2022 (the page's cycles 1–3); 2011 is
drawn muted and quoted beside them. Depth shrinks every bottom (−58, −44, −31, −25); time to the low has no trend.

**Replay against RP $51,039 (Dec 11), day 0 = Dec 4:** like 2018 → Dec 30, 2026 at ~$35.2K; like 2011 → Feb 12, 2027 at
~$21.6K; like 2015 → Mar 16, 2027 at ~$28.8K; like 2022 → May 2, 2027 at ~$38.5K. Two of four replays break falsifier #4
(low under $30K); the 2015 and 2022 ones put the low after week 70 (Feb 8, 2027), the clock falsifier's date. Arithmetic,
not a forecast: RP drifts during a bottom. The page recomputes these with the live RP.

---

## 2026-12-11 (scenario registered) — SpaceX analog mapped past the low: rally top ~Feb 25, 2027, low break ~Apr 26, 2027 (N = 1, not a forecast)

Owner asked when the analog puts the bottom, then to record the post-low mapping as a dated scenario to score later. **Log
only: no page key, band, gate, threshold or probability changed; the plan does not use this.** Disclosure as before: the
assistant is built by Anthropic.

**Where the analog put the low (from the Dec 7 table):** debut → low +18/+19 d → Dec 7–8; S-1 → low +41/+42 d → Dec 6–7;
depth −24/−25% from the S-1 → ~$60K. Actual so far: Dec 5, $40,832.87 (+16 d after the debut, +40 after the S-1) — timing
within 1–3 days, depth double. Index-buy anchor (low 5–6 days before the last close ahead of the Dec 21 NDX entry) → Dec 12–13,
still open.

**SpaceX after its low (Binance):** Jul 1, 2026 low $57,800.19 → Sep 21 peak $87,395.67 (+51.2%, 82 days) → the Jul 1 low broke
Nov 20 (142 days). SpaceX lock-up lapsed Dec 8, 179 days after its Jun 12 debut.

**Mapped onto Anthropic (day 0 = Dec 5, 2026 low $40,832.87), mechanical:**
- Rally top ~**Feb 25, 2027**, ~**$61.7K** (+51.2%).
- Low tested and broken ~**Apr 26, 2027**.
- Main lock-up equivalent ~May 17, 2027 (Nov 19 debut + 179 d); Anthropic's early tranches (~303M Dec 15, the rest through
  Feb 2) have no SpaceX counterpart.

**Scoring, fixed now (Binance BTCUSDT daily, UTC):**
1. **Index-buy anchor** — scored Dec 21: hit if the lowest daily low of Dec 12–13 is the lowest low of Dec 6–20.
2. **Rally top** — scored May 10, 2027: take the highest daily close between Dec 5, 2026 and Apr 26, 2027. Timing hit if it
   falls Feb 11–Mar 11, 2027 (±14 d); depth hit if it is $55.6K–67.9K (+36% to +66%, i.e. ±15 points of the +51%).
3. **Low break** — scored May 10, 2027: hit if a daily low under $40,832.87 first prints Apr 12–May 10, 2027 (±14 d); a break
   before Apr 12 is "early", none by May 10 is "no break".
If a new cycle low prints before any of these is scored, the mapping is void from that date (day 0 moved), recorded as such.

**Caveats:** N = 1; the depth already diverged by a factor of two; the IPO-drain test closed "not evidenced" and the Oct 29
seven-IPO study found no consistent BTC effect; the December fall has its own named causes (quantum scare, AI trade, >$7B
liquidations, Fed hikes). Path similarity is not causation.

---

## 2026-12-11 (interim check) — Hawkish FOMC + CPI sell-off undid the $51K bounce; Dec 13 capitulation gate ~9% (options); Polymarket $40K 36%; nothing fired, plan unchanged

Owner asked to update the data, review the analyses and recommend. **Interim check, not a research pass:** `an_asof` stays
Dec 1, `ev_asof` stays Nov 10. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or `CYCLE_LOW` changed; no new
probability.** Reads Dec 11 23:31–23:40 UTC. One sonnet subagent (press). Disclosure as before: the assistant is built by Anthropic.

**Market (read):** Binance $46,897.59 (23:31 UTC); daily closes Dec 9 50,433.05 (high 51,100.24), Dec 10 46,920.25, Dec 11
46,897.59 (low 45,649.23). Coinbase closes Dec 9 50,438.99, Dec 10 46,884.03 (raw premium −0.08%). Funding 7-day avg
+0.0007%/8h (flat, no short crowd). DVOL 70.0. On-chain (CoinMetrics, Dec 10): RP $51,310, MVRV 0.916, NUPL −0.092, Z −0.139;
spot −8.6% under RP. BGeometrics rows (SOPR, Puell, STH-MVRV) still dated Dec 4 (`stale: onchain`). `etf` (Dec 10): d5 +0.23,
d20 −4.93. Polymarket (Gamma, Dec 11 ~23:35 UTC, year-end touch): ↓$45K 78.5, ↓$40K 35.65, ↓$35K 13.95, ↓$30K 6.65,
↓$25K 2.95; ↑$55K 23.5, ↑$60K 6.5, ↑$70K 1.1. ↓$45K, ↑$55K and ↑$60K are probably re-listed contracts ("back below/above"),
not new extremes; not checked per contract.

**Dec 13 capitulation gate (weekly close < $44K), market-implied:** Deribit 44K put mark IV 63% (13DEC, 08:00) and 75% (18DEC);
total-variance interpolation to Dec 14 00:00 UTC (48.5 h) → 68%, lognormal digital **10.9%**; strike-IV lognormal overstates a
digital under put skew, so **~8–10%**. Close > $50K ~5–7%. Range $44–50K ~85%.

**Press (subagent, secondary):** FOMC Dec 9 +25bp to 4.00–4.25%, unanimous; 2027 median dot 4.6% (from 4.1%), longer-run 3.4%;
no forward guidance; BTC rejected at $48K after the decision. CPI Dec 10 headline −0.1% m/m, 3.7% y/y (in line), core +0.2%,
2.9%; S&P 500 7,258.07 → 7,046.57 (−2.9%) and Nasdaq −3.0% that day (Yahoo chart API, read; cause not attributed); Polymarket Jan hike ~69%. CR: House passed Dec 9 (through Mar 19, no Iran provisions),
Senate advanced it Dec 11 85–14 (procedural, per govexec/ABC); final passage not confirmed at the read — a brief weekend lapse
was still possible (Washington Times); a long lapse would delay PPI (Dec 15). ETF (SoSoValue via press): Dec 7 +213.9, Dec 8 +418.1, Dec 9
~+177.1, Dec 10 ~−41. Strategy: nothing after the Dec 7 8-K (500 BTC bought at $48,270; 853,000 BTC, avg $75,409). No confirmed
exploit/depeg/failure > $100M Dec 8–11 (one ffnews item on the Oct 29 Binance theft, uncorroborated). BoJ Dec 18 hike ~75–86%
(Dec 1 figures; no newer). ANT: closed $115.68 Dec 7; ~303M shares unlock Dec 15; NDX entry Dec 21 (confirmation disputed in press).
SpaceX lock-up lapsed Dec 8, closes Dec 8 $135.13, Dec 9 $137.98. Fear & Greed: no current figure found.

**Review.** The Dec 9 bounce peaked at $51,100 intraday, just under the Realized Price ($51.3K, Dec 10), and closed at $50,433.
No inference drawn from that: in 2022 price got back above RP several times before the Nov 21 low (Dec 9 entry). The macro side
worsened (second Warsh hike, higher 2027 dots, equities −3%), but the crypto-specific side improved slightly: ETF flows near
flat after −$6.2B in November, funding flat, no new shock. Nothing in this read argues for changing the plan either way: the
probe + core tranches (65%) fired at the Dec 6 close ($46,429) and buy at market during that week (range $45.6–51.1K; the
owner's fills are not known here); the 35% capitulation tranche waits for a weekly close under $44K,
which the options price at ~9% for Sunday and Polymarket at ~36% for a touch of $40K by year-end.

**Short-term read (not a new registered call):** no edge; Dec 13 close < $44K ~9%, $44–50K ~85%, > $50K ~6%. Next risk cluster
Dec 15–18: ANT lock-up + PPI (Dec 15), BoE (Dec 17), BoJ (Dec 18). The Dec 1 call is scored Dec 14 as registered.

**Falsifiers (hand-checked, not rendered):** none fired — no ATH, the low ($40,833) is above $30K, week 70 is Feb 8, 2027.
Checklist static rows unchanged (5 off, 2 partial; 8 live); the family count was not rendered.

**Edited (en/pt/es):** `mac` Fed policy / ETF flows / Stocks (S&P figure read, not press), `hv_odds_n` 34% → 36%, `hv_odds_v` date → Dec 11. Past `EVENTS`
rows and `ev` text deleted: `avgo_q4`, `fomc_dec`, `cpi_nov`, and `cr` + `ndx_recon` (Dec 11, expiring
within the hour) (36 → 31 rows).
**Checked:** `node scripts/test_page.js` 55 passed; parity 96/96, `mac` `e`/`k` and `bs` `k`/`st` equal, `ev` ids equal, no
orphan text; sweep for "34%" / "Dec 9)" → 0 hits. **Not done:** headless render, `bs` static rows, Strategy mNAV, BGeometrics staleness (source side).

---

## 2026-12-09 (page redesign) — Essentials only, visual first; buy-now trigger and falsifier #6 retired; readiness % removed

Owner: the page carries too much; keep what matters most and make it read at a glance. **Presentation and scope change, not a
research pass:** `an_asof` stays Dec 1, `ev_asof` stays Nov 10. **No band, allocation, gate, threshold, `st`, `BAND_FIRED` or
`CYCLE_LOW` changed; no new probability; no signal removed.** Disclosure as before: the assistant is built by Anthropic.

**Owner decisions (Dec 9):**
1. **Buy-now trigger retired entirely** — the section, falsifier #6 (`fal[5]`), the weekly manual Coinbase-premium read
   (`CBP_LAST`, `cbpStreak()`), `trigPct()`, `TRIG_ST`, the `adj` event, keys `trig`, `trig_n`, `tg_*`. Record of the sixteen
   adjudications (Aug 24–Dec 7, never fired): `MAINTENANCE.md` §2b. The `etf` checklist row keeps the +$1.5B bar (`ETF_BAR`).
2. Brazil comparison collapsed to one footer line with the three links.
3. Text: essentials only. Events = timeline of the next five, rest in a disclosure; each why one sentence of ≤ ~12 words; past
   `EVENTS` rows and their text deleted (95 → 36 rows; rule reversed in `MAINTENANCE.md` §2). Macro = chips coloured
   headwind / mixed / tailwind with the live figure where `k:` exists, one sentence per row in a disclosure; the scheduled-events
   row dropped. "Landed" outcomes are recorded here only.
4. Checklist = four family gauges, the 15-row table in a disclosure. Readiness % removed (`BS_W`, expert/equal, `bs_ready`).

**Also removed:** chart 1 (cycles aligned at the ATH) with its click panel (`CYCLE_ATHS`, `calcAtWeek()`, `calcMA()`,
`calcRSI()`); the timing-method cards (`cvt`) and price-anchor cards (`cvp[0]`, `cvp[2]`); the four-threshold Polymarket card
(`cvp[3]`), now one figure in the verdict (`hv_odds_n`); the confirmation-signals block; the ladder table (the price map carries it).

**Added (derived, no new input):** next-action line (`nextAction()`: next unbought band, its gate, distance from spot, next
Monday read), plan bar (`planBought()`: 65% bought / 35% waiting), bought/waiting marks and the on-chain floor on the price map,
and a distance meter per falsifier (`falDist()`). **A meter measures one leg only** (price, week or signal count); a level
reached reads "level reached", never "fired" — #2 and #3 also need the family count, #1 a date, #5 a confirmed bottom.

**Bug fixed with its tests:** `verdictAction()` answered "below the plan's last band" (`hv_none`) for any price outside the
bands with no unbought band under it — e.g. $37K with the capitulation tranche unbought, or above the bands with all three
bought. It now says the unbought zone buys at the next weekly close under its gate (`hv_under`), or that all three are bought
(`na_done`); `hv_none` is left for a price under the last band with all three bought.

**Verdict wording changed, not on the owner's list:** a fired band now reads "already bought at the {date} weekly close"
(`hv_bought`) from the firing close on. Before, the week after the close read "this tranche buys now" (`hv_in`) — on the new
card that sat directly above a plan bar and a price map marking the same tranche bought. `hv_in` and `lastWeeklyClose()`
removed; to restore the firing-week wording, see `git show bd03a09:index.html` (`verdictAction`).

**Size:** desktop 1280 px 9,853 → 3,387 px tall; phone 390 px 20,172 → 5,432 px; visible words (EN) 3,137 → 646 closed,
2,280 with every disclosure open; i18n 136 → 96 keys per language; `index.html` 203.9 KB → ~127 KB.

**Readings that left the page, moved here verbatim (EN, as published Dec 9):**
- Macro scheduled-events row (`mac`, "Events"): "Most weight: the Dec 9 FOMC, CPI on Dec 10, the Dec 11 funding deadline (no deal yet; talks tie it to Iran-war provisions, press) and the Dec 13 weekly close (the capitulation gate, $44K); then the BoJ on Dec 18 (a hike ~86% priced, press). Landed: the Dec 6 weekly close was $46,429, under $57K and $50K, so the probe and core tranches fired; the cycle low is $40,833 (Dec 5, Binance). The SpaceX lock-up expired Dec 8 (share counts conflict, press). Anthropic (ANT) enters the Nasdaq-100 on Dec 21; ~303M shares unlock Dec 15 (press)."
- Falsifier #6 (`fal[5]`): "The low is in and the zones never fill. That can no longer happen: the Dec 6 weekly close ($46,429) filled the probe and core zones. The buy-now trigger never fired at sixteen Monday checks (Aug 24–Dec 7)."
- Trigger status (`tg_last`): "Last check, Dec 7: 0 of 3 (weekly close $46,429). Next check: Monday, Dec 14."
- Verdict counter-scenario (`hv_prob` + `hv_prob_n` + `hv_prob_v`): "Is the low already in at $57.8K? No. Resolved Nov 20: Binance traded at $57,778, under the Jul 1 low of $57,800. No new estimate while the low is still moving (new low $40,833, Dec 5); the prediction market prices $40K at 34% and $35K at 15% by year-end (Dec 9)."
- Timing methods (`cvt_sum`): "All four landed on Sep–Nov 2026, but they reuse the same three past cycles, so they agree by construction. The window closed on Nov 30; a low after that date falls outside it."
- Price anchors (`cvp_sum`): "The plan assumes a shallower fall than past cycles. If the low is already in, the buy-now trigger above is what keeps the plan from waiting forever."
- Confirmation signals (`trig_n`): "When all four fired together, past bottoms were already in. Now: none fired, one partial."
- Polymarket card (`cvp[3]`): "Below $40K 34.2%, $35K 14.9%, $30K 7.2%, $25K 4.2% by year-end; above $90K 1.4% (Dec 9)"

The rest of the retired text (15 Brazil-comparison keys, the `cvt`/`cvp` card bodies, the long event whys and macro rows, the
59 removed `EVENTS` rows) is in git: `git show bd03a09:index.html`.

**Not changed, flagged:** `og.png` still draws `now · −52%` (spot is −61.5%); what the card shows — the drawdown chart, the
Sep–Nov window, the $44–50K core zone — is still on the page, so it was not regenerated here.

## 2026-12-09 (interim check) — Pre-FOMC: two ETF inflow sessions, Polymarket $40K 47% → 34%; Dec 13 capitulation gate ~15–19% (options); nothing fired; Fable review

Owner asked to update, search news/agenda, have the analysis reviewed by Fable, and recommend. **Interim check, not a research
pass:** `an_asof` stays Dec 1, `ev_asof` stays Nov 10. **No band, allocation, weight, threshold, trigger leg, `st`, `TRIG_ST`,
`BAND_FIRED`, `CYCLE_LOW` or `CBP_LAST` changed; no new probability.** Reads Dec 9 10:09–10:15 UTC. One sonnet subagent
(press), one fable subagent (read-only review of the draft). Disclosure as before: the assistant is built by Anthropic.

**Market (read):** Binance $48,470 (10:10 UTC); daily closes Dec 7 47,428.06, Dec 8 47,328.08 (low 46,191.05). Coinbase premium
raw Dec 8 −0.094% (47,283.62 vs 47,328.08) — run still negative. Funding 7-day avg +0.0016%/8h. DVOL ~74.6. On-chain
(CoinMetrics, Dec 8): RP $51,476, MVRV 0.920, NUPL −0.087, Z −0.133; STH basis $64,222 → live STH-MVRV ~0.75 (the 0.83 print is
Dec 2). Polymarket (Gamma, 10:10 UTC, year-end touch): ↓$40K 34.15, ↓$35K 14.9, ↓$30K 7.15, ↓$25K 4.15, ↓$20K 2.65; ↑$90K
1.35, ↑$100K 1.15. Deribit (10:10 UTC): Dec 25 OI calls 115.5K / puts 87.7K BTC (largest 80K C, 45K P, 35K P); Dec 11 ATM IV
~85%, 44K put 108%; Dec 18 44K 86%.

**Dec 13 capitulation gate, market-implied (lognormal at strike IV, T 4.58 d):** P(close < $44K) 16.9% (86%) – 23.0% (108%);
total-variance interpolation 18.8%; strike-IV lognormal overstates a digital under put skew, so **~15–19%**. < $40K ~5%.
Fable's flat-vol, zero-drift model: ~41–45% for at least one weekly close < $44K through Dec 27 (a model, not a price).

**Press (subagent, secondary):** FOMC today 19:00 UTC (chair Warsh), +25bp ~95%, 50bp ~5%; dots/2027 the risk. CPI Dec 10
consensus not verified (one unverified −0.1% m/m headline snippet; prior levels disagree 3.7/3.9% y/y). CR Dec 11: no deal,
talks tie defense money to Iran-war provisions; no odds. ETF: week Dec 1–4 −$1.8B (IBIT −$1.54B, its record weekly outflow);
Dec 7 +$214M (IBIT −$120M), Dec 8 +$418M (one source dates the $214M to Dec 8). `d5` −1.16 implies an unsourced positive day
(~Dec 2) — the outflow run ended before Dec 7. Nvidia late-filing notice Dec 4 (material weaknesses, board probe), five
straight losses, 10-Q due Dec 9; Tesla −10% Dec 7 (SpaceX merger talks ended). S&P 7,209.54 Dec 7, 7,257.08 Dec 8. SpaceX
lock-up lapsed Dec 8 (328M / 798M / 912M shares, sources conflict); no Dec 8–9 price found. ANT: no Dec 7–9 price found;
NDX recon Dec 11; ~303M shares unlock Dec 15. BoJ Dec 17–18 hike to 1.5% ~86–89%; USD/JPY 160.7. Quantum story: the trigger
was a Dec 2 NSA/CISA/White House post-quantum migration push; P=BQP rumour unverified; BIP-360/361 still drafts. No exploit,
failure or depeg > $100M found Dec 6–9. Fear & Greed 4 (Dec 8). Strategy: nothing after the Dec 7 8-K.

**Fable review — adopted corrections to the draft:** (1) −62% was spot; the low is −67.7% intraday / −65.9% close, already
past the ~$44K (−65%) marker; (2) −17% close vs RP is *shallower* than 2018 (−31%) and 2022 (−25%), not "within" them, and
the 133–304 days list dropped 2020 (6 days); (3) "a weekly hold above RP = first evidence the low is in" rejected: 2022 had
MVRV > 1 on Aug 25, Sep 10–12 (Sep 11 a weekly close) and Nov 4–5 before the Nov 21 low (history.json) — and the page
issues no low-is-in estimate; (4) Dec 1 short-term call not scored early (Dec 14 as registered; P(< $57K) ~95–97% now);
(5) hand count 7 of 15 on, 2 of 4 families (valuation, capitulation), flows and macro dark — not rendered, unverified on page.
Also from the review: upside paths leave the plan nothing to do (`trigPct()` = 0); funding is flat-positive, no short crowd.

**Short-term read (not a new registered call; the Dec 1 call scores Dec 14):** no edge; market odds for the Dec 13 close
< $44K ~17%, $44–50K ~47%, > $50K ~35%.

**Edited (en/pt/es):** `mac` Fed policy / ETF flows / Crypto shock / Events / Stocks, `cvp[3]`, `hv_prob_v`. ES `mac` line
re-serialized: a few literal accents became `\uXXXX` (convention; renders the same).
**Checked:** `node scripts/test_page.js` 40 passed; parity 136/136, `mac` `e`/`k` equal, `ev` ids equal; sweep for 46.7 /
23.4% / "47% for" / 1.9% → only cycle-chart coordinates. **Not done:** headless render, `bs` static rows, Strategy mNAV.

---

## 2026-12-07 (agenda update) — Strategy Dec 7 8-K: bought 500 BTC, sold none; SpaceX lock-up size per TradingKey

Owner asked for today's agenda updates and their likely BTC impact, then to record them. **Row edits only:** `an_asof` /
`ev_asof` unchanged; no band, weight, threshold, trigger leg or probability changed. One sonnet subagent (web).

**Strategy 8-K (sec.gov, read by the subagent; accession 0001193125-26-488929):** Nov 30–Dec 6, bought **500 BTC for $24.1M,
avg $48,270**, no sales; 853,000 BTC, cost $64.32B, avg $75,409. USD Reserve $3.70B, USD Cash $813.5M; $17.2M of the reserve
paid preferred dividends. ATM: common only, 4,371,371 shares, $319.7M net; $292.7M funded STRC repurchases. The press-reported
$1B reserve move (TokenPost Dec 5) is **not in the filing**; its only $1.0B is the remaining MSTR buyback authorization.
Read: the forced-sale fear did not materialize; 500 BTC is too small to matter for price.

**SpaceX lock-up (TradingKey, Dec 6):** restrictions lift Dec 8; remaining shares ~328.4M or ~797.6M depending on early-release
conditions (was "about 800M", press). Prospectus still not read.

**Press, not put on the page:** BTC ~$46.5–48.3K on Dec 7 depending on source/time (snippets); Fear & Greed 6; CME ~95% for
+25bp Dec 9 (CryptoTicker; FedWatch not read, 50bp not found); CPI consensus 3.7% y/y, core 0.2% m/m (search summary); CR
expected before the Dec 11 deadline, no prediction-market figure found; Broadcom consensus ~$34.9B rev, ~9.8% implied move.

**Edited (en/pt/es):** `mac` Strategy row (week tail), `ev` `spx_lock`. **Checked:** `node scripts/test_page.js` 40 passed;
sweep for 852,500 / 1,195 BTC / 3.71B / "800M" → 0 hits in index.html, README, og-card.

---

## 2026-12-07 (data fix) — CoinMetrics fallback for Realized Price, MVRV, NUPL, MVRV-Z: BGeometrics ran 7 days behind; NUPL and MVRV-Z now read on

Owner: "the average cost looks outdated". It was: `data.json` carried BGeometrics readings dated **Nov 30** on Dec 7 (the
06:13 build), through the Dec 3–5 crash. The Realized Price row is spot over the published price, so it was only ~2% off
($52,871 vs $51,760), but **NUPL (+0.114) and MVRV-Z (+0.219) are published values, not spot-relative**: the page scored
NUPL *off* and MVRV-Z *partial* with spot ~10% under the Realized Price, where both are negative by definition.

**Fix (`build_data.py`):** CoinMetrics community (keyless, one-day lag) fills `realized_price`, `mvrv`, `nupl`, `mvrv_zscore`
when its reading is strictly newer; tagged `src: coinmetrics`; `history.json` untouched (calibration stays one provider).
**Same definitions, verified before wiring:** RP = PriceUSD / CapMVRVCur, NUPL = 1 − 1/MVRV, MVRV-Z = (mcap − realized cap) /
*expanding population* σ(mcap). Against BGeometrics: Nov 30 RP 52,900.3 vs 52,870.7, MVRV 1.1264 vs 1.1282, NUPL 0.1122 vs
0.1136, Z 0.2163 vs 0.2192; Nov 29, Nov 20, Mar 13 2024 (Z 3.0497 = 3.0497) and Nov 21 2022 (Z −0.3163 = −0.3163) likewise. A
full-history σ gives 1.47 / −0.14 on the 2024/2022 dates — wrong; the expanding one matches. SOPR, Puell, STH-MVRV have no
community equivalent and stay on BGeometrics (still Nov 30), so `stale: ['onchain']` stays, honestly. The page's stale badge
now names the **oldest** on-chain date (`ocOldest`), which would otherwise have read Dec 6.

**Published (Dec 6):** RP **$51,760**, MVRV **0.895**, NUPL **−0.117**, MVRV-Z **−0.176**. Checklist: `nupl` off → **on**,
`mvrv` part → **on** (`rp` was already on). No threshold, weight or gate changed; the core gate's "price under the Realized
Price by construction" now shows on the page as well.

**History (CoinMetrics daily, for the owner's question):** deepest close vs Realized Price per bottom — 2011 −61% (152 days
under), 2015 −44% (304), 2018 −31% (133), Mar 2020 −12% (6), 2022 −25% (179); 2026 so far −17% close / −21% intraday, 3 days.

**Tests:** `test_build_data.py` +4 (values and expanding Z, short-history rejection, newer-only overlay, `main` publishes
the fallback and keeps `onchain` stale) — fail against HEAD; module stubs `fetch_coinmetrics` so no test hits the network.
`test_page.js` +2 (`ocOldest`). 12 and 40 passing.

---

## 2026-12-07 (Monday check, sixteenth adjudication) — Dec 6 weekly close $46,428.74 fired probe + core (65%), not capitulation; trigger 0 of 3; SpaceX analog: timing near, depth double

Owner asked for news, market, agenda update, a review and a recommendation, and when the SpaceX analog puts the BTC low
relative to the Anthropic IPO. **Interim check + Monday adjudication, not a research pass:** `an_asof` stays Dec 1, `ev_asof`
stays Nov 10 (new rows added, existing dates not re-checked at the publishers). **No band, allocation, weight, threshold,
trigger leg, `st` or `TRIG_ST` changed; no new probability.** Reads Dec 7 ~01:00–02:20 UTC (clock read 02:16 UTC; earlier read times not clocked). One sonnet subagent (press).
Disclosure as before: the assistant is built by Anthropic; the ANT rows rest on press.

**Correction to the Dec 5 entry:** it said a Dec 6 close "near the read" (~$43.2K) would fire all three bands. The close was
**46,428.74** — under $57K and $50K, **not under $44K**. The $40,832.87 intraday low and the Dec 5 daily close (43,078.71)
do not count under the Nov 21 rule (completed weekly close). **Probe 20% + core 45% buy at market this week; capitulation
(35%) waits — next print Dec 13 close, read Dec 14.** `BAND_FIRED` = Dec 6, Dec 6, null. `CYCLE_LOW` re-seeded 40,832.87 (Dec 5).

**Sixteenth adjudication (Dec 7 window): 0 of 3.** Leg 1 46,428.74 < 70K. Leg 2 raw −0.0823% on the Dec 6 close (Coinbase
46,390.51 vs Binance 46,428.74; USDT 0.99906 → adjusted +0.012%) — not fired; the negative run since Sep 5 continues (93 closes;
every raw close Nov 22–Dec 6 negative, −0.08 to −0.19%). Leg 3 `etf.d20` −6.71 (`etf.d` Dec 4, the last session). With probe
and core bought, `trigPct()` = 0: the trigger has nothing left to deploy (`tg_lead` now reads "(0% of the plan)" — awkward,
not redesigned; owner's call). Falsifiers: none fired (low > $30K; week 70 is Feb 8, 2027; no ATH); `fal[5]` ("zones never
fill") can no longer happen.

**Press (subagent, secondary):** rebound to ~$46–47K Dec 6 after a Dec 5 OpenAI + Anthropic statement ("no immediate threat
to the public", Crypto Briefing Dec 6); the Dec 5 entry's "denied P=BQP post" was not found by this search — both stand as
press. WSJ Dec 3: OpenAI revenue flat at ~$50B annualized → Nvidia −8% Dec 4, S&P 7,297 (−1.5%). ETF Dec 3 −715.6, Dec 4
−535.7; week −$1.80B. Payrolls −6K, unemployment 4.0%. FedWatch: Dec 9 +25bp fully priced, 50bp 4–6%, Jan second hike ~66%.
CPI Dec 10 consensus 3.7% y/y headline. BoJ Dec 18 hike ~86%. Gov't funding expires Dec 11. Strategy 8-K due Dec 7 (Nov 30–
Dec 6 sales?), board may move $1B from the USD reserve to unrestricted cash (TokenPost Dec 5). No exploit/depeg/failure Dec 3–7
found. ANT closes Dec 3 121.04, Dec 4 126.00 (Yahoo chart API, read). Nasdaq-100 fast entry announced Dec 3, effective Dec 21 open; reconstitution results Dec 11 after the close; J.P. Morgan ~$12.7B passive buy (Bloomberg headline + others, one search; Nasdaq release not read).
SpaceX ~800M shares unlock Dec 8. ANT lock-up: ~303M Dec 15, ~1.63B through Feb 2 in five tranches (press; counts conflict).

**Polymarket (Gamma, Dec 7 before 02:16 UTC, by year-end):** ↓$40K 46.65, ↓$35K 23.35, ↓$30K 11.2, ↓$25K 6.75, ↓$20K 4.0;
↑$90K 1.9, ↑$100K 1.0.

**SpaceX analog — where it put the low (N = 1, descriptive):**

| Anchor | SpaceX | Mapped onto Anthropic | Actual |
|---|---|---|---|
| Debut → lowest close / intraday | +18 / +19 days (Jun 30 / Jul 1) | Dec 7 / Dec 8 | low Dec 5 (+16) |
| S-1 → lowest close / intraday | +41 / +42 days | Dec 6 / Dec 7 | Dec 5 (+40) |
| Low before index buy (Jul 6 close) | 6 / 5 days | Dec 12–13 (vs the Dec 18 close before the Dec 21 open) | — |
| Depth from S-1 close | −24.4% close / −25.5% intraday | ~$60.6K / ~$59.7K | −46.3% close (43,078.71) / −49.1% intraday |

Timing of the low so far (the debut/S-1 dates have not all passed, the FOMC is ahead) landed within two days of the debut and S-1 anchors; the depth was double, with its own named causes (quantum scare,
AI-trade crack, >$7B liquidations). The index-buy anchor still points at Dec 12–13 (5–6 days before the last close ahead of the Dec 21 open). SpaceX's own "low" was the Jul 1 low
that broke in November, so even a matched analog marks a local low, not the cycle low. Drain test stays closed.

**Edited (en/pt/es):** `tg_last`, `hv_prob_v`, `fal[5]`, `cvp[3]` v+d, `mac` Fed policy / Crypto shock / Events / Stocks,
`ev` `ndx_ant`, `spx_lock`; new `EVENTS` + `ev`: `mstr_8k` (Dec 7), `avgo_q4` (Dec 9), `cap_gate` (Dec 13), `ant_lock5`
(Feb 2), `wk70` (Feb 8), `ndx_recon` (Dec 11). Events row: "the low so far"; Crypto-shock row states press attribution, causation unproven.
**Bug fixed (`verdictAction`):** outside a band the verdict named the next band below by price alone, so with probe and
core bought a bounce to $51K / $58K read "next buy zone starts at $50,000 / $57,000" — tranches already bought. It now skips
fired bands (→ $44K). Two tests, failing against HEAD b321111 before the fix; the older verdict tests now reset
`BAND_FIRED` to nothing-fired first. Consts `BAND_FIRED`, `CYCLE_LOW`, `CBP_LAST` (−0.0823, Dec 6, from Sep 5). `test_page.js`: three
tests on the shipped fallback (fail against HEAD), gate tests now reset `BAND_FIRED` first, `CBP_LAST` run 86 → 93.
**Not re-read:** `bs` static rows (hash, LTH, reserves), Strategy/Geopolitics/Recession/Trade/Rates/Liquidity tails, Deribit
Dec 25 OI (only a pre-crash Dec 1 figure: max pain $70K), headless render.

**Checked:** `node scripts/test_page.js` 38 passed; parity 136/136, `EVENTS` 95 all with text, `ev` ids equal; staleness
sweep for 55,130 / 56.5% / "fifteen" → 0 hits; 58,625 / 57,800 / 60,013 hits are all dated; README and og-card carry none.

---

## 2026-12-05 (interim check) — Crash to $40.8K on "AI/quantum encryption" fears: no break evidenced, the tape was leverage; Dec 6 weekly close would fire all three bands

Owner asked to update the data, assess cryptographic/quantum risk to Bitcoin, find what the market panicked about, and deliver a
visual artifact with conclusions and recommendations. **Interim check, not a research pass:** `an_asof`/`ev_asof` unchanged. **No
band, allocation, weight, threshold, trigger leg, `st`, `TRIG_ST` or `CBP_LAST` changed; no new probability.** Reads Dec 5
~14:45–14:50 UTC. Two sonnet subagents (crash press; quantum literature). `scripts/build_data.py` run locally: BGeometrics still
ends Nov 28 (`stale: ['onchain']`), output differed only in `updated`, so reverted, not committed. Artifact (owner-private):
https://claude.ai/artifact/4UgeziTZPZv8n7rhpcp1ja

**Tape (Binance):** Dec 2 close 58,935 → Dec 3 L 50,855 / C 52,853 → Dec 4 L 42,000 / C 45,500 → **Dec 5 L 40,832.87** (13:00 UTC),
~43.2K at the read: −27% vs the Dec 2 close, −66% vs the 126,199.63 ATH. New cycle low (was 55,130, Nov 21). Est. MVRV ~0.82 and
STH-MVRV ~0.63 against the Nov 28 Realized Price 52,941 and STH basis 68,735 — estimates, on-chain stale. 200W MA ~68.4K (weekly
closes), Mayer 0.61. Binance OI $6.26B → $5.30B in one day; funding last −0.0022%. USDC/USDT 1.001. F&G 6 (Dec 4), 9 (Dec 5).
Press: lows $41.5–41.9K elsewhere; liquidations $3.6–4.1B/24h, >$7B in two days, ~85% longs; futures net selling $8.3B vs $349M
spot (CoinGlass via Investing.com); DVOL 95.6 (CoinDesk). ETF (Farside via press): Dec 3 −715.6, Dec 4 −535.7; `etf.d20` −6.71.

**Narrative vs timing.** Press attribution (AP, Bloomberg, CoinDesk): Dec 2 NSA/ONCD/CISA post-quantum statement citing AI-lab
discoveries ("do not present an immediate and widespread threat"; no Bitcoin mention), Standard Chartered $100K → $60K target,
then a Dec 4 19:54 UTC X post claiming an OpenAI "P=BQP" result, denied 22:52 and ~23:32 UTC ("we do not have this result").
Candles do not support the rumour as the main cause: the 18:00 UTC leg preceded it, the deepest leg overlapped the denials, the
low came ~13h after them. Recorded as trigger narrative + leverage mechanics; causation unproven, as several outlets say. Other
amplifiers (press): MSTR −15.5% Dec 3, under $70; Metaplanet may sell up to 15%; Nasdaq −2% / Nvidia −8% Dec 4. Nothing found
Dec 1–5 on a hack, exchange failure, stablecoin depeg or Bitcoin Core/libsecp256k1 bug.

**Quantum (literature, not a market signal).** Google et al., arXiv 2603.28846 (Mar 2026): secp256k1 ECDLP ≤1,200 logical
qubits / ≤90M Toffoli, or <500k physical qubits running minutes. IonQ (Sep 8, vendor PR): 19,397 physical, 25.7 days. Best
declared machine: Quantinuum Helios 48 logical / 98 physical (S-1, Dec 4, self-reported). GRI survey (Mar 2026): CRQC 28–49% in
10y, 51–70% in 15y. NIST IR 8547 draft: ECC deprecated after 2030, disallowed after 2035. Exposed supply 6.0–7.2M BTC by
definition/date (Project Eleven Feb 2026: reuse 4.99M, P2PK 1.72M, Taproot 0.20M). BIP-360 (P2MR) draft since Feb 2026; dev
proposals promised by end of Jan 2027; no soft fork activating. Left out as snippet-only: investor-sale anecdotes, an executive
order, a final NIST IR 8547, the Binance hack size. Correction made in the owner reply: "P=BQP would hit RSA, not ECDSA" (one
outlet) is wrong — Shor covers ECDLP too; not printed.

**Gates.** Last weekly close 60,013 (Nov 29). Per the Nov 21 rules (first completed weekly close under each band top, latched),
a Dec 6 close near the read fires probe ($57K), core ($50K) and capitulation ($44K) together = 100% of `LAD_ALLOC`; capitulation
is actionable since the Oct 29 catalyst. Read Mon Dec 7. Flagged to the owner, not decided: `LAD_ALLOC` reserve is 0%, and prior
cycle depths (−78/−84/−85%) would sit at ~$19–28K, under every band. Trigger: leg 3 `etf.d20` −6.71 vs +1.5 bar — no.

**Registered calls:** Dec 14 short-term call (< $57K 31% on the Dec 13 weekly close) — downside branch under way; $55,130 broke
Dec 3. Scored Dec 14, not now.

---

## 2026-12-02 (interim check) — Nothing fired; ETF outflows ten sessions in a row; 10y Treasury above 5%; ANT +34% off its Nov 25 low while BTC −1.3%; Anthropic lock-up Dec 15 added to the calendar

Owner asked to update the data, search the news, analyse, recommend, give our forecast, and say how BTC is behaving against the
Anthropic IPO. **Interim check, not a research pass:** `an_asof` stays Dec 1, `ev_asof` stays Nov 10. **No band, allocation,
weight, threshold, trigger leg, `st`, `TRIG_ST` or `CBP_LAST` changed; no new probability.** Reads Dec 2, ~23:25–23:45 UTC
(Dec 2 candle still open). One sonnet subagent (press). `data.json` = the Dec 2 19:09 build (on-chain series end Nov 25, STH
cost basis Dec 1; `etf.d` Dec 1). Disclosure as before: the assistant is built by Anthropic; the ANT rows rest on Yahoo and press.
**Not re-read:** hash ribbons (beyond mempool's retarget estimate), LTH, SSR, crypto-shock wallets, Deribit expiry odds, Strategy
KPI (strategy.com API returned Access Denied); headless render not run (denied by the session's permission classifier).

**Tape (Binance closes):** Dec 1 **59,696.32** (H 61,500, L 59,266.66); Dec 2 ~59.0K at the read (L 58,800). Cycle low $55,130
(Nov 21) unchanged. Premium raw at the read −0.13% (Coinbase 58,953 vs Binance 59,031); USDT 0.99876 (Kraken). Funding Binance
USDT-M last +0.0078 / 7d +0.0061 (0 negative of 21); OI 105.5K BTC. DVOL 49.7–51.2. Retarget est. −6.14% at 38.5% of the epoch.
**Gates:** probe not testable until the Dec 6 weekly close (read Mon Dec 7); trigger 0 of 3 on the live legs (leg 3 `etf.d20` −6.12).

**ETF (Farside via `parse_farside`):** Nov 30 **−423.5**, Dec 1 **−314.4** — **ten outflow sessions in a row** since Nov 17
(−4,178.9). Press totals for November: −$6.2B (SoSoValue, The Block), −$5.78B (Farside Nov 2–27).

**Macro:** 10y (Yahoo `^TNX`) Nov 30 4.92 → **Dec 1 5.05 → Dec 2 5.08**; Treasury's CSV did not answer, press split (5.05% vs
4.93%) settled by Yahoo, not by Treasury. DXY 104.39 → 104.72 → 104.84. NDX 27,523.77 (Dec 1) / 27,367.55 (Dec 2); S&P 7,404.20 /
7,401.26; VIX 19.26 / 18.38. ISM manufacturing 55.4; JOLTS 7.739M (press). Dec 9 hike priced 94–99.6% (press, FedWatch via The
Block). WTI +4.9% to $86.41 on Hormuz mine strikes (press). BoJ Dec 18 hike odds 62–94% across trackers (press).

**Strategy:** no filing after the Nov 30 8-K. Press "sold $431.8M YTD" = the Jun–Aug sales already logged, not a new one.
JPMorgan's "0.88 on Nov 25" is a different mNAV form from the EV-net-of-cash measure in §3 — not mixed.

**Anthropic vs BTC (descriptive; the IPO-drain test closed "not evidenced" Dec 1 and is not reopened).** ANT closes (Yahoo,
regularMarketTime 21:00 UTC confirms Dec 2): Nov 25 82.79 (low close), Nov 27 91.88, Nov 30 106.45, Dec 1 110.76, **Dec 2 111.78**
= +34.7% vs the $83 offer. On Dec 1 closes: from Nov 19 ANT +14.0%, NDX +3.8%, BTC −3.7% (61,986.73 → 59,696.32); from Nov 25
ANT +33.8%, NDX +5.7%, BTC −1.3%. BTC −25.5% under the SpaceX-analog S-1 base ($80,151), deeper than that analog's −21.5/−24%.
One analyst (ViaBTC, The Block Dec 1): "retail money has been crowding into Nvidia and Anthropic" — anecdote, no data. Supply
ahead: SpaceX lock-up Dec 8 (up to 797.6M shares, press), **Anthropic first lock-up Dec 15, ~303M insider shares (Yahoo Nov 30;
prospectus not read)** — added to `EVENTS` as `ant_lock`, `s:'s'`, text in EN/PT/ES. Nasdaq-100 entry Dec 21 still not announced.

**Polymarket (Gamma, ~23:30 UTC Dec 2, by year-end):** ↓$55K 55.5 (56.5 Dec 1), ↓$50K 26.45 (27.0), ↓$45K 10.55, ↓$40K 5.3,
↓$35K 3.25; ↑$90K 1.45.

**Registered calls, not re-scored:** Dec 14 short-term call (< $57K 31%, $57–64K 45%, > $64K 24% on the Dec 13 weekly close)
— spot inside the middle bucket; Nov 12 forecast scored Dec 16.

**Checked:** `node scripts/test_page.js` 33 passed; parity 136/136, `EVENTS` 89 all with text, `ev` ids equal across languages.

## 2026-12-01 (owner decisions) — mNAV criterion defined and met (two weekly closes under 1, EV net of cash); IPO-drain test closed "not evidenced" on Nov 10–19; card stat removed

Owner: decide 1 and 2 "by whatever is more assertive for the analysis, on the numbers"; 3 remove. The two rulings below are
the assistant's, delegated. **No band, gate, allocation, weight, trigger leg or `st` changed.**

**1. §3 "mNAV holding below 1" = strategy.com's EV mNAV (net of USD assets) under 1 at two consecutive last-session-of-week
closes.** Reconstructed Apr–Nov 2026 from XBRL anchors (debt, preferred carrying value, cash, BTC at Mar 31 / Jun 30 / Sep 30;
weighted basic shares at mid-quarter) and the Nov 30 KPI, linear between them, MSTR close, BTC at the close hour. Checks: Jun 26 = 0.994 (press: 0.99 late June),
Nov 10 = 1.063 (logged then: 1.08–1.09, so ±0.03), Nov 30 = 0.978 (KPI 0.98).

| Form | Sessions under 1 since Apr | Use |
|---|---|---|
| Basic (market cap / BTC) | ~0.68 in Aug already (log) | always on |
| EV gross of cash | 0 (low 1.03 in June) | never fires |
| **EV net of cash** | Jun 26 (1 session, 0.994); **Nov 19–30 (7 sessions, low 0.941)** | separates |

Any persistence rule of 2–7 sessions fires now and not in June; two weekly closes is the one aligned with the report's other
gates. **Met: Nov 20 (0.967) and Nov 27 (0.973)**, both estimated and within the ±0.03 check on Nov 20; the Nov 30 KPI confirms
the level. Defined after seeing the data: stated, not hidden. **What it does not say:** mNAV does not time sales — of the
2026 sales, Jun 29 followed a one-day 0.994, while late Jul and Aug 10 came at 1.04–1.06. *Correction:* the Dec 1 chat reply
told the owner both earlier dips under 1 (late June, August) came with sales; on this measure August had no dip.
**Effect:** §3 actions done (Strategy row says escalation met); the capitulation gate was already open (Oct 29) and the
counter-scenario number is voided, so no capital effect. No forced sale in sight: USD assets $4.53B / $1.378B a year of
dividends = 39 months (30 net of the $1.05B debt due within a year of Sep 30). Polymarket margin call in 2026: 3.3%.

**2. IPO-drain test: NOT EVIDENCED.** Window = **Nov 10–19**: the Oct 29 text ends it on the listing day and says it moves with
it. Leg 1 −$1,985.1M ✓. Leg 2 12.77 points ✓. Leg 3 **fails**: the 2-year rose **+17bp on Nov 10, the largest daily move of the
227 Treasury sessions of 2026** (1 of 227 in absolute terms; +13bp more by the next session, Nov 12) — a hike surprise at a
scheduled release on any numeric reading. On Nov 10–25 leg 3 fails too (Nov 21 liquidations), so **the verdict does not depend
on the window.** Context, not scored: gaps ≥ 12.8 in 3.5% of the 8-session windows of two years; beta-adjusted (0.92) −13.2
points, z −1.9; only 1.5 of the 12.8 points came on CPI day. So BTC's lag is real and unusual; the test says it cannot be
pinned on the IPO, not that the IPO had no effect. Consequence as pre-registered: IPO dates are context (`ant_leg2`, `ndx_ant`
say so). Disclosure: the assistant is built by Anthropic and this verdict is the favourable one; it rests on Treasury data.

**3. `og-card.html`:** "95% at 2022 low · 0% now" removed with its CSS; card regenerated (week 60.1, −52.2%) and `og.png`
re-screenshot with Chrome (clean, not tiled). **Bug found and fixed:** past week ~59 the `now` label ran off the SVG and lost its
% sign; `place_now_label` now clamps to `SVG_W`. Test `test_label_stays_inside_the_canvas` fails on the old code (1124.8 > 1112).

## 2026-12-01 — Research pass + the Nov 30 adjudication: 0 of 3, fifteenth miss; probe not fired (Nov 29 weekly close $60,013); the cycle window closed; Strategy mNAV under 1; hash ribbons Down seven days; first short-term call registered

Owner asked to update, search for new price drivers, redo the analysis and recommend, now **including the short term**.
**Research pass** (`an_asof`, `mac_h` → Dec 1; `ev_asof` left at Nov 10: the 2027 rows were not re-read) **and the fifteenth
adjudication (run ~26 h late). No band, allocation, weight, threshold, trigger leg or `st` changed.** Reads Dec 1,
02:29–02:50 UTC (Nov 30 evening in Brazil). Three sonnet subagents (macro, crypto, Strategy/Nov 30); press marked.
Disclosure as before: the assistant is built by Anthropic.

**Adjudication, Nov 30: 0 of 3, nothing deployed.** Leg 1 Nov 23–29 weekly close **$60,013.02** — miss. Leg 2 Nov 29 close
**−0.1237% raw / −0.0157% adjusted** (Coinbase 59,938.80, Binance 60,013.02, USDT 0.99892) — miss; weekly-mean raw −0.124%
miss, any-positive-raw 0 of 7 miss, adjusted-Sunday miss. Leg 3 `etf.d20` **−6.42** (Nov 29 19:06 build, `etf.d` Nov 27) — miss.
**Probe gate: not fired** ($60,013.02 > $57,000). Next gate print: Dec 6 24:00 UTC, read Mon Dec 7. `CBP_LAST` → {−0.1237,
Nov 29}, run 86 (test updated). 87 negative raw closes Sep 5–Nov 30 (Nov 30 −0.1229 raw / +0.0031 adjusted).

**Tape (Binance closes):** Nov 26 60,577.18 · 27 59,923.10 · 28 59,373.34 · 29 60,013.02 · 30 **59,612.76** (low 57,873.00);
~60.3K at the read. Eight lower weekly closes in a row. Cycle low $55,130 (Nov 21), lowest close 58,624.71 (Jun 30)
unchanged. 200W 68,357. Daily RSI-14 28.0 (Nov 30), weekly ~35, ATR-14 $3,091, 20d realized vol 44%.

**Window:** week 60 ended Nov 30. The $55,130 low fell in week 58.7, inside the 52–59 range; the plan bought nothing in it
(no weekly close < $57K). `cvt_sum` reworded. From here: price-only to week 70 (Feb 8, 2027), as decided Nov 21.

**On-chain:** provider series end Nov 23 (STH cost basis Nov 29, 71,833); valuation rows are Nov 23 readings.
**ETF (Farside via `parse_farside`):** Nov 27 **−389.0**; eight outflows in a row since Nov 17 (−3,441.0); Nov 5–27 15 of 16
(−5,340.5); November through Nov 27 −5,780.1. Nov 30 not posted. **Premium/USDT:** discount persists.
**Hash ribbons:** Down Nov 24–30; Nov 30 sma30 993.27 vs sma60 1,017.03 (×10⁶) = −2.34%, widening. Retarget Nov 27 landed
+7.61%; next est. −8.6% ~Dec 12 13:40 UTC at 25.3% of the epoch (estimate). Row stays PARTIAL.
**LTH:** 16,005,973 (Nov 30), lowest since Apr 26; 30d −302,730. **SSR** (BGeometrics): 4.95 (Nov 30). **Stablecoins**
(DefiLlama, USD-pegged): ~$280B vs ~$292B early Nov; USDT $173.1B vs $179.6B a month ago.
**Funding (last / 7d, %/8h):** Binance USDT-M +0.0091 / +0.0060 (0 negative of 21), COIN-M +0.0042 / +0.0048 (1), Bybit linear
+0.0027 / +0.0030 (3), inverse +0.0052 / +0.0046 (3), OKX USDT −0.0014 / +0.0040 (2), USD +0.0028 / +0.0049 (2). Context only.
**OI (Binance, 1h):** 99.3K → 107.2K BTC Nov 30 14:00–23:00 UTC through the $57.9K low and the bounce (+8%), above the 101,152 of Nov 13; account long/short 2.77 → 3.39 in 8 days.
Stablecoin supply fell ~$300B (Oct 23) → ~$280B, so the low SSR comes from price.
**Deposit address / large wallets:** 204 txs, balance 0; 94,643.49 and 69,370.18 — unchanged. **19 wallets walked (30
addresses): 18,270.20 BTC, none spent.**

**Strategy (8-K Nov 30, read by the subagent):** +1,195 BTC at $59,842, no sale; 852,500 BTC at $75,424; USD reserve $3.71B;
STRC −2.32M shares for $227.1M. **mNAV 0.9798** (strategy.com KPI API, read directly; EV nets USD assets). Path at the close,
*estimated* with the Nov 30 share count, debt, preferred and cash held constant: 1.025 (Nov 17), **0.998 (Nov 18)**, 0.961 (Nov 20),
0.937 (Nov 24), 0.978 (Nov 30) — eight closes under 1, but the reconstruction reads 1.057 for Nov 10 against the 1.08–1.09 logged
then, a gap wider than the Nov 18 margin: the page says "since about Nov 19". The 0.98 is the Nov 30 close reading. Gross of cash it is 1.03–1.08, never under 1. §3 lists "mNAV holding
below 1" as an escalation and defines neither the form nor "holding": **left to the owner.** No sale seen (press: ~3,588 BTC
Jun 29–Jul 5, 1,638 and 1,690 in Jul–Aug; none found Sep–Nov). No capital effect either way: the capitulation gate has been
open since Oct 29 and its band is price-only. The Polymarket "sells Dec 1–7" ~50% is an empty book (bid 4 / ask 95): not used.

**Polymarket (Gamma, 02:29 UTC Dec 1):** ↓$55K **56.5**, ↓$50K **27.0**, ↓$45K 10.4, ↓$40K 6.0, ↓$35K 3.6; ↑$90K 2.5. Dec 9: +25bp
95.3, +50bp 2.4, hold 2.3. Jan: +25bp 53.5, hold 42.5. BoJ Dec 18 +25bp 95.5 (press 75–86). Shutdown by Dec 12 25.5.
**Macro:** Treasury 10y / 2y Nov 25 4.85 / 4.61, Nov 27 4.94 / 4.69, Nov 30 4.93 / 4.74; real 10y 2.78 (Treasury). DXY ~104.4.
NDX 27,065.43, S&P 7,344.73, VIX 21.96 (Yahoo). **BTC decoupled down:** from Nov 25, NDX +3.9%, BTC −1.4%. Brent: Yahoo
`BZ=F` 95.66 → 88.51 is the contract roll (now the March contract); February 90.64 (Nov 25) → 91.07. Chicago PMI 57.4 vs 54.2.
OPEC+ rolled quotas through Q1 2027 (press). Buybacks $12.0B Nov 4–19 (fiscaldata). Quantum/AI scare of Nov 28–29: no source
found. Section 301: no retaliation found. ANT 106.45 (Yahoo), cause not found.

**Short-term call (horizon Dec 14; registered, no plan rule created).** Read: **no directional edge; range with downside
skew; hold cash, no leverage, no buy inside $58–62K.**
- Base rates (Binance 2017–): daily RSI ≤ 32 with price ≥ 45% under the ATH, n = 33: +14d median +1.2%, up 58% — against 61%
  for all such days, i.e. nothing. ~10 days after a 120-day low, 5–13% above it, same drawdown filter, n = 11: +7d up 27%, +14d median
  +1.2%, **the low broke within 30 days in 6 of 11.** Small n, overlapping regimes, thresholds chosen after seeing today's setup.
- Deribit implied (risk-neutral, digital ignoring the skew slope): Dec 4 close < 57K 17%, > 64K 10%; Dec 11 < 57K 30%, 57–64K
  47%, > 64K 23%; 1 sd 55.2–65.9K; Dec 25 < 55K 27%, > 70K 9%. 25Δ calls 7–8 vol under puts. DVOL 52.
- Levels: support 57.3–57.9K (Nov 25, Nov 30 lows), then 55.1K, then 50–52K; resistance 62.2K (Nov 27 high), 64.6K (Nov 23 high),
  STH basis / 200W 68–72K. Dec 4 $58K put is the largest open position of that expiry (6.9K BTC).
- Calendar: Dec 1 ISM + JOLTS, Dec 4 payrolls, Dec 6 weekly close, Dec 8 SpaceX lock-up, Dec 9 FOMC, Dec 10 CPI, Dec 11 CR.
- **Scored Dec 14** on the Dec 13 weekly close: stated **< $57K 31%, $57–64K 45%, > $64K 24%** (interpolated from the Dec 11
  and 18 option expiries: the market's numbers, no edge claimed). Also record whether $55,130 broke by Dec 13. Prior short-term call: Nov 12, "miss, deeper".

**Checked:** `node scripts/test_page.js` 33 passed; parity 136/136, `EVENTS` 88 all with text, `ev` ids equal; digit tokens
EN = PT = ES on edited keys; render (headless Chrome, en/pt-BR/es, 0 console lines each): **Too early · 1 of 4 · 2 of 15 · 5
partial**, "Not buying yet. The next buy zone starts at $57,000, 6% below today", trigger 0 of 3, $60,343; staleness sweep clean.

**Owner, open:** what "mNAV holding below 1" means (§3); IPO-drain verdict (window; leg 3). **Not done:** 2027 `EVENTS` rows,
Nasdaq's ANT notice, Binance proof ratios, SpaceX prospectus, `og-card.html`.

## 2026-11-26 (interim check) — Nothing fired; ETF outflows seven sessions in a row (−$5.0B Nov 5–25); hash ribbons Down a second day; USTR proposed Section 301 tariffs on 14 economies; ANT Nasdaq-100 entry reported for Dec 21, not Dec 10; IPO-drain leg 2 on Nov 10–25 = 13.1

Owner asked to search news and the calendar, update data, review the analysis and give the recommendation and agenda.
**Interim check, not a research pass:** `an_asof` stays Nov 18 and `ev_asof` stays Nov 10 — Recession, Liquidity,
`resv`/SSR, Crypto-shock wallets, Strategy mNAV and the 2027 `EVENTS` rows were not re-read. **No band, allocation,
weight, threshold, trigger leg, `st`, `TRIG_ST` or `CBP_LAST` changed.** Reads Nov 26, ~12:50–13:30 UTC (US
Thanksgiving; the Nov 26 candle in progress). One sonnet subagent (press + calendar; BLS, BEA, Fed, ECB, USTR pages read
at the publisher). `data.json` not rebuilt: the 06:10 UTC Action already carries the Nov 25 ETF session. Disclosure as
before: the assistant is built by Anthropic; the ANT rows rest on Yahoo and press.

**Tape (Binance BTCUSDT):** Nov 25 close **60,458.01** (low 57,300.38); Nov 26 ~60.9K at the read (low 60,377.37). Cycle
low $55,130.00 (Nov 21) and lowest close 58,624.71 (Jun 30) unchanged. Week 59. Render: **Too early · 1 of 4 families ·
2 of 15 active · 6 partial** (5 partial on Nov 25: the flip is **Puell** 0.8906 on the Nov 19 build, under its 0.9 bar —
the §5 noise row, not information). On-chain series end Nov 19 (STH cost basis Nov 25, 72,125.11) — valuation rows are
Nov 19 readings.

**Premium (raw close, Coinbase BTC-USD vs Binance BTCUSDT):** Nov 25 **−0.1232%** (adjusted +0.0098%, USDT 0.99867).
**82 negative raw closes, Sep 5–Nov 25.** Not an adjudicated Sunday: `CBP_LAST` stays Nov 22.

**ETF (Farside via `parse_farside`):** Nov 25 **−453.0**. Seven outflow sessions Nov 17–25 = −3,052.0; Nov 5–25: 14
outflows of 15, **−4,951.5**; November through Nov 25 −5,391.1 (18 sessions). `etf.d20` **−6.02** (Oct 29–Nov 25).
US markets shut Nov 26, half-day Nov 27.

**Hash Ribbons (BGeometrics):** Down **Nov 24 and Nov 25** — Nov 25 sma30 1,012.92 vs sma60 1,021.60 (×10⁶), −0.85%.
Two prints; the Aug 31 whipsaw lasted one. Row stays PARTIAL (§2b: the buy signal is the cross back up after
capitulation, and the Down run is its precondition, not the signal). mempool.space: retarget est. **+8.89%**, 95.8%
through, ~Nov 27 01:45 UTC — blocks fast, no miner capitulation in difficulty. LTH: no print after Nov 24 (16,069,543).

**Funding (%/8h, last / 7-day):** Binance USDT-M +0.0085 / +0.0030 (3 negative of 21); COIN-M +0.0100 / +0.0030; Bybit
linear +0.0099 / +0.0016, inverse +0.0100 / +0.0038; OKX USDT +0.0067 / +0.0017, USD +0.0100 / +0.0051. Neutral; context
only (§5).

**Polymarket (Gamma, direct, ~13:00 UTC Nov 26, open contracts, by year-end):** ↓$55K **48.5** (52.5 Nov 25), ↓$50K
**26.05** (32.15), ↓$45K 13.75 (12.4), ↓$40K 8.8, ↓$35K 5.35; ↑$90K 3.15, ↑$95K 1.55.

**Macro (press unless noted):** Nov 25 — Q3 GDP second estimate 4.3% (prior 3.4%; consensus unclear between outlets),
initial claims 189K vs 200K, durable goods +0.2% vs +0.6%; 10y 4.868%. Dec 9 FOMC: +25bp 93–98% across CME/Kalshi
press quotes, none with a URL'd split — **`mac` Fed row left on the Nov 24 sentence.** Waller (Nov 18) argued for 50bp
absent a January signal. NDX (Yahoo) Nov 25 26,046.90; Nasdaq Composite −4.6% intraday, −0.62% close. Brent: Yahoo
`BZ=F` 94.61 (Nov 25) vs Investing.com 90.91 settle — unreconciled, no Nov 25 figure written; $91.26 at the Nov 26 read.
Hormuz: three vessels struck Nov 23 (UKMTO via CNBC/Investing.com). **USTR (ustr.gov, Nov 25):** Section 301
determinations + *proposed* tariffs on 14 economies (EU/Japan/Korea/Switzerland/Taiwan ≤15%, China ≤20%, India ≤25%,
Vietnam ≤35%, five ASEAN ≤18%, Singapore ≤20%); comments Jan 5, hearing Jan 25, no effective date. This settles the
Nov 25 entry's uncorroborated "tariff proposal on 14 partners". Shutdown: CR lapses Dec 11 23:59 ET; Kalshi 34.4% (about
a week old). BoJ Dec 18: OIS ~70–80% for a hike (press).

**Strategy:** no 8-K after Nov 23; mNAV not found. MSCI USA exit at the Nov 30 close (press); JPMorgan's $2.8B passive
estimate was computed on an earlier proposal; Strategy puts MSCI-linked holdings at ~13M shares, < one day's volume.

**Anthropic (Yahoo, ANT):** closes Nov 19 97.17, Nov 20 88.91, Nov 23 87.64, Nov 24 81.91, **Nov 25 82.79** (second
close under the $83 offer). **Nasdaq-100 entry:** Bloomberg (Nov 16, via stockanalysis.com) reports the **Dec 21 open**;
the report's derived row said the Dec 10 close (15 sessions). The 15-session count is right; the gap is presumably the
rule's interaction with the annual reconstitution (methodology not read). Row moved to Dec 21, `s:'s'`, text says Nasdaq
has not announced it.

**IPO-drain test, leg 2 on the Nov 10–25 window (closes now in):** NDX −6.67%, BTC −19.78% (same bases as the Nov 25
entry) → **13.1 ≥ 10 ✓**. Leg 3 on that window still fails on the Nov 21 liquidations ($2.5–2.7B > $1.5B). Verdict and
window still the owner's.

**Nov 12 forecast (scored Dec 16; not scored here):** its level leg is already outside the band — the lowest close since
Nov 12 is 58,951.51 (Nov 20) < 65,000, and L can only fall further → "miss, deeper" is already settled; scenario 2
fired (daily low 57,778.35 < 57,800.19 on Nov 20). Marker call: the first weekly close under $70K was **Nov 15**, not
Nov 22/29 → miss. Recorded here as a pointer; the Dec 16 entry scores it formally.

**Crypto shocks:** none found Nov 24–26 (no failure, depeg, exploit > $100M). Mt. Gox deadline moved to Oct 31, 2027
(press; `mtgox` row already 2027-10-31).

**Calendar re-checked at the publisher (subagent):** JOLTS Dec 1, payrolls Dec 4, CPI Dec 10, PPI Dec 15 (BLS
12_sched); trade balance Dec 8, PCE + GDP Dec 23 (BEA); FOMC Dec 8–9 (Fed); ECB Dec 17 (ECB; time kept 13:15 UTC — the
13:45 CET was a third-party calendar); S&P DJI quarterly rebalance effective Dec 21 (spglobal notice). Press only: BoE
Dec 17, BoJ Dec 18, Deribit Nov 27 / Dec 25, SpaceX unlock Dec 8, MSCI Nov 30.

**Edited (en/pt/es):** `mac` ETF / Trade / Geopolitics / Events / Stocks `r`; `bs` `hash`/`cbp` `r`; `trig[0..2].d`;
`cvp[3]` v + d; `hv_prob_v`; `ev.ndx_ant`; `EVENTS` `ndx_ant` → Dec 21 `s:'s'`, **+6 rows** (`retarget6`, `jolts_oct`,
`boe_dec`, `sp_reb`, `fomc_min3` (derived), `ustr301`). **Checked:** `node scripts/test_page.js` 33 passed; parity
136/136, `EVENTS` all with text, `ev` ids equal across languages; digit tokens EN = PT = ES on every edited key; render
(headless Chrome, en / pt-BR / es, 0 console lines each): **Too early · 1 of 4 · 2 of 15 active · 6 partial**, "Not
buying yet. The next buy zone starts at $57,000, 6% below today", trigger 0 of 3; staleness sweep (52.5, 32.2, 13 of
the 14, 4.5B, 81 in a row, 8.6%, first Down print, 81.91, Dec 10 close) — no current-reading hits left. **Not done:**
the research-pass rows listed above, `og-card.html`.

## 2026-11-25 (Nov 23 adjudication, run late + interim check) — 0 of 3, fourteenth miss; probe not fired (Nov 22 weekly close $61,271); hash ribbons crossed down; IPO-drain legs 1–2 met on either window, leg 3 and the window left to the owner

Owner asked to update, search the news, review the analysis and give the recommendation. **Adjudication of the Nov 23
window (run ~2.8 days late) + interim check, not a research pass:** `an_asof` stays Nov 18 — Liquidity, Recession,
Trade, `resv`/SSR, Crypto shock, the 19 wallets and the `EVENTS` dates were not re-read. **No band, allocation, weight,
threshold, trigger leg or `st` changed.** Reads Nov 25, ~19:25–19:45 UTC; the Nov 25 daily candle and the US session
were in progress. One sonnet subagent (press). Disclosure as before: the assistant is built by Anthropic; the IPO rows
rest on EDGAR, Yahoo and measured paths.

**Tape (Binance BTCUSDT daily closes):** Nov 21 60,215.77 (**low 55,130.00 at 06:00 UTC**, 1h candle — the cycle low;
the `CYCLE_LOW` seed had been typed 55,555.55 while the day was in progress, re-seeded), Nov 22 **61,271.08**, Nov 23
61,270.93, Nov 24 59,832.00; Nov 25 in progress, low 57,300.38, ~60.2K at the read. **Lowest close of the cycle still
Jun 30, 58,624.71** (Nov 20's 58,951.51 is above it). Week 59 after the ATH.

**Adjudication, Nov 23 (falsifier #6 / buy-now trigger): 0 of 3, not fired, nothing deployed.** Leg 1: Nov 16–22 weekly
close **$61,271.08** vs $70K — miss. Leg 2 (raw Sunday close, Coinbase BTC-USD vs Binance BTCUSDT): Nov 22 **−0.1764%**
raw / −0.0054% adjusted (USDT-USD 0.99829) — miss. Leg 3: Farside Oct 26–Nov 20, 20 sessions = **−$4,339.4M** vs
+$1.5B — miss. `CBP_LAST` → {−0.1764, Nov 22}; `cbpStreak` renders 79 (test updated: it pinned the shipped Nov 15 value).
Fourteenth Monday miss (Aug 24–Nov 23).

**Probe gate:** the Nov 16–22 weekly close ($61,271.08) is above $57,000 — **not fired**. Next gate print: the Nov 23–29
weekly close (Sunday Nov 29 24:00 UTC), read Monday Nov 30, with the Nov 30 adjudication.

**Premium run (raw closes):** Nov 21 −0.2155, Nov 22 −0.1764, Nov 23 −0.1321, Nov 24 −0.1523% (adjusted −0.0095 /
−0.0054 / −0.0111 / −0.0123; USDT 0.9979–0.9988). **81 negative raw closes, Sep 5–Nov 24.** Adjusted negative on all four.

**ETF (Farside via `parse_farside`, Action UA):** Nov 20 **−669.2** (largest since Jun 25, −691.7), Nov 23 −569.7, Nov 24
−231.4. Nov 5–24: 13 outflow sessions of 14, −$4,498.5M. `etf.d20` −5.43 (Oct 28–Nov 24, by hand −5,426.8). Press:
November ≈ −$4.9B, a record month (CoinDesk).

**Hash Ribbons (BGeometrics `hashribbons`, one request):** **Down on Nov 24** — sma30 1,015.37 vs sma60 1,020.82 (×10⁶),
−0.53%; Up Sep 1–Nov 23 (Nov 23 +0.17%). The state field is memoryless (Aug 31 one-day whipsaw), so one print is not a
cross that stands. **Row stays PARTIAL** (as after the Aug 31 whipsaw; §2b: no naive sma30/sma60 scoring); `TRIG_ST`, `trig_n` unchanged.
mempool.space: next retarget ~Nov 27 02:30 UTC est. **+8.6%** (previous −9.13%) — blocks are fast; no miner capitulation
in the difficulty data.

**LTH (BGeometrics `long-term-hodler-supply-btc`):** **16,069,543 (Nov 24)**, lowest since May 6 (peak 16,859,102 Jul 24, −789,559); 30d −284,710. Off. (First
written "new low" in the pushed commit and on the page; corrected the same day — the series was lower through May 6.)
Hash ribbons re-checked on review: the only Down prints since Aug 25 are Aug 25, Aug 31 and Nov 24.

**Funding (Binance USDT-M only):** last +0.0061 / 7d +0.0030 %/8h, 3 negative of 21. Other venues not read.

**On-chain:** provider series end Nov 18 except STH cost basis (Nov 24, 72,380.48). `stale:["onchain"]` is the build's
3-day tolerance, not a pipeline fault (Action log 45681765666, "complete but stale"). Valuation rows are Nov 18 readings.

**Polymarket (Gamma, direct, ~19:30 UTC Nov 25, open contracts, by year-end):** ↓$55K **52.5** (76.5 Nov 21), ↓$50K
**32.15** (49.4), ↓$45K 12.4 (21.0), ↓$40K 9.3, ↓$35K 5.65; ↑$90K 3.55, ↑$95K 1.95. The market moved down as price bounced
from $55.1K; no report number to compare (none published since Nov 21).

**Fed / macro:** BEA (read by the subagent, bea.gov, Nov 25): October PCE +0.3% m/m, **3.8% y/y**; core +0.3% m/m,
**3.3% y/y** (3.1% Sep); consensus headline 3.8%, core 3.2% (press). Dec 9: 25bp ~95–96%, rest 50bp (CME via a newsletter,
Nov 24; Polymarket/Kalshi 94%); post-PCE split not found. NDX (Yahoo, direct): Nov 19 26,517.05, Nov 20 25,028.98,
Nov 23 26,746.10, Nov 24 26,214.17, Nov 25 26,037.77 (intraday). 10y 4.90 / DXY 103.83 (Nov 24, press). Brent ~$91.40
Nov 24 (press; a vessel-attacks-near-Hormuz cause is single-newsletter and was not written to the page; nor was
Nvidia's CEO "reinstated", no source URL). Tariff proposal on 14 partners (crypto.news,
single source, not corroborated at USTR) — not written to the page.

**Strategy (8-K Nov 23, read by the subagent from EDGAR):** Nov 16–22 bought **457 BTC / $29.6M at $64,898**, holdings
**851,305** at $75,446 average, **no BTC sales**; sold 1,925,676 MSTR for $176.7M, of which $147.0M bought back STRC.
USD Reserve $3.73B. mNAV not measured. MSCI USA exit at the Nov 30 close unchanged.

**Anthropic (ANT, press):** Nov 23 close 87.64, **Nov 24 81.91**, first close under the $83 offer (intraday 75.61).

**IPO-drain test (pre-registered Oct 29) — legs computed, verdict left to the owner.** The Oct 29 text says the window
runs roadshow start → listing day and moves with the listing date; the listing was Nov 19, but every entry since Nov 10
wrote "closes Nov 25". Both readings:

| Window | Leg 1 ETF (≤ −$1.0B) | Leg 2 NDX % − BTC % (≥ 10) | Leg 3 (no comparable shock) |
|---|---|---|---|
| Nov 10–19 | −$1,985.1M ✓ | −4.98 − (−17.76) = **12.8** ✓ | turns on whether the Nov 10 CPI repricing (Dec any-hike 84 → ~100%, 50bp ~1 → ~15%) is "a hike surprise at a scheduled release" — logged as a candidate Nov 12. Liquidations Nov 13–14 ~$1.3B (< $1.5B) |
| Nov 10–25 | −$3,455.4M through Nov 24 ✓ | through Nov 24: −6.07 − (−20.61) = **14.5** ✓ (Nov 25 closes pending) | **fails**: Nov 21 liquidations $2.5–2.7B in 24h (CoinGlass via press) > $1.5B / 72h |

So: on Nov 10–25 → **not evidenced** (leg 3). On Nov 10–19 → evidenced unless the CPI counts. The result feeds nothing
(it only decides whether IPO dates are risk rows or context). Not decided here: window and CPI reading are the owner's,
the more so given the disclosure above.

**Press attribution, Nov 20–25 (not picked):** equity sell-off (NDX worst week since Mar 2020), stop cascades
(FxPro), ETF outflows, hot core PCE, MSCI/MSTR month-end selling (Wincent); 24/7 Wall St: "No single outside trigger has
been confirmed." Glassnode: 11.6M BTC underwater, supply in profit 8.5M (below the 8.6M at the Nov 2022 low). F&G 8–13.
Crypto shocks: Chainflip 122.86 BTC exploit (small); no depeg, no exploit > $100M found.

**Edited (en/pt/es):** `tg_last`, `fal[5]`, `hv_prob_v`, `cvp[3]` v + d, `trig[0..3].d`, `bs` `hash`/`lth`/`cbp` `r`,
`bs` `ma200w` tip (it said the cycle had closed "one week" below the 200W MA; on a weekly-close SMA the Aug 10–16 week
(62,900 vs 63,999) and the Nov 9–15 / Nov 16–22 weeks (vs 67,983 / 68,176) closed below it too — the tip no longer
enumerates: first Jun 22–28, below again since Nov 9–15), `mac` Fed / ETF / Geopolitics / Strategy / Events / Stocks `r`;
`CYCLE_LOW` 55,130.00, `CBP_LAST`. **Checked:** `node scripts/test_page.js` 33 passed; parity 136/136, `EVENTS` all with
text; digit tokens EN = PT = ES on edited keys (`hv_prob_v` same digits, word order); render (headless Chrome, en / pt-BR
/ es, 0 console lines each): **Too early · 1 of 4 families · 2 of 15 active (SOPR, 200-week) · 5 partial** at ~$60.15K;
"Not buying yet. The next buy zone starts at $57,000, 5% below today"; trigger 0 of 3; cycle low $55,130 Nov 21;
staleness sweep (76.5, 49.4, −0.137, 75 in a row, +1.74%, thirteen, 582, 239.9, 16,219,137, 850,849, ~96%) — no
current-reading hits left. **Not done:** research-pass rows above, mNAV, other funding venues, `og-card.html` (no stale
figure in it).

## 2026-11-21 (owner decisions, 2) — Numbers review adopted: core and capitulation gated on a weekly close; trigger unchanged; no capitulation release

Owner: "sim para tudo que mediu, pode seguir com suas recomendações". Recorded ~04:35 UTC Nov 21 (spot ~$55.7K; no
weekly close under $57K yet). **Adopted:** core buys at the first completed weekly close < $50K and capitulation < $44K
(latched; the probe's convention, applied to the two lower bands on the same weekly-vs-daily measurement); the core's
Puell < 0.5 and "premium turning up" dropped. Leg 2 raw Sunday, single deployment, leg 1 $70K: unchanged. **Capitulation
release: none** — no rule was recommended (the week-70 option was left to preference), so the status quo holds.
`tg_lead` now renders the unfilled probe + core share (`trigPct()`), so the "65%" goes to 45% by itself if the probe
fills. **Code:** `probeFired()` → `bandFired(i)`, `hv_probe_wait` → `hv_band_wait`, `trigPct()`; `lad[1].c`, `lad[2].c`,
`tg_lead` (en/pt/es). **Checked:** `node scripts/test_page.js` 30 passed (the new tests fail on the previous page:
"missing functions: bandFired, trigPct"); parity 135/135; render en/pt-BR/es, 0 console lines each — verdict "inside the
Probe zone, but it buys only after a weekly close below $57,000", trigger "(65% of the plan)", ladder rows reworded.

## 2026-11-21 (plan rules by the numbers) — Core gate opens on block timing, not valuation (Puell 0.5 ≈ $38K typical); no leg-2 form separates bear rallies from recoveries and raw is off under a USDT discount; time-staging does not change cost; no grounded capitulation release rule — recommendations, nothing changed

Owner asked to decide the open items on numbers and to say what can be simulated and on which data. **Analysis only:
no rule, band, allocation or text changed** — the decisions below are recommendations pending the owner's OK.
Reproduce: `python3 scripts/sim_plan_rules.py --cache DIR` (fetches into DIR, not the repo). Definitions fixed before
outcomes; published thresholds only; N = 2–4 cycles. Everything below is printed by the script (a first draft of this
entry, same commit day, carried a 28-calendar-day ETF window and an untested 8-week guard; corrected here).

**Data and what is testable.**

| Question | Data | N | Testable? |
|---|---|---|---|
| Core gate | CoinMetrics community (MVRV, market cap, issuance, price; 2010–), cross-checked vs the page's provider: NUPL, MVRV-Z, Realized Price identical to 3 decimals on six dates 2022–26; Puell within 0.03 | C0–C3 (4 bottoms) | yes, except "premium turning up" (2 bottoms) |
| Leg-2 form | Coinbase BTC-USD vs Binance BTCUSDT daily closes (2017–); USDT-USD Coinbase (2021–) / CoinMetrics (2017–; vs Coinbase sd 0.014%) — Bitfinex rejected (+0.06% mean, 0.61% max own premium) | C2, C3, C4 | leg 2 yes; the whole trigger only in C4 (ETF leg from 2024) |
| Staging | same | 11 fire episodes | yes |
| Capitulation release | measured post-low recoveries C1–C3; Polymarket rungs as scenario weights | 3 | regret table only — no shallow cycle exists to backtest |

**1. Core gate.** NUPL < 0 and MVRV-Z < 0 are one condition (price < Realized Price, $53,262 Nov 20) and hold
automatically inside $44–50K. Within an epoch Puell ≈ price / 365-day mean price (0.794 vs 0.779 on Nov 20), so
**Puell < 0.5 ≈ price < $37,994** today at the median ratio (0.99; $37,758 at ratio 1, as first printed), drifting to ~$34–35K over 8–13 weeks at flat price. But the
daily print moves with block count: Puell / (price/365d mean) since May 2025 has p5 0.83, p50 0.99, p95 1.14 (min 0.67,
max 1.36), so a **single-day Puell < 0.5 can print anywhere from ~$33K to ~$45K** (p95–p5), and higher on an extreme day.
It would open inside the core band only on slow-block noise — block timing, not valuation. History agrees: NUPL<0 & Puell<0.5 first held at drawdowns of
−86% (C0), −71% (C1), −75% (C2), −67% (C3), never inside −60…−65%; it opened 26–149 days before the low at +42…+90%
over it, while price-only entry at −60% came 107–313 days before at +70…+341%. (All four were −77% or deeper cycles.) "Premium turning up" (P1 7d-mean
adjusted > 0; P2 7d mean above its 28d mean and rising; P3 7d-mean raw > 0) held on 39–81% of the below-RP days before
the C2/C3 lows — no timing content (C3: opened the day NUPL went negative; C2: P1 a week later, +22% vs +51% over the
low); P2 is on 50% of the last 30 days now. **Recommendation:** core confirmation = a weekly close below $50K (same
convention as the probe), with price then under the Realized Price by construction; drop Puell < 0.5 and "premium
turning up" from the gate. As written, the 45% would buy at ~$38K or on a slow-block day. Weekly close vs first daily
close under the −55/−60/−65% levels in C1–C3: the weekly close came 0.2–13.3% below the level — by construction in
cycles that fell 77%+; it compares closes, not intraday touches, and says nothing about a shallow cycle.

**2. Leg 2.** Leg-1 analog: weekly close ≥ 1.21 × running low once the low is ≥ 50% under the ATH (C4 also with ETF
d20 ≥ +1.5B). False = a lower low printed later. Every form fires falsely in every cycle: C2 false/true F0 21/43, F1
raw Sunday 11/28, F2 adjusted Sunday 13/24, F4 adjusted weekly mean 12/30; C3 12/45, 12/36, 9/29, 9/43; C4 (true 0
so far; ETF = last 20 sessions, the arbiter) F0 14, F1 3 (Mar 15 – Apr 26, 2026, from $72.8K, before the trigger
existed), F2 4 (from **Aug 23, $77,734 — now a realized false positive**; matches §2b's adjusted-Sunday record), F4 6. All forms catch the true recoveries within a week (2018-12-23 $3,930; 2023-01-15
$20,872). Per cycle: ~2 false episodes before the true one. **The Nov 18 question — can raw fire at all under a USDT discount?** Sundays with Coinbase USDT-USD < 0.999
(2021–26): raw > 0 on **0 of 25**, adjusted on 44%; with USDT ≥ 0.999: raw 60%, adjusted 56%. So **raw = the trigger is
effectively off while the discount lasts** (USDT 0.998 now); **adjusted = on, with ~2 false episodes per true one.**
**Recommendation: keep raw Sunday (no change)** — no form discriminates, adjusted would have deployed at $77.7K, and
the probe/core ladder now covers the low-is-near path; the owner should know raw keeps the trigger dormant.

**3. Staging.** First fire of each F1 episode, lump vs four weekly quarters: −5.3…+22.6% (false), −3.3…+8.1%
(true); no systematic sign. The false-fire damage (to the final low: −61% C2 Feb 2018, −63% C3 Feb 2022, −23% C4
Mar 2026 so far) comes from the fire itself, which time-staging does not avoid. **Recommendation: keep single
deployment.**

**4. Capitulation release.** Post-low multiples: +4w ×1.04–1.25, +8w ×1.14–1.69, +13w ×1.25–1.57, +26w ×1.63–2.78,
+52w ×2.22–2.46. Value of the 35% tranche 52w after the low (×2.38 median; cash ×1.04), weights from Polymarket
touch-by-Dec-31 buckets: R0 status quo EV ×1.27 (cash in the 79% of weight above $45K); R1 merged into core ×1.60; **R2
cap band, else release at week 70: ×1.64–1.95** (week-70 price taken as +13w multiple, low ~week 58). **The table
prices idle cash, not safety:** each scenario low is treated as final, so any purchase beats cash. The missing case —
release, then a lower low — is not rare: running lows that later broke had stood **25w (C1, Apr 2014), 20w (C2, Jun
2018), 20w (C3, Jun 2022), 20w (C4, Jul 1 → Nov 20, 2026)** — from the day each low was set to the first trade under
it (corrected after code review the same day: the first count kept a record's first-touch date across small undercuts
and printed 40w for C2). An 8-week "low is old enough" guard would have failed
in every cycle, so it is dropped; no age guard is grounded. What history does say: the final low came before week 70 in
4 of 4 (weeks 23, 58, 52, 54) — R2 is a bet on the cycle clock, and it is a calendar buy (the Nov 21 post-week-60 rule
excludes calendar buys only *through* week 70). **No release rule is recommended on the numbers:** R2 (release at
the week-70 check, Feb 8, 2027) vs R0 (keep idle) is the owner's preference — R2 costs a purchase above a later low if
the clock fails (falsifier #3's world), R0 costs idle cash in the ~79% of market weight above $45K. Caveats: three
recoveries; weights are short-horizon touch odds, not fill odds.

**Surfaced, not decided:** leg 1's $70K was 1.21 × the old low ($67.5K at today's $55,801) — re-anchoring at each new
low moves the goalposts and the test above shows no level that separates rallies; keep $70K. `tg_lead` and §3 say
"65%": if the probe fills Monday, the trigger deploys the core only (45%).

## 2026-11-21 (owner decisions) — Probe gate pinned to a weekly close under $57K before any such close; post-week-60 rule; no replacement probability

Owner: "vamos seguir com as recomendações" — accepting the Nov 21 interim check's recommendation. **Recorded ~04:10 UTC
Nov 21:** no daily close under $57,000 yet (Nov 20 58,951.51; Nov 21 in progress, ~$55,957, low 55,801) and no weekly
close (the Nov 16–22 week closes Nov 22 24:00 UTC). So the gate is fixed before the print that tests it, as the Nov 10
marker was.

**Adopted:** (1) **probe** = first completed Binance weekly close < $57,000 (Sunday daily candle, Monday-open
convention), read Monday, 20% at market, latched; (2) **after week 60**: price-only to week 70 (Feb 8, 2027); (3)
**core/capitulation** untouched; (4) **no new counter-scenario number**.

**Why weekly (the recommendation's reasoning):** same convention as leg 1 and the downside marker; a daily close or an
intraday dip is one print in the noisiest part of a liquidation cascade (Nov 20–21: $1.5–1.9B liquidated, press); the
probe is the smallest tranche, so the cost of waiting up to a week is bounded. **Alternatives not taken:** (a) one daily
close < $57K — would likely have fired at tonight's close; (c) two consecutive daily closes — earliest Nov 22.
**Edge, stated not decided away:** a weekly close under $52K also fires the probe ("below $57K"); the core and
capitulation verdict lines remain price-only.

**Code:** `probeFired()` (first completed Sunday close since the ATH under `LAD_BANDS[0][1]`), `verdictAction` returns
`hv_probe_wait` inside the probe band until it fires; `lad[0].c` reworded (en/pt/es). **Tests** (`scripts/test_page.js`,
25 passed): band without a weekly close waits; an open Sunday candle does not fire; a completed weekly close at 56,500
fires; 57,000.5 does not — fails on the previous page ("missing functions: probeFired"). **Render** (headless Chrome,
en/pt-BR/es, 0 console lines each): "Price is inside the Probe zone, but it buys only after a weekly close below $57,000
(Sunday's close, checked Monday)." Parity 135/135.

## 2026-11-21 (interim check) — The Jul 1 low broke: daily low $57,778.35 on Nov 20, $56,584 on Nov 21 (in progress); "low already in" resolved NO and voided, no replacement number; probe band entered intraday, no completed close under $57K; price map's cycle low made live

Owner asked to update, review the analysis and give the recommendation. **Interim check, not a pass:** `an_asof` stays
Nov 18, `ev_asof` Nov 10; `CBP_LAST`, `tg_last`, `fal[5]` untouched (Nov 23 adjudication). **No band, allocation,
weight, threshold, trigger or `st` changed.** Reads Nov 21, ~03:45–04:10 UTC (Nov 21 00:45–01:10 in Brazil). The Nov 21
daily and the Nov 16–22 weekly candles are in progress; figures from them are marked. One sonnet subagent (press).
Disclosure as before: the assistant is built by Anthropic; the IPO rows rest on EDGAR and measured paths.

**Tape (Binance BTCUSDT daily):** Nov 19 close 61,986.73 (low 61,428.26); **Nov 20 close 58,951.51, low 57,778.35** —
$21.84 under the Jul 1 low of 57,800.19, on one completed candle. **The cycle's lowest close is unbroken:** Jun 30
58,624.71 (Binance, re-read from the ATH) is below Nov 20's 58,951.51 — the break so far is intraday.
Nov 21 in progress: low **56,584.07**, ~56.6–57.0K at the read (−55% from the ATH). Week 58.6 after the ATH (past bottoms:
weeks 52–59; window ends Nov 30). Press (CoinGlass via Coin Edition): $1.90B crypto liquidations in 24h, longs $1.73B,
BTC $735.8M; another outlet ~$1.49B. Binance OI 95,615 BTC (92,007 Nov 18).

**Resolution of the counter-scenario.** "Is the low already in at $57.8K?" resolved **NO** on Nov 20 — the same
criterion the Nov 12 forecast pre-registered for its scenario 2 (any daily low < 57,800.19). Voided as a fact
correction, not a re-score: `LOW_IN_PCT` → `null`, the verdict renders "No" (`hv_prob_no`, new key, en/pt/es) and
`hv_prob_v` states the resolution and the market rungs. **No replacement probability published:** a number for "is the
new low in" at a low still moving has no rule; that is the owner's call. **Nov 12 forecast:** scenario-2 condition met,
recorded only — not scored, not edited (Dec 16 / Jan 1).

**Probe band (`lad[0]`, $52–57K, 20%):** spot under $57,000 intraday on Nov 21; **zero completed daily closes under
$57K** (Nov 20 closed 58,951.51). `lad[0].c` gates the tranche on "a sustained close below $57K"; `verdictAction` is
price-only and now renders "Price is inside the Probe zone: this tranche buys now" whenever spot < $57,000 — gap (2) of
the Nov 18 plan review, now live. Not resolved here: "sustained" is not defined in a pass with price on the line. Next
discriminating prints: the Nov 21 daily close and the Nov 22 weekly close.

**Leg 2 inputs (Coinbase BTC-USD vs Binance BTCUSDT daily closes; USDT-USD close):** Nov 19 −0.1186% raw / −0.0026%
adjusted (USDT 0.99884); **Nov 20 −0.2316% raw / +0.0044% adjusted, USDT 0.99764** — the widest USDT discount in this
log's reads; the raw gap is the USDT discount again. Run: 77 negative raw closes, Sep 5–Nov 20. A first read of the
Nov 21 in-progress candle (−0.48% raw) mixed fetch times and is **discarded**; a simultaneous tick at 03:53 UTC read
−0.175% raw / −0.003% adjusted (tick, not a close).

**ETF (Farside via `parse_farside`):** Nov 18 **−306.5**, Nov 19 **−582.3** (IBIT −148.7 / −541.1, TFTC) — the largest
outflow since Oct 30 (−643.2). Nov 5–19: ten outflow sessions in eleven, −$3,028.2M. `etf.d20` −3.81 (`etf.d` Nov 19).
**Nov 23 window:** Oct 26–Nov 19 = −3,670.2 over 19 sessions → leg 3 needs ≈ **+$5.17B on Nov 20 alone** — a miss.
**IPO-drain test (running; scores Nov 25):** leg 1 Nov 10–19 = **−$1,985.1M** (bar ≤ −$1.0B); leg 2 Nov 9 → Nov 20
closes BTC −21.78% (75,368.41 → 58,951.51), NDX −10.31% (27,907.63 → 25,028.98, Yahoo via subagent) = **11.5 points**
(bar ≥ 10). Leg 3 on the Oct 29 wording at scoring. Confound now explicit: Nov 20 was a broad rout (below).

**Anthropic (P: EDGAR submissions JSON, read directly 04:00 UTC):** **424B4 0001628280-26-074944 accepted Nov 19 11:05:50
UTC**; FWP (pricing) 02:33, EFFECT 05:15. Text read by the subagent only: 980,000,000 shares (956,351,354 company,
23,648,646 holders), **$83.00**, Nasdaq "ANT". The page now says "priced". Trading (Yahoo via subagent): Nov 19 open
111.50, close **97.17** (+17.1%); Nov 20 close **88.91** (+7.1% vs $83). **SpaceX analog (day 0 = S-1 close 80,150.56):**
day 24 (Nov 19) −22.7%, **day 25 (Nov 20) −26.4%** — past SpaceX's full depth (lowest close −24.4% on day +18 after its
debut; intraday −25.5%), ~17 days earlier than the mapped ~Dec 7 (~$60.6K). Scenario overshot early; outcome written in
the `mac` events landed tail, `EVENTS` text not used for outcomes. Attribution still disputed in press (Strive's CEO:
investors sell BTC to fund IPOs; others: deleveraging, rates, tech) — no flow data found.

**Macro / equities (subagent; Yahoo chart API unless noted):** Nov 20 NDX 25,028.98 (−5.6%), S&P 6,910.39 (−3.7%),
Nasdaq-100 in a bear market intraday (CNBC); Nvidia 125.53 (−14.0%) after a Reuters report of an SEC look at its
accounting (press). 10y 5.066 / 5.052 / **4.912** (Nov 18/19/20); DXY ~103.9 flat. Fed: Waller (Nov 18, via Yahoo/CNBC)
"you have to go 50 in December" absent a clear January signal; Cook (Nov 20) policy "isn't restrictive enough"; Dec 25bp
89.6% (Coin Edition) vs "nearly 95%" (summary) — sources disagree. UMich final Nov 51.5; 1y expectations 3.7%. Flash
PMIs Nov 23.

**Strategy:** no 8-K since Nov 16 (EDGAR via subagent); MSTR 96.50 → 77.80 (Nov 17 → 20). Spot ~25% under its $75,452
average. No sale or dividend change found; **mNAV not measured** (last snapshot 1.08–1.09 on Nov 10 at MSTR $121.07 — a
§3 criterion is mNAV holding below 1, so re-read it Monday).

**Polymarket (Gamma, direct, ~03:50 UTC Nov 21, open contracts only, by year-end):** ↓$55K **76.5**, ↓$50K **49.4**, ↓$45K
21.0, ↓$40K 12.05, ↓$35K 7.85; ↑$90K 3.3. ↓$60K is no longer open, so the "no-new-low" formula has no inputs and is
**retired**, not recomputed; `cvp[3]` now leads with the $50K rung.

**Valuation rows (LIVE, not edited):** on-chain series still end Nov 13 (spot then ~$68K), except the STH cost basis
(Nov 19, 73,615): the page computes STH-MVRV as spot over it, ≈ **0.77** at ~$57K, and renders the row ACTIVE. Price
vs Realized Price (53,750, Nov 13): ~6% above; NUPL/MVRV-Z < 0 need roughly a move under ~$53.7K — co-located with the
core band's gate.

**Standing reads:** LTH **16,136,832 (Nov 20)**, new low, −82K since Nov 16 (BGeometrics, one request). Funding Binance
USDT-M last −0.0061 / 7d +0.0027 %/8h (5 negative of 21); other venues not read. Retarget ~Nov 27 00:40 UTC est. **+9.3%**
(mempool.space) — hashrate still rising, no miner capitulation. `3GPnJf…` 204 tx / 11,566.66 / balance 0 — unchanged;
`bc1qazcm…`, `bc1qa5wk…`, hash 30d/60d and the 19 wallets not read.

**Code (bug fix + regression test):** the price map drew `CYCLE_LOW` (typed 57,800.19, "Cycle low, Jul 1") after the low
broke. Now `cycleLow()` = lowest daily *low* since the ATH from `dailyK` (klines now carry `low`), seeded by
`CYCLE_LOW={p:57778.35,d:'2026-11-20'}` as the offline fallback; `pm_low` takes the date (`{0}`, `fD`). Test in
`scripts/test_page.js` (post-ATH low tracked, pre-ATH low ignored, fallback) — fails on the old page ("missing
functions: cycleLow"). Also removed the typed "deepest point so far is −54% (Jul 1)" from the drawdown tooltip (en/pt/es):
the row computes it live.

**Edited (en/pt/es):** `hv_prob_v`, `hv_prob_no` (new), `pm_low`, `cvp[3]` v + d, `ev` `anthropic` (title and text) /
`ant_leg2` ("Jul 1 low"), `mac` Fed / Rates / ETF / Events / Stocks `r`, `bs` `dd` tip. `MAINTENANCE.md`: §2 Verdict-lines row and §2b
marker note (`LOW_IN_PCT` may be `null`; `cycleLow()`), changelog row, footer, carry line. **Checked:** `node
scripts/test_page.js` 22 passed (and fails on the old page); parity 134/134, `EVENTS` all with text; digit tokens EN = PT =
ES on edited keys (hv_prob_v same digits, word order); render (headless Chrome, en/pt-BR/es; console counted on en only: 0 lines): Too early
· 1 of 4 families lit · 4 of 15 active (STH-MVRV, SOPR, 200-week, drawdown −55.1%) · 5 partial — spot-driven at
$56,729: the drawdown row flips at $56,833 (−55%) and the verdict line at $57,000; "Price is inside the
Probe zone: this tranche buys now"; trigger 0 of 3; $56,729; "Is the low already in at $57.8K? No"; price map "Cycle low,
Nov 21". **Not checked:** the verdict with spot just over $57,000 rendered (covered by `test_page.js` at 60,000 only).
**Not done:** `trig`/`bs cbp` premium text (Nov 18 figures, dated), Geopolitics, Liquidity, Recession, Trade, `resv`,
Strategy row, `og-card.html`.

## 2026-11-19 (interim check) — Anthropic priced above its range (press; no final prospectus yet); BTC's Nov 18 close is the low close of the analog's first leg; market no-new-low ~54 → ~43%; 50% not re-scored

Owner asked to pull and update, ~22 hours after the Nov 18 pass. **Interim check, not a pass:** `an_asof` stays Nov 18,
`ev_asof` Nov 10. **No threshold, band, weight, trigger, falsifier or `st` changed; `CBP_LAST`, `tg_last`, `fal[5]`,
`LOW_IN_PCT` untouched** (no adjudication is due before Nov 23; the marker is spent, so a lower close does not re-fire
it). Reads Nov 19, ~01:05–01:10 UTC (Nov 18 evening in Brazil): the Nov 19 daily candle and the Nov 16–22 weekly candle
are in progress and not used. One sonnet subagent (press); the assistant is built by Anthropic — the IPO rows rest on
EDGAR and measured paths. The pull brought two data builds only (`etf.d` Nov 17, on-chain Nov 11).

**Tape (Binance):** Nov 18 close **63,068.22** (low 62,062.97, above the Nov 15 low of 62,006.00) — the lowest daily close
since Aug 16 (62,900.00). −50.1% from the ATH; 9.1% above $57,800.19; the probe top ($57K) is 9.6% below the close.

**Anthropic (P: EDGAR submissions JSON, read directly 01:10 UTC Nov 19):** S-1MEF 0001628280-26-074904 accepted Nov 18
23:42:01 UTC; CERT (exchange) Nov 18 14:12 UTC; **no 424B4, no EFFECT.** The S-1MEF text was read by the subagent's fetch
tool only (not confirmed against the raw document; sec.gov refuses this session's direct requests, not worked around):
178,250,000 additional Class A shares including 23,250,000 under the underwriters' option, Rule 462(b), parent
registration declared effective Nov 18. **Press (CNBC, Nov 18): priced at $83, above the $70–78 range, ~980M shares,
$81.3B, first trade Nov 19 on Nasdaq as ANT.** The two agree arithmetically (825M + 155M = 980M; × $83 = $81.3B). **Timestamp gap:** the CNBC piece is stamped 10:15 AM EST and CoinDesk's entries run to 3:22 PM EST, all before the S-1MEF (6:42 PM EST), and CNBC's valuation sentence is conditional — so the page says "reported priced", not "priced", until a 424B4 is read. Other
press: ~$1.5T valuation, book ~7× (Reuters via snippets); CoinDesk's "nearly $100 billion" disagrees with $81.3B and
may include the $26B placement (unverified). No company pricing release found. Nothing about the debut is written — the
US session had not opened at the read.

**SpaceX analog — day 23 added (same convention as the Nov 18 table):** Anthropic Nov 18 **−21.3%** (63,068.22), the low
close of the leg so far (Nov 14 was −20.0%); SpaceX day 23 (Jun 12, debut) −18.0%, its leg low close −21.5% (day 17).
Intraday low of the leg unchanged at −22.6% (Nov 15). Anthropic's debut is day 24; SpaceX's was day 23. **The band
written Nov 14 for closes through Nov 18 ($62.9K–65.5K) held on all five closes** (64,150 / 65,351 / 64,883 / 64,947 /
63,068); its window is over and it is not extended. Second-leg scenario unchanged (~Dec 7, ~$60.6K close / ~$59.7K
intraday; N = 1) — it is anchored on the S-1 close, not on spot. Nov 12 forecast: not scored, not edited (Dec 16).

**Attribution of the Nov 18 fall (press, not picked):** CoinDesk headline "Bitcoin falls below $63,000 as Anthropic prices
IPO at $83" beside a sidebar "Blaming Anthropic's IPO for bitcoin's slide is 'easy to believe,' but flawed, analysts say"
(body not read); Motley Fool and CoinReporter name the Fed (Waller repeated a 50bp call, press), ETF outflows,
leverage unwind, weak AI stocks and stablecoin redemptions (Grayscale). Liquidations ~$377M, longs ~$269M (CryptoTimes
headline; CoinGlass via CoinReporter ~$150M BTC futures). Still no flow data tying crypto selling to IPO allocations.

**ETF (Farside, read with the Action's UA):** Nov 17 **−239.9** (IBIT −209.5); Nov 18 row posted without IBIT (−86.7
partial, not counted). `d20` −3,030.1 = Oct 21–Nov 17 by hand, equal to `etf.d20` −3.03. Nov 5–17: eight outflow
sessions in nine, −$2,139.4M net. **Nov 23 window:** Oct 26–Nov 17 = −2,781.4 over 17 sessions → leg 3 needs ≈
**+$4.28B over Nov 18–20**. **IPO-drain test (running, not scored; closes Nov 25):** leg 1 Nov 10–17 = **−$1,096.3M**,
past the ≤ −$1.0B bar with six sessions left; leg 2 BTC −16.32% from the Nov 9 close, **NDX Nov 18 close not obtained**
(Yahoo 429, FRED empty; the one press table found was unreliable) — not re-measured, last reading 10.6 points (Nov 17).

**Premium (Coinbase vs Binance daily closes, Coinbase USDT-USD):** Nov 16 −0.102 / Nov 17 −0.114 / Nov 18 **−0.137% raw**
(−0.003 / −0.006 / −0.001% adjusted; USDT 0.99864 on Nov 18). Run: **75** negative raw closes, Sep 5–Nov 18.

**Polymarket (Gamma, 01:05 UTC Nov 19, by year-end):** ↓$60K **71.5** (59.5 on Nov 18), ↓$55K 38.5 (29.5), ↓$50K 22.1
(19.65), ↓$45K 10.05 (7.7), ↓$40K 6.85 (6.45); ↑$90K 5.5. No-new-low ≈ 100 − (38.5 + 0.56 × 33.0) ≈ **~43%** (~54%).
The report's 50% is now 7 points above the market; **not re-scored** — an interim check does not move it, and the same
price fall that fired the marker is what the market is pricing.

**Fed (P: federalreserve.gov, minutes of Oct 27–28, page dated Nov 18, read directly):** "Some participants favored an
increase of 25 basis points in the target range at this meeting"; "A couple of participants noted that an increase of
more than 25 basis points could warrant consideration at the next meeting if incoming inflation data were unfavorable";
"Many participants viewed the AI buildout as a material source of inflation risk"; voting against: Cook and Hammack,
for a 25bp hike. December 25bp ~96% (CME via CoinDesk, Nov 18 morning) — unchanged. Release time not on the page.

**Unchanged at the provider (one request each):** hash ribbons 30d/60d +1.74% (Nov 17, Up since Sep 1); LTH 16,219,137
(Nov 17). mempool.space: next retarget ~Nov 26 23:13 UTC, est. **+9.9%** (was +11.4%). Funding, Binance USDT-M only:
last +0.0094 / 7d +0.0040 %/8h. Government-attributed addresses (mempool.space): 204 tx / 11,566.66 BTC received /
balance 0; 94,643.49; 69,370.18 — all unchanged from the Oct 8 baseline.

**Rendered (headless Chrome, en/pt/es, 0 console lines):** Too early · 0 of 4 families · 1 of 15 active · 5 partial; "Not
buying yet. The next buy zone starts at $57,000, 10% below today"; trigger 0 of 3; $63,106, −50% from the peak, week 58;
~50% / market ~43%; ETF −$3.03B.

**Edited (en/pt/es, 36 replacements + 9 after review — "reported priced", the EDGAR clause dated, the minutes' condition restored):** `hv_prob_v`; `cvp[3]` v + d; `trig` prem / etf / fed `d`; `bs` `cbp` `r`; `mac`
Fed, ETF and Events `r`; `ev` `anthropic`, `ant_leg2`. `MAINTENANCE.md`: changelog row, footer, carry paragraph.
**Checked:** `node scripts/test_page.js` 20 passed; parity 133/133, `EVENTS` all with text; digit tokens EN = PT = ES on
the edited keys; edited sentences present in all three renders; staleness sweep for 64,150 / "low close so far" / 74 in a
row / −2.77 / +4.04 / 54% / 59.5 / +1.74% — only dated hits left (hash rows dated Nov 17, the provider's latest).
**Not done / not re-read:** the 424B4 (absent); the debut (not open); NDX, S&P, 10y, DXY, Brent closes for Nov 18 (`mac`
Rates, Dollar, Geopolitics and Stocks rows stay dated Nov 17); the 19 wallets; Strategy; Liquidity, Recession, Trade,
`resv`; the other five funding venues; October housing starts.

## 2026-11-18 (plan review; logged Nov 19) — The ladder and the trigger measured against three cycles: coherent for one outcome only; five specification gaps; nothing changed, owner decisions open

Owner asked whether the buy plan is really ideal. **Review only: no band, weight, trigger or text changed.**

**Design date.** `LAD_BANDS` was adopted in commit `4613f0a` on **Jul 12, 2026**, after the Jul 1 low ($57,800.19): the
probe top ($57K) sits under the known low by design — the plan was built for "a new low is coming" and its allocation
was kept by rule when the counter-scenario went to 70% (Sep 21; Sep 23 entry) and to 50% (Nov 16).

**What the plan pays per outcome (from `LAD_BANDS`, 20 / 45 / 35 / 0):** low already in at $57.8K (report 50%) — the
ladder buys nothing; only the trigger can deploy 65%, at ≥ $70K, and the 35% capitulation tranche never deploys. New low
$52–57K — 20% at ~$54.5K, 80% idle. Low in $44–50K — 65% at ~$49.1K. Low in $38–44K — 100% at ~$45.9K. Under $35K —
nothing left (reserved 0%).

**Price-only backtest (Binance BTCUSDT daily; fill at the band midpoint on first touch; the bands restated as drawdown
from the ATH: −55/−59, −60/−65, −65/−70). N = 2 closed cycles + the open one.**

| Rule | C2 (low −84.1%, wk 51) | C3 (low −77.6%, wk 53) | C4 so far (low −54.2%, wk 38) |
|---|---|---|---|
| S0 current ladder | 100% by 2018-02-06, avg 7,220; then −56.3% | 100% by 2022-06-13, avg 25,164; then −38.5% | 0% deployed |
| S1 + tranche at −50/−55 (20/20/40/20) | max pain −59.1% | −42.4% | 20% at $59,991 |
| S2 weekly DCA, weeks 45–65 | avg 4,033 (+27.8% over the low), pain −21.7% | avg 18,637 (+20.4%), −17.0% | 66.7% at avg $77,740 |
| S3 half ladder / half DCA | +64.0% over the low, −39.0% | +38.4%, −27.7% | 33.3% at $77,740 |
| S4 ladder to week 52, then DCA to 65 | as S0 | as S0 | 50% at avg $77,557 |

No rule wins all three. The ladder is early by 5–10 months in a deep cycle and empty in a shallow one; it is right only
for a bottom at −60…−70%, which has not happened (−84, −78, −54 so far). §5 already records that the ladder is priced
entirely for damping being right. **A gated version (the table's confirmations) is untestable on 2022:** `history.json`
starts 2022-08-19, after the June 2022 fills.

**This cycle:** since the ATH, 280 daily closes above $70K, 129 in $57–70K, 0 under $57K; since Jul 12, 44 closes in the
gap (mean $64,480), lowest low $61,825 (Jul 13).

**Trigger.** Legs 1 and 3 both fired from Aug 24 ($77,734). On a USDT-adjusted leg 2 the trigger would have deployed 65%
there — −16.4% at the review (Nov 17 close, $64,947) and −18.9% at the Nov 18 close, +12.4% at the peak: unresolved, not a false positive, while the report gives 50% to the low
being in. The raw leg tracks the USDT discount (raw −0.05 to −0.15% while adjusted ≈ 0; 0 of 13 windows), so the trigger
may be unable to fire in a real recovery. Bear rallies of +45.7% (2018) and +43.1% (2022) exceeded the +21% that $70K is
over the low. A weekly-mean adjusted form was not measured on past windows.

**Specification gaps (independent of price):** (1) leg 2 raw measures the USDT discount; (2) the `lad` "Confirmation"
column vs a price-only `verdictAction`; (3) no rule after week 60 (Nov 30) short of the week-70 falsifier; (4) the
capitulation 35% is idle on every path above $44K, including a fired trigger; (5) the trigger deploys 65% at once.

**Recommendation given, not adopted:** do not move bands now (two days after the marker fired, price inside the gap —
the most reactive moment); fix leg 2 prospectively and pair it with staged deployment; write the confirmation and
post-week-60 rules before Nov 30. **Allocation is a regret preference and the owner's:** a small retest tranche
(15–20 points from capitulation, ~$58–62K) buys in the "low is in" half at the cost of being ~35% early if the low is
$44K. Polymarket rungs are touch-by-Dec-31 odds, not fill probabilities for a plan that runs to week 70.

## 2026-11-18 — Research pass + the Nov 16 adjudication (run ~2 days late): 0 of 3, the first leg-1 miss; the downside marker fired, 70% → 50%; the SpaceX analog's first leg matched in depth

Owner asked to update, give the new recommendation and say whether the Anthropic IPO is relating to SpaceX's.
**A research pass** (`an_asof`, `mac_h` → Nov 18; `ev_asof` left at Nov 10) **and the thirteenth adjudication.** **No threshold, weight, band,
window, falsifier, trigger or `st` changed; the probability moved by the pre-registered marker only.** Reads Nov 18,
03:05–04:30 UTC (Nov 17 evening in Brazil); the Nov 18 daily candle and the Nov 16–22 weekly candle are in progress and not
used. Three sonnet subagents (Anthropic IPO; crypto-native; macro); press items are marked. Disclosure, as before: the
assistant is built by Anthropic; the IPO rows rest on EDGAR and measured paths.

**Thirteenth adjudication, Nov 16 window: 0 of 3 — not fired, nothing deployed.**
- Leg 1: Binance weekly close Nov 9–15 **$65,351.05** (low 62,006.00) — under ~$70K, **the first leg-1 miss in thirteen windows**.
- Leg 2: Nov 15 close **−0.0546% raw / −0.0016% adjusted** (Coinbase 65,315.35, Binance 65,351.05, USDT 0.99947). Forms:
  raw-Sunday miss, weekly-mean raw −0.106% miss, any-positive-raw 0 of 7 miss, adjusted-Sunday miss — the seventh window in
  which every form misses; tally raw-Sunday 0/13, weekly-mean 0/13, any-positive-raw 2/13, adjusted-Sunday 5/13. The raw gap
  narrowed to −0.049 / −0.055% on Nov 14–15 as USDT-USD rose to 0.9994, and was back at −0.102 / −0.114% on Nov 16–17.
  Run: 72 negative raw closes Sep 5–Nov 15 (74 through Nov 17).
- Leg 3: `etf.d20` **−$2.25B** as carried by the Nov 15 19:05 build (`etf.d` Nov 13; commit 56b4b59). Now −2.77 (`etf.d` Nov 16).

**Downside marker (adopted Nov 10): fired.** Weekly close $65,351.05 < $70,000 at its first window → `LOW_IN_PCT` **70 → 50**,
as written. One-shot, now spent. **Ledger since Nov 12, kept separate and not applied on top** (the same price fall is what
fired the marker) — against: low $62,006; LTH new low; ETF −$1.9B in seven sessions; 10y 5.15 / real 2.91–2.92; equities
joined the fall Nov 16–17; treasury companies selling (press); attack-linked wallets moving. For: Strategy bought, sold none;
ETF streak ended; 50bp priced ~15 → ~4%; Nvidia beat; OI −9% and ~$1.3B of longs liquidated Nov 13–14 (K33 via press) — the
first deleveraging of the move; hash ribbons still Up; closes held the analog band. Market no-new-low ~54%: report and
market now agree to within 4 points (the report was 14 above it on Nov 14).

**Tape (Binance closes):** Nov 12 71,460.00 · Nov 13 68,314.00 · Nov 14 **64,150.00** (low 63,320) · Nov 15 65,351.05 (low
**62,006.00**) · Nov 16 64,882.87 · Nov 17 64,947.35; ~64.5K at the read. −49% from the ATH; 11.5% above $57,800.19; the probe
band top ($57K) is 12% below. The 200-week average is $68,039 (page); the week closed under it.

**SpaceX analog — extended (day 0 = S-1 close; SpaceX May 20 $77,552.23, Anthropic Oct 26 $80,150.56; Binance closes):**

| day | SpaceX | Anthropic |
|---|---|---|
| 17 | −21.5% (Jun 6, low close of the leg) | −10.8% (Nov 12) |
| 18 | −18.3% | −14.8% |
| 19 | −18.7% | **−20.0%** (Nov 14, low close so far) |
| 20 | −20.4% | −18.5% |
| 21 | −20.7% | −19.0% |
| 22 | −18.0% (Jun 11, pricing eve) | −19.0% (Nov 17) |
| 23 | −18.0% (Jun 12, debut) | Nov 18, pricing (in progress) |
| intraday low of the leg | −23.8% (Jun 5, 59,130.91) | −22.6% (Nov 15, 62,006.00) |

**Reading:** the first leg now matches in depth and in the flat hold into pricing: days 19–22 are −18.0 to −20.7% (SpaceX)
and −18.5 to −20.0% (Anthropic). **The band the Nov 14 entry wrote in advance for closes through Nov 18 ($62.9K–65.5K) held
on all four closes since** (64,150 / 65,351 / 64,883 / 64,947). It came two days late (low close day 19 vs 17). After its
debut SpaceX rose 4.3% in three sessions (66,328.74, Jun 15), then fell to its lowest close 18 days after the debut
(58,624.71, Jun 30, −24.4% from the S-1) and the next day printed **$57,800.19 — the cycle low itself** (−25.5%). Mapped
onto a Nov 19 debut: ~Dec 7, **~$60.6K close / ~$59.7K intraday**, i.e. 3% above the cycle low. Scenario, N = 1.

**Path similarity is still not causation.** For an IPO link: two mega-IPOs, two −18 to −21% holds into pricing at the same
calendar point; BTC 10.6 points behind the Nasdaq-100 since Nov 9; named commentators attribute it (Xapo's CEO, RBC's
Krayko, Cowen — opinion). Against: no flow data found showing crypto sold to fund allocations (none in brokerage,
money-market or stablecoin figures; one search pass); Wintermute and K33 attribute the fall to rate repricing, ETF
outflows and the lost 200-week average (press); the Oct 29 seven-IPO study found no consistent BTC effect; each window has
its own confounds (June: Mt. Gox, liquidations; now: hot CPI, Nvidia's CEO, MSCI, Binance).

**IPO-drain test (pre-registered Oct 29) — running, not scored (closes Nov 25).** Leg 1, ETF Nov 10–16: −95.0 −299.8 −284.1
−185.4 +7.9 = **−$856.4M** vs ≤ −$1.0B (Nov 17 row posted without IBIT: −30.4 partial, not counted). Leg 2, Nov 9 → Nov 17
closes: BTC −13.83% (75,368.41 → 64,947.35), NDX −3.25% (27,907.63 → 27,001.79, Yahoo) = **10.6 points** vs ≥ 10 — met as of
Nov 17. Leg 3 candidates unchanged (CPI repricing; Nvidia's CEO) — decide at scoring on the Oct 29 wording.

**Anthropic (P: EDGAR submissions JSON, CIK 0002130357, read directly Nov 18 03:15 UTC):** S-1/A No. 3 (0001628280-26-074338)
and 8-A12B (0001628280-26-074342) filed Nov 17; **no 424B4, no EFFECT** — not priced at the read. From the S-1/A text (read
by the subagent; sec.gov refused the direct document request): range **$70–78 unchanged**, 825,000,000 shares (801.4M
company, 23.6M holders) + 123.75M option, listing approved on Nasdaq Global Select as **ANT**, concurrent $26.0B Class N
private placement. Press: Bloomberg headline Nov 17, "guide IPO price to top of range or above" (body not read); ~6×
covered (Bloomberg via Reuters, Nov 12), "10–20×" unverified; retail ~20% (press), request window closes Nov 18 (Motley
Fool); pricing Nov 18 / first trade Nov 19 unchanged, no delay reported. Nasdaq-100 fast entry ~Dec 10 (derived).
SpaceX (press, aggregators): $139.11 on Nov 13 vs a $135 IPO price; Dec 8 lock-up, share counts disagree (328M–798M);
prospectus still not read.

**ETF (Farside via `parse_farside`):** Nov 11 −299.8, Nov 12 −284.1, Nov 13 −185.4, **Nov 16 +7.9** — seven outflow sessions
(Nov 5–13, −$1,907.4M) ended. d5 −0.86, d20 −2.77, d60 +0.93. Nov 23 window (Oct 26–Nov 20): −2,541.5 over 16 sessions →
needs ≈ +$4.04B over Nov 17–20.

**`lth`** (one request): **new low 16,188,580 on Nov 16**, 16,219,137 Nov 17; 7d −30,642, 30d −217,277; −3.80% from the Jul 24
record. NOT YET. **`hash`** (BGeometrics): 30d/60d 1,023.87 / 1,006.34 EH/s = **+1.74%** (Nov 17; +4.24% Nov 1), state Up since
Sep 1; this endpoint reads +3.15% for Nov 11 where the Nov 12 entry logged +3.12% from other figures. Next retarget est.
+11.4% at 31% of the epoch (~Nov 26, mempool.space) — blocks are fast after the −9.13% cut. Stays PARTIAL.

**Funding (last / 7d avg, %/8h; negative prints of 21):** Binance USDT-M +0.0060 / +0.0040 (4); COIN-M −0.0007 / +0.0028 (6);
Bybit linear +0.0046 / +0.0040 (3), inverse +0.0007 / +0.0029 (5); OKX USDT −0.0011 / +0.0027 (8), USD +0.0038 / +0.0049 (5).
Negative prints appeared on every venue (lowest −0.0101, COIN-M) but all six 7-day averages are positive: "funding turned
negative" headlines are prints, not averages. Binance OI 101,152 BTC (Nov 13) → 92,007 (Nov 18), −9%.

**Deposit address / large wallets (mempool.space):** `3GPnJf…` 204 txs, 11,566.66 BTC received, last inbound Oct 7 —
unchanged; `bc1qazcm…` 94,643.49 and `bc1qa5wk…` 69,370.18 — unchanged.

**Polymarket (Gamma, ~03:15 UTC Nov 18, by year-end):** ↓$60K **59.5**, ↓$55K 29.5, ↓$50K 19.65, ↓$45K 7.7, ↓$40K 6.45; ↑$90K
5.5. No-new-low ≈ 100 − (29.5 + 0.56 × 30.0) ≈ **54%** (56% Nov 14).

**Macro.** Treasury (P, via subagent) 10y / 2y / real: Nov 12 5.10 / 4.86 / 2.86; Nov 13 **5.15** / 4.88 / 2.91; Nov 16 5.12 /
4.83 / 2.92; Nov 17 5.10 / 4.80 / 2.89. Fed (press): CME Nov 17 +25bp 95.7%, +50bp 4.3%; Hammack "smaller increments"
(Nov 16), Williams no dramatic action (Nov 17). Data: PPI Oct +0.3% m/m, +6.5% y/y (BLS); retail sales +0.2%, control
+0.6%; industrial production −0.4%; Empire 7.8; NAHB 25 (press). Equities (Yahoo, direct): S&P 7,561.67 → 7,416.59 →
7,340.53 (Nov 13/16/17); NDX 27,943.74 → 27,197.15 → 27,001.79. Nvidia Q3 (8-K, Nov 17, via subagent): revenue $115.8B,
Q4 guide $130.0B; +1 to +5% after hours (press, disagree). DXY ~103.4 at Nov 13, strongest since ~Apr 2025 (press). Brent
$95.84 Nov 13 settle, ~$93 Nov 17; Iran attacked a US base in Bahrain Nov 16, floated a plan to reopen Hormuz (press).
H.4.1 Nov 12: assets $6,758.9B, TGA $914.4B. BoJ Dec 18 hike ~85% (press). Calendar at the publisher (via subagent): BEA
Nov 25 / Dec 23; BLS Dec 4, Dec 10, Dec 15; ECB Dec 17; FOMC Dec 8–9. **Not at the publisher:** the FOMC-minutes date (the
Fed page lists none; the `fomc_min2` row says otherwise and expires today), BoJ, the Dec 11 funding lapse, Deribit —
and none opened in the main session, so `ev_asof` stays Nov 10.

**Crypto-native.** Strategy 8-K Nov 16 (SEC document read by the subagent): **+485 BTC at $68,887**, 850,849 BTC at $75,452,
no sale; $244.7M common ATM, $206.3M of it to STRC repurchases; USD reserve $4.75B. Not a §3 escalation. Binance theft
(press): Elliptic Nov 16 — ~$2.85B frozen, ~$267M converted into BTC, ~$2.55B in attack-linked addresses; Nov 17 ~74,880 ETH
moved, some swapped to BTC (Arkham via Decrypt); DOJ seized/restrained > $1.2B (CNBC, Nov 13). The page's "stolen BTC has
not moved" was dropped rather than restated: the 19 wallets were not re-walked. Treasury sellers (press, unverified):
MARA 13,597 BTC after Q3, Bitdeer, Ionic. No exchange halt, depeg, > $500M exploit or > 5,000 BTC government/Mt. Gox move
found (Lighter: $10.4M, withdrawals paused Nov 16). F&G 12–13 (Nov 16–17, press). Liquidations: ~$1.3B BTC longs Nov 13–14
(K33); Nov 14–15 figures disagree ($1.0–1.96B total).

**Nov 12 forecast — not scored (Dec 16).** Stated for the record only: the lowest close so far is 64,150.00 on Nov 14, under
the $65,000 band floor and before the Nov 27 window; the first weekly close under $70K was Nov 15, not Nov 22/29.

**Rendered (headless Chrome, en/pt/es, after the edits, 0 console lines):** Too early · 0 of 4 families · 1 of 15 active
(200-week average, price-driven) · 5 partial · legs 0 of 3 · ~50% · "Not buying yet. The next buy zone starts at $57,000,
12% below today." On-chain feed `stale` (series through Nov 10).

**Edited:** `index.html` en/pt/es — `an_asof`, `mac_h`, `hv_prob_v`, `tg_last`, `trig[0–3].d`, `cvp[3]`, `fal[5]`,
`bs` `hash`/`lth`/`cbp`, `mac` Fed/rates/dollar/credit/ETF/geopolitics/crypto-shock/Strategy/events/stocks, `ev`
`anthropic_px`/`anthropic`/`ant_leg2`/`anthropic_rs`; `CBP_LAST` (−0.0546, Nov 15), `LOW_IN_PCT` 50;
`scripts/test_page.js` (run of 72). **Checked:** `node scripts/test_page.js` 20 passed; parity 133/133, `EVENTS` all with
text; digit tokens EN = PT = ES on every edited key; staleness sweep for the Nov 12/14 lead figures (~56%, ~85%, 55.5,
−14.8, 68 in a row, −0.118, +3.12%, near 100%, 850,364, 75,456, 91.49, twelve, 9.4%, 348bp) — none left.
**Not done / not re-read:** Liquidity row (buybacks), Recession (nothing Nov-dated found), Trade (Jan 9 vs Jan 10 in
press), `resv`; the 19 wallets; Binance proof ratios; Strategy mNAV; SpaceX prospectus; `og-card.html` still prints the
removed `CORE` stat ("95% at 2022 low · 0% now").

## 2026-11-14 (interim check) — The SpaceX analog's first leg arrived late: BTC −14.8% from the S-1 at the Nov 13 close (SpaceX −18.3% at the same day); market no-new-low ~56%; 70% not re-scored

Owner asked to update the data, read the news and say whether BTC's fall is following the SpaceX IPO pattern with the
Anthropic IPO. **Interim check, not a pass:** `an_asof` stays Nov 12, `ev_asof` Nov 10. **No threshold, band, trigger,
marker, falsifier or probability changed; the 70% is not re-scored** (that belongs to the Nov 16 adjudication). Reads
Nov 14 18:40–18:50 UTC; the Nov 14 candle is in progress and quoted as provisional. Two sonnet subagents (Anthropic IPO;
crypto + macro); press items marked. Disclosure, as before: the assistant is built by Anthropic; the IPO rows rest on
EDGAR and measured paths.

**Tape (Binance closes):** Nov 12 71,460.00, Nov 13 **68,314.00** (low 67,568), Nov 14 ~65.7K in progress (low 65,000.00).
F&G 20 on Nov 13 (press, lowest since Jul 8). Funding Binance last +0.0039, 7d +0.0066, 0 of 21 negative; OI 97,956 BTC —
still no flush. Liquidations: $730M/24h on Nov 12 (CoinGlass via press); Nov 13 not found. Coinbase/Binance close
spread Nov 12 −0.125%, Nov 13 −0.113% (close-to-close, not the leg-2 measure). BTC touched the 200-week SMA ~$68K (press).

**SpaceX analog, measured (day 0 = S-1 close; SpaceX May 20 $77,552.23, Anthropic Oct 26 $80,150.56):**

| day | SpaceX | Anthropic |
|---|---|---|
| 12 | −7.9% | −5.3% |
| 15 (roadshow day 1 for Anthropic) | −17.6% | −7.9% |
| 16 | −21.3% | −7.7% |
| 17 | **−21.5%** (low close) | −10.8% |
| 18 | −18.3% (bounce) | **−14.8%** |
| 19 | −18.7% | ~−18% intraday / −18.9% at the low (provisional) |

**Reading:** the Nov 12 entry's "first leg did not repeat" is overtaken. Depth converged in three sessions; the shape is
late — SpaceX fell on days 12–17 and was bouncing by day 18; this leg began on day 17 and has printed no low yet. Measured
from pricing the two are about a day apart (SpaceX's low close 5 days before pricing; Nov 14 is 4 days before Nov 18).
**Analog-consistent closes through Nov 18: ~$62.9K–65.5K** (−21.5% to −18.3% from the S-1); materially lower = deeper
than the analog. SpaceX's full path (lowest close −24.4%, intraday −25.5%) maps to **~$60.6K close / ~$59.7K intraday
around Dec 7** — scenario, N = 1, above the $57,800.19 cycle low and the $52–57K probe band.

**Path similarity is not causation.** Against an IPO cause: Nvidia's CEO resigned (8-K, Nov 12; CFO Kress interim; NVDA
−7 to −13% intraday, press); hot CPI and Dec hike ~85–90% (FedWatch via press, Nov 13); PPI Oct +0.3% m/m vs +0.4%
(BLS via summarizer); stablecoin supply −$14.2B in 30 days (Glassnode via press); no source reports crypto sold to fund
ANT allocations (none found). For: BTC fell while equities did not (below). Mechanism differs from June: no Mt. Gox move,
no funding flip, OI flat — this is spot/ETF selling, not a liquidation cascade.

**IPO-drain test (pre-registered Oct 29) — running, not scored (closes Nov 25).** Leg 1, ETF Nov 10–13 (Farside via
`build_data.parse_farside`): −95.0 −299.8 −284.1 −185.4 = **−$864.3M** vs ≤ −$1.0B. Leg 2, from the Nov 9 baselines to the
Nov 13 close: BTC −9.36% (75,368.41 → 68,314.00), NDX +0.13% (27,907.63 → 27,943.74, Yahoo) = **9.5 points** vs ≥ 10 (~12.8
on the provisional Nov 14 price). Leg 3: the Nov 10 CPI candidate logged Nov 12 stands; Nvidia's CEO resignation is a
large named shock but not in the Oct 29 list — decide at scoring on the wording, not on BTC's path. Liquidations > $1.5B
in 72h not established.

**Anthropic (P: EDGAR submissions, CIK 0002130357, via subagent):** no S-1/A No. 3, no 424B since Nov 10; five FWPs Nov
11–12 (0001628280-26-072949/-072952/-072953/-073040/-073045; not opened). Press: ~6× oversubscribed (Bloomberg via
investinglive, Nov 13); above-range talk FT-attributed, unconfirmed; pricing Nov 18 / first trade Nov 19 unchanged.

**Other:** ETF d5 −1.07, d20 −2.25 (data.json, Nov 13 session); seven straight outflow sessions (press). Retarget **−9.13%**
at block 975,744, Nov 14 05:02 UTC (mempool.space, read directly) — largest drop since the 0.899 retarget in June; next
est. −6.78% at 4% of the epoch. Strategy: no 8-K after Nov 9 found; MSCI deletion effective Nov 30. Stolen 18,270 BTC: no
Nov 12–14 report found — not re-walked, "unmoved" unverified. On-chain feed still `stale`: series through Nov 7 (`sth_realized_price` through Nov 13, 75,041.76), read from data.json
(06:08 UTC build). **The one active row is the 200-week MA** (price ≤ $67,914, spot ~4% under it) — price-driven and
marginal: a ~4% bounce turns it off; quote the family count (0 of 4), not the row count.

**Polymarket (Gamma API, ~18:45 UTC Nov 14, by year-end):** ↓$65K 99.95 (touched), ↓$60K **55.5**, ↓$55K 28.5, ↓$50K 15.4,
↓$45K 8.95, ↓$40K 5.05; ↑$90K 7.5. No-new-low ≈ 100 − (28.5 + 0.56 × 27.0) ≈ **56%** (85.5% Nov 12) — now below the report's
70% (earlier readings not re-checked for a precedent).

**Dated consequences (not acted on here):**
- **Downside marker:** fires at the Nov 16 window unless the Nov 15 close is ≥ $70,000 (+6.6% from ~65.7K).
- **Nov 12 forecast:** its level band ($65–68K) was reached ~2 weeks early (Nov 14 intraday). Not scored or edited; scoring
  stays Dec 16 on its own rules (the lowest close through Dec 15 decides).
- **Buy-now trigger:** leg 1 fails at any close under $70K; nothing deploys. Spot ~65.7K is 12.0% above $57,800 and 13.2%
  above the probe band top ($57K).

**Edited (en/pt/es):** `ev` `anthropic_rs`, `ant_leg2`, `nvda_q3`; `hv_prob_v`; `cvp[3]` v + d; `mac` Stocks and Events
rows; `bs` `hash` r tail; `trig` `hash` d. **Checked:** `node scripts/test_page.js` 19 passed; parity 133/133, `EVENTS`
all with text; digit tokens EN = PT = ES on the edited `ev` keys and `hv_prob_v`; headless Chrome render en/pt/es
(`--accept-lang`), 0 console lines, edited sentences present, headline Too early · 0 of 4 · 1 of 15 · 5 partial; staleness
sweep for 73,848 / 74,015 / ~85% / −6.9 / "oust" — only dated hits left. **Not done:** FWPs not opened; Nov 13
liquidations; 10y/2y/DXY after Nov 10; Strategy mNAV; the 19 wallets; hash ribbon 30d/60d re-measure.

## 2026-11-12 (forecast) — Registered for later scoring: if the trend holds, a local low ~$65–68K between Nov 27 and Dec 10; the cycle low stays $57.8K

Owner asked when the bottom comes and how deep, "if it keeps going like this", taking the Anthropic IPO into account,
and asked to register the answer to be scored later. **Written Nov 12 ~03:10 UTC, spot 73,848 (Binance). No reading,
band, trigger or probability changed.** Disclosure: the assistant is built by Anthropic; the IPO part rests on measured
paths, not judgment about the company.

**Answer given (two scenarios, the report's split):**
1. **Low already in (~70% report / ~85.5% Polymarket).** What comes is the local low of the current correction, not a
   cycle low. Two mechanical methods agree:
   - **Trend:** five lower weekly closes, 86,530 → 74,851.44 = **−2.86%/week**; extrapolated weekly closes Nov 15
     **72,712**, Nov 22 **70,634**, Nov 29 **68,615**, Dec 6 **66,654**.
   - **SpaceX second leg (N = 1):** debut close → lowest close −7.8% (63,580 → 58,625), −11.6% from the post-debut high
     (66,329), 18 days after debut. Mapped onto a Nov 19 debut at ~$74K: ~Dec 7, ~$65–68K.
   - **Stated:** local low **~$65–68K, Nov 27–Dec 10** (cluster: SpaceX lock-up Dec 8, FOMC Dec 9, CPI Dec 10, Nasdaq-100
     buy of ANT ~Dec 10). SpaceX's low came just before its index buy, then BTC rallied. Above the probe band: the plan
     does not buy on this path; only the buy-now trigger can deploy.
2. **New cycle low under $57,800 (~30%).** Would land in the probe band $52–57K; outside the week 50–60 window if after
   Nov 30. Needs a shock beyond the IPO (Strategy selling, stolen BTC sold, a 50bp hike). Polymarket ↓$55K 9.5%.
- **Marker:** on the trend path the downside marker (weekly close < $70K → ~50%) fires at the **Nov 23 or Nov 30** window
  (Nov 22 / Nov 29 closes).
- **IPO caveats stated:** the first leg did not repeat through the Nov 11 close (−8% vs −21% at the same calendar
  point); the Oct 29 seven-IPO study found no consistent BTC effect; a late first leg (SpaceX's low maps onto Nov 12–13)
  would need ~$63K now. Full-analog depth for reference only: −24.4% from the S-1 → ~$60.6K.

**Market reference at writing (Polymarket, 02:22 UTC Nov 12, by year-end):** ↓$70K 65.0, ↓$65K 34.5, ↓$60K 18.5,
↓$55K 9.5; ↑$90K 15.5.

**Scoring (on Dec 16, after the Dec 15 close; Binance BTCUSDT daily closes, 00:00 UTC convention):**
- **L** = lowest daily close Nov 12–Dec 15, **D** = its date.
- **Hit:** 65,000 ≤ L ≤ 68,000 and Nov 27 ≤ D ≤ Dec 10.
- **Level only:** L in band, D outside. **Timing only:** D in window, L outside the band.
- **Miss, shallower:** L > 68,000 (the correction stalls; say whether L came before Nov 27).
- **Miss, deeper:** L < 65,000; **scenario 2 fired** if any daily *low* < 57,800.19 by Dec 31 (score that leg on Jan 1, 2027).
- **Trend method alone:** compare each actual weekly close with 72,712 / 70,634 / 68,615 / 66,654.
- **Marker call:** hit if the first weekly close under $70,000 is the Nov 22 or Nov 29 close; record the actual week
  (or "none through Dec 13").
- Record the result here as a new entry; do not edit this one.

## 2026-11-12 — Research pass: Strategy out of MSCI USA, hike priced ~100%, Nvidia CEO report; the SpaceX analog's first leg did not repeat; IPO-drain test running; 70% held an eighth time; leg-2 streak off by one fixed

Owner asked to review everything, search news, update the calendar, give the recommendation and say whether the
Anthropic IPO is following SpaceX's pattern. **A research pass** (`an_asof`, `mac_h` → Nov 12; `ev_asof` left at Nov 10).
**No threshold, weight, band, window, falsifier, trigger, `st`, `TRIG_ST` or probability changed.** Reads Nov 12,
02:20–03:30 UTC (Nov 11 evening in Brazil); the Nov 12 candle is in progress and not used. Three sonnet subagents
(Anthropic IPO; crypto-native; macro); press items are marked. Disclosure, as on Oct 29: the assistant is built by
Anthropic; the IPO rows rest on EDGAR and cited press.

**Rendered (en, headless, after the edits):** Too early · 0 of 4 families · 0 of 15 active · 5 partial · 16% / 17% ·
legs 1 of 3 (last weekly close 74,851.44; −0.130% Nov 8; d20 −1.82) · `stale: onchain` (series through Nov 4).
pt/es rendered with the same values; no console lines captured in any of the three (capture checked with a forced console.log probe).

**Tape (Binance closes).** Nov 10 73,796.06 (low **72,727.27**, under the Aug 21 low 73,027; "lowest since Aug 20" is press, FXStreet), Nov 11
74,015.19. Spot ~73.9K: under the STH basis (75,703, Nov 10) and Strategy's average (75,456). F&G 28–32. Funding Binance
+0.0035 last / +0.0072 7d, 0 of 21 negative; OI 96–99.5K BTC, no flush. Press: CoinGlass 24h ~$710M liquidated after CPI.

**Premium (raw / adjusted):** Nov 10 −0.1331 / −0.0111, Nov 11 −0.1183 / −0.0003. **68 negative raw closes Sep 5–Nov 11.**
**Defect found and fixed:** `CBP_LAST.streak` read 66 for the Nov 8 close; the run Sep 5–Nov 8 is 65 (66 is through Nov 9 —
the Nov 10 pass typed the through-Nov-9 count next to the Nov 8 value). Now `CBP_LAST.from` ('2026-09-05') and
`cbpStreak()` derive it; `scripts/test_page.js` asserts 65 / 68 / the shipped value (fails on the old page: no
`cbpStreak`). Leg 2 is otherwise unchanged (still the Nov 8 adjudicated close).

**`hash`** 30d/60d 1,026.6 / 995.5 = **+3.12%** (Nov 12). Retarget est. **−6.93%** at 88.3%, ~20:30 UTC Nov 13. Stays PARTIAL.
**`lth`** (BGeometrics, one request): **new low 16,249,779 on Nov 10**, 16,250,282 Nov 11; 7d −33,812, **30d −211,276**;
−3.61% from the Jul 24 record. NOT YET (rule: PARTIAL only on a positive 30-day change).

**MSCI (P: the Nov 11 MSCI Global Standard Indexes public list, read directly):** "STRATEGY A" is in the MSCI USA Index
deletions, effective at the Nov 30 close. Exclusion from all GIMI and Metaplanet's deletion (Japan small cap) are press
(Bitcoin Magazine, The Block). MSTR after hours −0.8 to −1.5% (press). The ~$2.8B estimate is JPMorgan's for the earlier
proposal; no new figure. **Not a §3 "Strategy escalates" trigger:** the list there is sales, mNAV under 1, dividend cut,
forced deleveraging; an index deletion forces selling of MSTR shares, not BTC. It may raise Strategy's cost of equity,
which is the route to that list — watch the Nov 16 8-K for equity raised with no BTC bought. No new 8-K since Nov 9.

**ETF (Farside, read with `build_data.py`'s parser):** Nov 9 −201.0, Nov 10 −95.0; Nov 11 not posted at the read. d5 −1.06,
d20 −1.82 (data.json). **Nov 16 window** (sessions Oct 19–Nov 13): −1,478.9 over 17 sessions → needs **≈ +$2.98B** over
Nov 11–13. Leg 3 will not fire on any plausible flow.

**Macro.** Treasury par/real curves (P), Nov 10: 10y **4.98**, 2y **4.73**, real 10y **2.78** (kept out of the `rates` row's prose: it is a `k:` row) (Nov 9: 4.88 / 4.56 / 2.66); Nov 11
no print (Veterans Day, bond market closed). Fed (press): December any-hike ~100% (84% the day before), 50bp ~15%
(from ~1%); Waller floats 50bp, Logan favors two more hikes. Equities (press; NDX from Yahoo directly): Nov 10 S&P
7,520.93, NDX 27,740.79; Nov 11 S&P ~7,619, NDX **28,374.25** (+2.3%). **Nvidia −7 to −9% after hours Nov 11** on a WSJ
report that the board is preparing to oust the CEO (NQ futures −0.8%) — postdates the Nov 11 NDX close. DXY yearly high
~102.9 Nov 11 (press). Brent settle $91.49 Nov 10, ~$93–94 intraday Nov 11 (press); Iran denies talks, Hormuz traffic
near zero (single-source trackers). BoJ Dec hike ~70–84% (press). Calendar (agent, BLS/BEA pages fetched): PPI Nov 13,
PCE Nov 25, payrolls Dec 4, CPI Dec 10 confirmed; retail sales Nov 17 from a search summary; FOMC minutes Nov 18 inferred
from the 3-week rule. Recession odds: nothing Nov-dated found (stale).

**Anthropic (P: EDGAR submissions for CIK 0002130357, read Nov 12 ~03:00 UTC):** latest filing is still S-1/A No. 2 (Nov 10,
range $70–78); no amendment since. Press: book "covered on an allocable basis" (CNBC, Nov 10), "several times
oversubscribed", bankers preparing to price above the range, $1.4–1.5T (Bloomberg/FT via Syz, Nov 11); pricing Nov 18 and
first trade Nov 19 unchanged (CNBC sources). Schwab minimum cut to $50K (single report). No measured retail selling of
crypto to fund allocations; commentary attributing BTC weakness to the IPO (van de Poppe, Cowen) is opinion. No other
>$5B IPO found in Nov 10–Dec 15.

**SpaceX analog — measured (Binance closes; NDX Yahoo; Farside).** The calendars line up almost exactly: S-1 → roadshow
start 14 days (SpaceX May 20 → Jun 3; roadshow dates single-source, Wikipedia) vs 15 (Oct 26 → Nov 10); S-1 → debut 23 vs 24.

| From the S-1 close | SpaceX (S-1 $77,552) | Anthropic (S-1 $80,151) |
|---|---|---|
| day 7 | −4.0% | −4.2% |
| day 12 | −7.9% | −5.3% |
| roadshow day 1 close | −17.3% (Jun 3) | −7.9% (Nov 10) |
| day 16 (Jun 5 / Nov 11) | −21.3% | −7.7% |
| worst close so far | −21.5% (day 17) | −7.9% (day 15) |
| BTC minus NDX, S-1 → day 16 | ≈ −20 pts (NDX −1.2% to Jun 5) | ≈ −4.6 pts (NDX −3.1% to Nov 11) |
| ETF net, same 11 sessions | −$3.34B | −$1.89B |

**Reading:** the first two weeks matched (−4 to −5%); the analog's first leg — the Jun 1–6 collapse into the roadshow — has
not repeated through the Nov 11 close. Its low close (Jun 6, day 17) maps onto Nov 12–13 and it held near −20% until
pricing, so the window is still open; matching its depth would need ~$63K within days. The June leg carried
confounds this window lacks (Mt. Gox 10,422 BTC Jun 3, ~$1.86B liquidated in 72h); this window has its own (Binance theft,
Nov 5 AI rout, hot CPI, MSCI). N = 1 both ways: the second leg (~Dec 7, after debut, before the Nasdaq-100 buy) stays a
scenario. `ev.anthropic_rs` and `ev.ant_leg2` now carry the comparison.

**IPO-drain test (pre-registered Oct 29) — running, not scored.** Through Nov 11: leg 1 −$95M (one session) vs ≤ −$1.0B;
leg 2 BTC −1.80% (75,368.41 → 74,015.19), NDX +1.67% (27,907.63 → 28,374.25) = **3.5 points** vs ≥ 10. **Leg-3 candidate
logged now, before the outcome:** the Nov 10 CPI and its repricing (Dec any-hike 84 → ~100%, 50bp ~1 → ~15%) may count as
"a hike surprise at a scheduled release" under the Oct 29 wording; decide at scoring on that wording, not on BTC's path.

**Polymarket (Gamma API, plain curl, 02:22 UTC Nov 12):** ↓$70K **65.0**, ↓$65K 34.5, ↓$60K 18.5, ↓$55K 9.5, ↓$50K 5.35,
↓$45K 3.55, ↓$40K 2.65; ↑$90K 15.5, ↑$95K 6.5, ↑$100K 4.5. No-new-low ≈ 100 − (9.5 + 0.56 × 9.0) ≈ **85.5%**.

**Stolen BTC:** Elliptic (Nov 10 11:00 UTC update, via agent): 18,270 BTC in 19 addresses, unmoved; $2.85B frozen/seized.
Not re-walked on-chain this pass. No halt, depeg, >$500M exploit or >5,000 BTC government/Mt. Gox move found (one pass).

**The 70%: held, an eighth time.** No adopted marker at stake (the downside marker's first window is Nov 16). Ledger since
Nov 10 — against: lower low $72,727; LTH new low; premium 68; ETF outflows 5 of 6 sessions; hike ~100% with 50bp in play;
10y 4.98 / real 2.78; DXY yearly high; BTC missed the Nov 11 equity rebound; MSCI deletion. For: the SpaceX-style first
leg did not come; funding positive and OI without a flush; stolen BTC unmoved; Strategy still buying (no new 8-K);
market no-new-low ~85.5% (~85% Nov 10), ↓$70K 61.5 → 65. Ledger rule: no move. **Why this could be wrong:** price is 5.6%
above the line that fires the marker, with Nvidia's CEO news hitting futures after the close — the Nov 16 window
(Nov 9–15 week) may fire it on Monday.

**Edited:** `index.html` en/pt/es — `an_asof`, `mac_h`, `hv_prob_v`, `cvp[3].d`, `mac` rows Fed/rates/dollar/ETF/
geopolitics/crypto-shock/Strategy/events/stocks, `trig[0–3].d`, `bs` `hash`/`lth`/`cbp`, `ev` `retarget5` (+ `EVENTS.tm` → ~20:30 UTC), Recession row dated Nov 10 (not re-read),
`anthropic_rs`, `ant_leg2`, `msci_eff` (title + text), `nvda_q3`; `CBP_LAST`/`cbpStreak`; `scripts/test_page.js`.
**Checked:** `node scripts/test_page.js` 19 passed (fails on the old page); parity 133/133, `EVENTS` all with text;
digit tokens EN = PT = ES on the edited keys; staleness sweep for the Nov 10 lead figures (92.57, −0.97B, 77.7%,
−6.83, +3.25%, 16,276,546, 66 in a row, above 80%) — none left as current readings. **Not done:** `ev_asof` (see above),
`resv`, Recession, Trade re-reads, the 19 wallets on-chain, Binance proof ratios.

## 2026-11-10 (IPO calendar) — Anthropic IPO phases and the SpaceX analog put on the calendar for tracking

Owner asked to register the dates. **No reading, threshold, band, trigger or probability changed.** `EVENTS`:
roadshow Nov 10–18 (launch primary at anthropic.com; end = reported pricing); `anthropic_px` pricing Nov 18 (press);
`anthropic` first trade Nov 19 (CNBC citing sources, Nov 10; not company-confirmed); `anthropic_st` settlement Nov 20
(T+1, derived); `ipo_test` Nov 25, the close of the Oct 29 pre-registered test (baselines Nov 9: BTC 75,368.41, NDX
27,907.63); `ant_leg2` ~Dec 7 — the SpaceX analog's second leg (SpaceX's lowest cycle close came 18 days after its Jun
12 debut), N = 1, labelled a scenario; `spx_lock` Dec 8, SpaceX's last 180-day release (press, prospectus not read —
the row withheld since Oct 11 is added at the owner's request, sourced as press); `ndx_ant` re-derived to the Dec 10
close (15 trading days from Nov 19, Thanksgiving closed — the Oct 29 count). Analog depth for reference only: −21.5% /
−24% from the S-1 close ($80,151, Oct 26) ≈ $63K / $61K, above the probe band; a weekly close under $70K on that path
would fire the downside marker adopted today. The Oct 29 judgment that Anthropic's crypto channel was weaker than
SpaceX's rested on "no US retail tranche"; press now reports ~20% retail (SpaceX 20–30%), so that judgment no longer
holds as written.

## 2026-11-10 (marker) — Downside marker adopted: a weekly close under $70K cuts the ~70% to ~50%, from the Nov 16 window

Owner adopted a prospective downside marker after the Nov 10 pass put it to them. **Rule:** Binance `BTCUSDT` weekly
close (Monday-open convention, completed week — leg 1's convention) below **$70,000** → the counter-scenario ("the low is
already in at $57.8K") goes from ~70% to **~50%** at that window. First window it can fire: **Nov 16**. One-shot; later
moves return to the ledger rule.

**Written before any data that fires it.** Spot ~$74K at adoption; the Nov 2–8 week closed $74,851.44 and the Nov 9 week
traded no lower than $73,524.73 (the CPI candle) — the line is 5.4% under spot. **Why $70K:** it is the deploy trigger's
own leg-1 bar, so the marker fires exactly when the "low is in" confirmation path also loses its first leg; it sits
under the Sep 15 ($74,968) and Nov 8 ($73,510) lows, so ordinary noise around the STH cost basis does not fire it.
**Why 50%:** halfway back to the ~35% that stood before the Sep 21 upside marker — a close under $70K retraces ~59% of the
$57.8K → $87.4K rally but is still 21% above the low that defines the scenario, so it is evidence against the path, not
its refutation. **Not retroactive:** the Oct 30 proposal (weekly close under ~$75.9K) was never adopted; it would have
fired at the Nov 9 window and stays unapplied. Market reference at adoption: Polymarket no-new-low ~84.9%, ↓$70K 61.5%.

**Edited:** `MAINTENANCE.md` §2b (marker bullet; carry list), `index.html` `hv_prob_v` en/pt/es (one sentence).

## 2026-11-10 (redesign) — The page shows only the current reading; calibration, phase timeline, scorecard and historical tables removed

Owner asked, before the push of the Nov 10 pass, to clean the site: less text, only what helps a reader anticipate the
bottom, a cleaner look. Decisions taken by the owner (asked, answered): **cut the long text from the page** (the dated
history of each reading already lives here); **remove** the historical tables (halving data, post-ATH bear markets,
same-week drawdown), the retro-calibration chart and the cycle-phase timeline, and the price-indicator scorecard;
**keep** the exchange comparison (its duplicate table was dropped, the cards stay); lead with a **price map**.
**No threshold, weight, band, window, falsifier, trigger, `st` or probability changed** — same `RULE`, `BS_W`, `BS_FAM`,
`LAD_BANDS`, `EVENTS`; the stage, readiness and legs render the same values as before the redesign.

**What the page is now:** verdict (stage, action at today's price, buy-now trigger count, cycle clock, the ~70% next to
the market's read, next four events) beside a log-scale price map (price, rally peak, STH cost basis, 200W MA, cycle
low, Realized Price against the three bands); the buy-now trigger with its three legs; the buy plan; the checklist
(families, 15 rows, four confirmation signals); events (next 45 days, "show all" button); the two cycle charts; macro
(one line per factor); timing and price estimates; falsifiers; exchanges. EN text of the rendered keys ~20,900 → ~2,300 words (past event rows excluded); page 591KB → 170KB.

**Code removed (dead with their sections):** `PHASES`/`PH_*`, `renderPhases`, `renderCalib`, `CORE`, `coreAt`,
`calibTrace`, `coreOnDate`, `calibNums`, `preSums`, `fetchHistory`, `renderScorecard`, `calcIndicators`,
`calcPiCycle`, `fetchFNG` (Fear & Greed was shown only by the scorecard), `BS_SPEED` and its latency tags, the
historical-table fillers in `updateUI`, the exchange table builder; i18n keys 187 → 132 per language. **New manual consts:**
`CBP_LAST` (leg 2 at the last adjudicated close), `TRIG_ST` (confirmation-card statuses). Leg 1 is now computed live
(last completed Sunday close from the page's Binance klines) instead of typed.

**Left in place — kept by the owner's decision the same day:** `history.json` (90.6KB, accumulated daily by `build_data.py`'s
`extend_series`) is no longer read by the page. Deleting it and its pipeline code loses the accumulated on-chain series
beyond the provider's rolling 1,461-day window (the Nov 2022 bottom leaves that window on Nov 20, 2026), so it was not
removed without asking; the owner kept it ("the robot may read it for information it needs"). Also kept: the 33 past `EVENTS` rows and their `ev` text, per the standing rule that past rows
are not deleted by hand (they no longer render).

**Design:** depth-chart palette (paper `#F1F5F8` / ink `#10243A`, buy bands as three depths of sea blue, bitcoin orange
used only for "now"), dark mode by `prefers-color-scheme`, one family (Archivo, width axis: expanded for the stage and
figures). Checked by headless Chrome screenshots at 1280px and 390px, light and dark, en/pt/es, 0 console lines.

## 2026-11-10 — Research pass + the Nov 9 adjudication: 1 of 3 on the published arbiter; the Binance restart test closes without a failure; price under the STH cost basis; the un-adopted Oct 30 marker would have fired; 70% held a seventh time

Owner asked to update the data, search for new information, update the calendar, name the next price-moving events
and analyse the recommendation. **A research pass** (`an_asof`, `ev_asof`, `mac_h` → Nov 10) **plus the twelfth
adjudication. No threshold, weight, band, window, falsifier, trigger or `st` changed.** Reads Nov 10, 11:30–12:00 UTC.
`data.json` = the Nov 10 06:09 build: on-chain through Nov 3 (`sth_realized_price` Nov 9), macro through Nov 6,
`etf.d` Nov 9, `stale: ["onchain"]`. Web research through three sonnet subagents (crypto-native; macro; calendar/IPO);
everything marked press came that way. Disclosure, as on Oct 29: the assistant is built by Anthropic; the IPO rows rest
on the SEC filing and cited press.

**Rendered before the edits (en):** Too early · 0 of 4 families · **0 of 15 active · 5 partial · expert 16% / equal
17%** (Nov 4 late: 3 partial, 7% / 10%). The two new PARTIALs are price-driven, not a pass decision: `sthmvrv` (spot
74,253 / STH basis 75,786 = **0.98**, under 1 → PARTIAL by `RULE`; the series value is 1.0255 on Nov 3) and `ma200w`
(74,253 / 67,771 = +9.6%, under the +10% PARTIAL edge at **≈ $74,548** — marginal, price trades through it intraday).
SOPR 1.0041 (Nov 3) stays PARTIAL. Every on-chain series is dated Nov 3, before the drop.

**Twelfth adjudication, Nov 9 window: not fired — 1 of 3 on the published arbiter.**
- Leg 1: Binance 1w Nov 2–8 closed **$74,851.44** — fired (bar ~$70K). Lowest weekly close since Aug 10–16 ($62,900);
  fifth lower weekly close in a row (86,530 → 83,773 → 82,116 → 80,154 → 78,354 → 74,851).
- Leg 2: Nov 8 daily close Coinbase 74,754.08 / Binance 74,851.44 = **−0.1301% raw**; USDT-USD 0.99880 → **−0.0101%
  adjusted**. Weekly mean raw (Nov 2–8) −0.145%; positive raw closes 0 of 7. **Every form misses**, the sixth such
  window. Tally raw-Sunday 0/12, weekly-mean 0/12, any-positive-raw 2/12, adjusted-Sunday 5/12. No owner decision: the
  pinned raw form stood.
- Leg 3: `etf.d20` **−1.41** as carried at the window (Nov 8 19:05 build, `etf.d` Nov 6; sessions Oct 12–Nov 6) — not
  fired. Hand check from Farside rows: −1,411.3. The first window in which the arbiter as published reads one leg.
- **Nov 16 window** (sessions Oct 19–Nov 13): −1,383.9 through Nov 9 → needs **≈ +$2.88B over Nov 10–13**.

**Premium closes (raw / adjusted):** Nov 4 −0.0940 / +0.0070, Nov 5 −0.1563 / −0.0033, Nov 6 −0.1489 / −0.0110, Nov 7
−0.1498 / −0.0048, Nov 8 −0.1301 / −0.0101, Nov 9 −0.1448 / −0.0178. **66 negative raw closes Sep 5–Nov 9** (Nov 10 in
progress, not counted). Adjusted near zero since the restart; raw not narrowing. `cbp` NOT YET.

**Binance failure-path test (written Oct 30): closed without a failure — check 3 not triggered on the evidence found,
not measured.** No source gives a 7-day net figure for Nov 1 06:00 → Nov 8 06:00 UTC. Largest sourced net figures:
$5.28B over the first 46h (CEO via CoinDesk, Nov 3), $3.64B in the first 9.5h (The Block), ~$4.72B "after reopening"
(Reuters via a substack, Nov 9, window unstated). CryptoQuant reserves through Nov 8 (BTC ~730K → 673.7K, ETH
3.48M → 3.08M, ERC-20 stablecoins ~$41B → $32B, Bitcoin.com) are **gross and include the theft** — not comparable with
the bar. The subagent's own "≈ $5–6B at most" is inference and is not used. Checks 1–2 passed Nov 1–2 (Nov 4 entry).
Binance said Nov 6 that its latest zk proof was ready (TokenPost); the 44-token per-asset ratios and auditor were not
found. Elliptic (Nov 9 13:15 UTC update, P): $2.85B frozen/seized, ~$3.0B still in theft-linked addresses, 18,270 BTC
unmoved, ~3,000 BTC converted from other assets in new addresses, ~130 BTC coinjoined, ~7,000 ETH into Tornado Cash
from Nov 8. No other halt, depeg, >$500M exploit or >5,000 BTC government/Mt. Gox move found (one pass; an aggregator's
"Drift $295.7M exploit" is the Apr 1 event, stale).

**Read on-chain (mempool.space, Nov 10 ~11:40 UTC).** Walked every spend from root `bc1q0mtc…2mnm`: 30 addresses,
**19 leaves, 18,270.20 BTC, none spent, nothing in the mempool** — unchanged since Oct 30 (the leaves' tx counts of 9–17
are inbound dust).

**Tape (Binance).** Daily closes Nov 4–9: 80,504.01 / 76,088.01 / 75,844.00 / 75,867.59 / 74,851.44 / 75,368.41. Nov 8
low **73,510.00** — the lowest since Aug 21 (73,027.02); under the Sep 15 low (74,968) and the STH basis. 46.9% of the
57,800 → 87,396 rally retraced; −15.9% from the Sep 21 peak; +27.2% over the cycle low; −41.2% from the ATH, week 57.1.
SMA 20/50/100/200: 78,712 / 81,705 / 77,472 / 73,209; 200W MA 67,760 (weekly closes). Press: Nov 5 −5% with the
Nasdaq/chip rout (CoinGlass 24h $1.05B liquidated, $930M longs); Nov 8–9 Nvidia board probe headline + Rubio "talks
stalled" (24h $1.15B, $1.04B longs, The Block); Nov 10 24h liquidations $184M (CoinDesk). Options: 1-week 25-delta skew
~+10% to puts, most-traded the 74,000 put for Nov 13 (CoinDesk). CME leveraged funds net short (Nov 3 COT, press).
F&G (alternative.me, direct): Nov 4 34, Nov 5 50, Nov 6 28, Nov 7 25, Nov 8 28, Nov 9 29, Nov 10 32.

**Funding (last / 7d, %/8h):** Binance USDT +0.0100 / +0.0077 (0 of 21 negative), COIN-M +0.0100 / +0.0093; Bybit linear
+0.0032 / +0.0072 (1 of 21 negative, min −0.0004), inverse +0.0078 / +0.0064 (1, −0.0046); OKX USDT +0.0100 / +0.0064
(1, −0.0004), USD +0.0100 / +0.0100. **No capitulation in funding; three single negative prints, none sustained.**
Binance OI 94.2–99.0K BTC Nov 1–10, no flush. Context only (§5).

**`hash`:** 30d/60d 1,028.7 / 996.3 EH/s = **+3.25%** (Nov 10; +4.97% Nov 4). Retarget est. **−6.83%** at 77.7%, ~20:06
UTC Nov 13 (was −3.12% at 40.8%); average block ~10.7 min. A falling hashrate brings the 30d-under-60d cross the classic
buy cross has to follow; that cross would be a reading, not a firing. MARA "sold 13,597 BTC in six weeks" is a headline,
not opened. Stays PARTIAL (Oct 6 call).

**`lth` — no new low since Nov 3** (BGeometrics `long-term-hodler-supply-btc`, read 12:36 UTC after the hourly limit
reset — the morning's endpoint probes had spent it): Nov 4–9 16,284,094 / 16,267,429 / 16,282,261 / 16,272,636 /
16,312,418 / **16,276,546**; low still 16,254,879 (Nov 3); 7d −27,642, **30d −188,663** (−296,031 on Nov 3); −3.46% from
the Jul 24 record. Distribution slowing, still negative: NOT YET under the Sep 27 rule (PARTIAL only on a positive 30-day
change). The Nov 2–3 coin-age hypothesis stays untested. A small item for the ledger's "for" side, logged here only.

**Strategy (EDGAR 8-K Nov 9, read by the subagent):** 1,036 BTC for $81.9M at $79,012 (Nov 2–8); 850,364 BTC, average
**$75,456 — spot under it since Nov 8**; MSTR ATM $283.8M net; STRC bought back $188.3M; USD Reserve $4.77B. No sales.
mNAV not in the filing. Buying: the gate's Strategy mechanism stays de-armed. **MSCI (P, Nov 4 pre-announcement):** review
list posted shortly after 23:00 CET Nov 11 (22:00 UTC), changes at the Nov 30 close; that the non-operating exclusions are
in it is press. Analyst reads split (Strategy trips ~3 of 5 flags per one analyst; others say all five; Strategy disputes
two); JPMorgan ~$2.8B outflow if excluded, possibly an estimate of the earlier proposal.

**Macro (P where marked).** Payrolls Oct (bls.gov, P): **+165K** (consensus ~60–70K, press), unemployment 4.1%, Aug+Sep
revised +84K, AHE +0.4% / 3.1% y/y. December hike: CME "better than 80%" (CNBC, Nov 10); "above 80%, from 60%" after
payrolls (Nov 6 wrap); a 96.3% snippet unverified, not used. Waller Nov 10 (London, press): leaning to a December hike
even on a softer CPI; 50bp "should be considered" if inflation higher. Goolsbee, Barkin (Nov 9), Hammack (Nov 6) hawkish
(press). Treasury par curves (P), 10y / real 10y / 2y: Nov 4 4.90 / 2.64 / 4.58, Nov 5 4.84 / 2.60 / 4.46, Nov 6 4.86 /
2.63 / 4.51, Nov 9 4.88 / 2.66 / 4.56. Brent (press): Nov 4 ~94.6, Nov 5 98.29, Nov 6 98.32 (−16% on the week), Nov 9
**92.57**; Oct 30 ~116.7–117.6 derived (replaces the Nov 4 entry's ≈113.43). Iran: no deal, "strikes highly unlikely
while talks continue" (Trump, Nov 8), talks stalled (Rubio), tanker hits Nov 6 and Nov 8 (UKMTO). Broad dollar (FRED, P)
121.40 / 121.51 / 121.88 (Nov 4–6) vs 200d 119.57; DXY ~101.7–102.0 Nov 9 (press). HY OAS (FRED, P) 3.32 / 3.48 / 3.42
(Nov 4–6). Equities: S&P 7,688.62 / 7,353.73 / ~7,377 / ~7,550 (Nov 4, 5 FRED; Nov 6, 9 press); Nasdaq Composite
25,736.51 / 24,315.00 / 24,579.42 / 25,253.14 (FRED via subagent); Nasdaq-100 28,437.17 / 26,629.81 / 26,989.99 /
27,907.63 (Yahoo, read directly — FRED timed out from this machine). Recession: Kalshi 2026 ~2.5% (press), WSJ survey
24% / 12 months (second-hand). Trade: USTR extended the Section 301 port-fee suspension Nov 10 → Jan 9, 2027 (press,
Federal Register not read); China mirrored to Jan 10. CLARITY failed cloture 49–50 and lapses Jan 3, 2027 (press) —
not a checklist input. CR through Dec 11 (P.L. 119-103). BoJ Dec 17–18 hike to 1.50% priced ~76–85% (press).

**October CPI (Nov 10, 13:30 UTC; bls.gov read by a fetch subagent, P).** Headline **+0.4% m/m SA** (Sep +0.6%), core
**+0.3%** (as in Aug and Sep), energy +0.7% (Sep +5.2%), shelter +0.3% (over 30% of the increase). **12-month rates not
published** for indexes missing Oct 2025 data (2025 appropriations lapse). Consensus ~+0.24% for both (press, snippet-
level; not on the BLS page) — **hot on both**. BTC (Binance 5m): 13:30 candle O 74,410.78 H **74,770.01** L **73,524.73**
C 73,991.60, 1,187 BTC (≈25× the prior candles), the low $14.73 above the Nov 8 low; ~74,060 at 13:40. The Oct 15
event-study caution applies (scheduled releases time volatility, not direction). Fed odds and yields after the print
were not read. Added to the ledger's "against" side; it moves no score, trigger or probability.

**Anthropic (SEC EDGAR, P).** S-1/A No. 2 filed Nov 10 (0001628280-26-072484): range **$70.00–78.00**, 825,000,000
Class A shares (801.4M primary), 123.75M option, Nasdaq "ANT"; concurrent **$26.0B** Class N private placement at the IPO
price (Google, NVIDIA, AMD, Broadcom, Micron, Microsoft, TSMC Partners), not under underwriter lock-up; lock-ups up to
180 / 365 days. **Retail brokers are named in both amendments** (grepped directly: Schwab, Fidelity, Robinhood,
Trade-PMR, SoFi, E*TRADE as selling-group members; No. 2 adds "certain broker-dealers, including") — the subagent's
"not in the filing" was a string search broken by a page break; the page's existing claim stands. No pricing or first-
trade date in the filing; press: pricing the week of Nov 16, debut before Thanksgiving. A circulated 867M × $70–80 term
sheet was retracted as "inaccurate" (press). `EVENTS.anthropic` d → Nov 17 (span to Nov 25 kept); `ndx_ant` → Dec 9–17.

**IPO-drain test (pre-registered Oct 29) — window opens; conventions and baselines pinned now, before any of the window's
data exists.** Window Nov 10–25 (roadshow start → last reported listing day; it moves with the listing date per the
Oct 29 text). Leg 1: Farside sessions Nov 10–25, sum ≤ −$1.0B. Leg 2: BTC = Binance BTCUSDT daily close (00:00 UTC
convention), NDX = official close (Yahoo `^NDX`); baselines the **Nov 9 closes, BTC 75,368.41 and NDX 27,907.63**; end
the closes of the last window day; underperformance = NDX % − BTC % ≥ 10 points. Leg 3: the Oct 29 list. Pinned at
~12:00 UTC Nov 10, before the US open of the window's first session (BTC −1.5% on the in-progress UTC day at the time).

**Polymarket — read directly** (Gamma API by `curl`; Python's resolver failed once, `curl` resolved natively), event
`what-price-will-bitcoin-hit-before-2027`, open contracts, `outcomePrices` mid, 11:34 UTC Nov 10: ↓$70K **61.5** (31.5
Nov 4), ↓$65K 32.5 (19.5), ↓$60K **19.5** (13.5), ↓$55K **9.5** (7.5), ↓$50K 5.4, ↓$45K 2.85, ↓$40K 2.35; ↑$90K **16.5**
(42.5), ↑$95K 9.0, ↑$100K 6.5. No-new-low ≈ 100 − (9.5 + 0.56 × 10.0) ≈ **~84.9%** (89.1 Nov 4); gap ~15 points.

**The 70%: held, a seventh time.** No adopted marker at stake. **The downside marker proposed Oct 30 (weekly close under
~$75.9K) and not adopted would have fired at $74,851** — stated as a fact, applied as nothing: adopting it after the
close that fires it is the retro-edit the conventions forbid. Ledger since Nov 4 — against: lowest print since Aug 21;
weekly close under the STH basis and Strategy's average; five lower weekly closes; ETF −$0.97B in four sessions, d20
−1.55; premium 66 negative closes; payrolls +165K and December >80% with Waller floating 50bp; HY 348bp on Nov 5; BTC
missed the Nov 9 equity rebound; market no-new-low 89 → 85% and ↓$70K 61.5%. For: restart test closed without a
failure; stolen BTC unspent; Strategy buying; funding positive on six venues, OI no flush; Brent ~$117 → $92.57; 10y
4.95 → 4.88. **One-sided against, and the number does not move on a ledger alone** (rule of Oct 22 / Oct 29 / Oct 30 /
Nov 4). Why this could be wrong — sharper than on Nov 4: seven holds while every flow and holder leg deteriorated; the
one prospective marker on offer would have fired; and with no adopted downside marker the number can only fall on a
lower low under $57,800 (−22% from here), so it is structurally unable to track the evidence on the way down. The report
still sits ~15 points *under* the market's no-new-low read, so the rule is not producing an outlier against the market —
the structural problem is the asymmetry, not the level. **Owner decision proposed, not taken:** a prospective downside
marker for windows from Nov 16 on (example offered: a weekly close under $70K — which would also unfire leg 1 — cuts the
probability to a stated number), to be adopted or declined before the Nov 16 window.

**Recommendation.** Stage TOO EARLY; nothing deployed; bands unchanged ($52–57K probe 20%, $44–50K core 45%, $38–44K
capitulation 35%, un-gated on the catalyst). Deploy trigger 1 of 3 at Nov 9; at Nov 16 the flow leg needs ≈ +$2.9B in four
sessions and the premium a positive raw close from −0.13 to −0.15%. Probe band top is 23% under spot. The projected
capitulation end (Nov 9–19) and the week-60 window end (Nov 30) are now inside the calendar's next three weeks.

**Edited.** EN by script (43 exact-substring replacements, each asserted unique in the EN block) + `EVENTS` (`retarget5`
tm, `msci_list` tm + `p`, `msci_eff` `p`, `fomc_min2` `p`, `nvda_q3` tm, `anthropic` d → Nov 17, `ndx_ant` Dec 9–17, new
`retail_oct`); PT/ES mirrored by a sonnet agent against `check_mirror.js` (changed-leaf digit multiset + placeholders + `ev`
key order): `an_asof`, `ev_asof`, `mac_h`, `th_p` (adjudication sentences, Nov 9 window, new Nov 10 paragraph, SOPR/200W
marginal sentence, week 57, STH sentence), `trig_n`, `trig[0..3]`, `fal[5]`, `cvp[3]`, `bs` hash / lth / cbp, `mac` Fed /
Rates / Dollar / Credit / ETF / Recession / Trade / Geopolitics / Catalyst / Strategy / Events / Equities, `ev` anthropic /
anthropic_rs / ndx_ant / nvda_q3 / retarget5 / msci_list / fomc_min2 / retail_oct; CPI sentences written into all three
after the release. **Verified:** mirror check 37 changed EN leaves, 0 problems; parity 187/187, events ids match, no
`EVENTS` row without text; rendered en/pt/es with headless Chrome, 0 console lines ×3: Too early · 0 of 4 · 0 of 15 · 5
partial · expert 16% / equal 17%. **Not re-read:** `resv` (Sep 26), Liquidity row, Polymarket recession odds.

## 2026-11-04 (late) — ETF feed restored from Farside: the page's only ACTIVE row was the frozen figure; readiness 12% → 7%; pending re-reads closed; 70% unchanged

Owner asked to update and do what was pending for a more precise recommendation. **No threshold, weight, band,
window, falsifier, trigger or `st` changed; the 70% was not re-scored** (no marker at stake; same day as the pass).

**ETF source (owner item open since Oct 11) — fixed.** `farside.co.uk/bitcoin-etf-flow-all-data/` answered 200 on
Nov 4 (403 in October from this machine; 403 still to the default Python-urllib UA, 200 to the Action's UA).
`fetch_etf` now parses that table (`parse_farside`); SoSoValue code removed; `etf.aum` and `ytd_partial` dropped
(no Farside source / no reader). Completeness rule: a session counts once IBIT prints — the first rule tried ("any
fund `-` that printed before") dropped 20 real sessions (single-fund gaps such as BTCO Jul 27, EZBC Aug 7, 2026);
IBIT's 17 `-` rows are all holidays with Total 0.0, plus the half-filled Nov 4 row. Checks: column sums = Farside's
Total row ($56,533.9M); d20 **−1.35** (Oct 7–Nov 3) = the hand figure from the tftc.io table; Nov 2 window Oct 5–30
= −0.808 (hand: ≈ −0.81); Nov 9 window Oct 12–Nov 3 = −0.644, needs **+$2.144B over Nov 4–6**. Tests
`FarsideEtfFeed` (3) fail against the old code (2 errors, 1 failure) and the partial-row test fails when the IBIT
rule is removed (mutation run). **Runner check:** the Action dispatched on a throwaway branch read
`etf 20d -1.35B 60d +4.44B ytd -0.06B (2026-11-03)`, `STALE: ['onchain']` (run 41931533613); branch deleted.

**Rendered after the change (en/pt/es, local copy with the Farside block, no console messages):** Too early ·
0 of 4 families · **0 of 15 active** (was 1 — the frozen ETF row) · 3 partial · **expert 7% / equal 10%** (was
12% / 17%) · `CORE` 4%, 0 of 8 (ETF is not in `CORE`). The stage did not move: the one ACTIVE never lit a family.

**Re-reads (sonnet subagent; P = primary read by it):**
- Binance, P: Recovery Update #5 (Nov 2) — zk proof for the **Oct 31 00:00 UTC** snapshot, ten tokens "fully backed
  at 100%" as a group, no per-asset ratio, no named auditor (links a Feb 2023 Hacken audit of the verifier). Update
  #7 (Nov 4) — 98% of stolen assets replenished; new snapshot Nov 4 00:00 UTC, 44 tokens, proof in "50 to 60
  hours" (#5 had said 40–50). PoR page still blank to the fetcher. Check 2 stays passed, now on primary.
- Outflow (check 3, open to ~Nov 8 06:00 UTC): $5.28B net at 03:00 UTC Nov 3 (CEO figures via CoinDesk: $10.97B
  out / $5.69B in over 46h); first 9.5h $3.64B (CNBC relay). One report (gokhshtein.com) cites DefiLlama $12.16B
  7-day net outflow — the window includes the theft itself, so not comparable with the bar; not used. Nothing
  found from Nansen/CryptoQuant after the restart.
- Stolen BTC: Elliptic (Nov 4 09:15 UTC) — 18,270 BTC unmoved in 19 addresses (agrees with the on-chain read);
  ~215 BTC (Nov 3) and ~470 BTC (Nov 4) converted from other stolen assets moved to new addresses; ~33 BTC coinjoined.
- Fed: CME December hike ~82% Nov 4 (FXStreet; spread 73–85% across press by timestamp). No Fed speaker Nov 3–4.
- ISM services Oct: 54.5, prices 73.0 (74.0), employment 51.4 — Trading Economics, ismworld.org blocked.
- Brent: Nov 2 **104.77** (−8.66, Reuters/Globe and Mail) — the Nov 4 pass's ~$111.20 was wrong and is replaced;
  Nov 3 103.60; Nov 4 ~94.66 intraday, no settle at this read; Oct 30 ≈ 113.43 derived (not found directly).
- Dollar: ICE DXY ~101.49 Nov 4, lowest since Sep 30 (press); broad index 121.67 vs 200d 119.52 (Oct 30, FRED) —
  still above. Credit: HY OAS **3.40%** Nov 3 (3.14 Oct 28, 3.26 Oct 29; FRED), above its 200d 2.89 — the old
  "richest decile" phrase was dropped as no longer checked. Recession odds: nothing newer than Oct 29 found; row
  unchanged. Trade: nothing since Oct 29; a Section 301 shipbuilding suspension lapsing Nov 10 is one snippet,
  not added.
- Refunding (P, treasury.gov sb0678): $125B, sizes kept "for the next several quarters", buybacks up to $70B
  liquidity + $25B cash management — as the pass had it.
- BTC bounce: Bitfinex "mainly short covering, with fresh spot buyers absent"; ~$307M BTC shorts liquidated
  (CoinGlass via press). Nov 3 ETF −$115.56M (SoSoValue site via press) = Farside −115.6.

**What this does to the recommendation.** Nothing deployable changed; it got cleaner. The trigger now reads 1 of 3
on the published arbiter itself, not only by hand. The counter-scenario ledger gained two small items against
(spreads +26bp in a week, December hike ~82%) and one qualifier on the for side (the bounce was a squeeze). Not
enough to move a number that moves only on a marker. Remaining owner items: downside marker, leg-2 form.

**Edited:** `scripts/build_data.py`, `scripts/test_build_data.py`, `index.html` (`aum` dropped from the macro
string; EN `th_p`, `bs_n`, `bs` etf tip, `trig_n`, `trig[1].d`, `trig[3].d`, `mac` Fed / US dollar / Credit / ETF /
Geopolitics / Catalyst / Events / Equities; PT/ES mirrored by a sonnet agent, numbers checked line-by-line by a
digit-multiset script, 0 mismatches; `node --check` on the page script), `MAINTENANCE.md`.

## 2026-11-04 — Research pass + the Nov 2 adjudication (run two days late): Binance restart and proof of reserves landed, the outflow check stays open to Nov 8; flows −$1.16B in three sessions; 70% held a sixth time

Owner asked to update, search for new information, analyse and give the recommendation. **A research pass**
(`an_asof`, `ev_asof`, `mac_h` → Nov 4) **plus the eleventh adjudication. No threshold, weight, band, window,
falsifier, trigger or `st` changed.** Reads Nov 4, 16:45–17:05 UTC. `data.json` = the Nov 4 06:09 build: on-chain
through Nov 1 (`realized_price`/`puell` Oct 28, `sth_realized_price` Nov 3), macro fresh, ETF frozen at Oct 8,
`stale: ["etf","onchain"]`. Rendered before the edits (en): Too early · 0 of 4 families · 1 of 15 active · 3 partial
(SOPR, hash, resv) · expert 12% / equal 17% · `CORE` 4%, 0 of 8 active — the one ACTIVE is still the frozen ETF figure.
Web research through three sonnet subagents (Binance; macro; flows/calendar); everything marked press below came that way.

**Eleventh adjudication, Nov 2 window: not fired — 2 of 3 as published, 1 of 3 on any working measure.**
- Leg 1: Binance 1w Oct 26–Nov 1 closed **$78,354.00** — fired.
- Leg 2: Nov 1 daily close Coinbase 78,230.55 / Binance 78,354.00 = **−0.1576% raw**; USDT-USD 0.99870 →
  **−0.0276% adjusted**. Weekly mean raw (Oct 26–Nov 1) −0.186%; positive raw closes in the week 0 of 7. **Every form
  misses**, the fifth such window (Sep 14, Oct 5, Oct 12, Oct 19, Nov 2). Tally raw-Sunday 0/11, weekly-mean 0/11,
  any-positive-raw 2/11, adjusted-Sunday 5/11. No owner decision before the window: the pinned raw form stood.
- Leg 3: tftc.io Farside-style table (secondary; farside.co.uk and sosovalue 403): Oct 30 **−643.3** (IBIT −233.7,
  FBTC −201.0, ARKB −129.5, GBTC −53.3, BITB −25.7), Nov 2 **−398.6** (IBIT −405.3), Nov 3 **−115.6**; Oct 26–29
  confirmed (+110.3 / +176.0 / +137.3 / +17.1). The table starts Oct 6; Oct 5 (−90) is from the earlier entries.
  Window Oct 5–30 = −164.2 − 643.3 = **≈ −$0.81B**. Published `etf.d20` still +$1.92B frozen at Oct 8, so the page
  reads it fired. Trailing 20 sessions Oct 7–Nov 3 ≈ **−$1.35B**. **Nov 9 window** (Oct 12–Nov 6) ≈ −$0.64B through
  Nov 3, needs ≈ +$2.14B over Nov 4–6.

**Premium closes since (raw / adjusted):** Oct 30 −0.2434 / **−0.1106** (the widest adjusted close since at least Nov
2025, past Oct 29's −0.047), Oct 31 −0.2037 / −0.0818, Nov 1 −0.1576 / −0.0276, Nov 2 −0.1847 / −0.0227, Nov 3
−0.1512 / −0.0222. **60 negative raw closes Sep 5–Nov 3.** The adjusted gap narrowed once Binance reopened. `cbp`
stays NOT YET, per the Oct 30 ruling: contamination does not lift a row already NOT YET.

**Binance failure-path test (written Oct 30): two of three checks passed, the third open — not closed.**
1. Withdrawals: phased restart from **06:00 UTC Nov 1**, BTC first, USDT on eight networks, all first-phase routes by
   12:36 UTC (bitcoin.com, Bitcoin Magazine). Before the Nov 3 00:00 UTC bar. **Passed.**
2. Proof of reserves: snapshot dated Oct 31 00:00 UTC, zk proof completed **Nov 2**, ten assets incl. BTC and USDT
   "at least 1:1" (Bitcoin Magazine, hngn). Before the Nov 4 00:00 UTC bar, no shortfall reported. **Passed — on press
   only:** binance.com's PoR page rendered blank fields to the fetcher, so no per-asset ratio, attestor or exact hour.
   A second snapshot (more tokens) was scheduled for Nov 4; not found published.
3. Net outflows > $10B in 7 days after the restart: Binance's own figure ≈ **$5.3B net** (withdrawals ~$10.97B,
   deposits ~$5.7B) from early Nov 1 to early Nov 3, hourly deposits above withdrawals by early Nov 3 (hngn);
   DefiLlama $5.8B over one 24h window (Cointelegraph); Bloomberg $4.7B (headline). **Open until ~Nov 8 06:00 UTC.**
   Note the bar is net, not gross — gross withdrawals alone already passed $10B.
Also: replacement of stolen assets 90 / 95 / 98% in successive Binance statements, gap unexplained; SAFU ~15,000 →
~7,500 BTC, pledged back to $1B; ~$2.8B frozen (Chainalysis, Nov 3); FBI attribution to North Korea Oct 31. No other
exchange halt, depeg or >$500M exploit found (searched, not exhaustive).

**Read on-chain (mempool.space, Nov 4 ~17:00 UTC).** Walked every spend from root `bc1q0mtc…2mnm`: 30 addresses,
**19 leaves, 18,270.20 BTC, none spent, nothing in the mempool** — unchanged since Oct 30. Standing reads: `3GPnJf…`
204 txs, balance 0, last Oct 7; `bc1qazcm76…` 94,643.49 and `bc1qa5wkga…` 69,370.18, unchanged.

**Tape (Binance).** Daily closes Oct 30–Nov 3: 77,368.77 / 77,582.02 / 78,354.00 / 76,816.00 / 77,453.86. Nov 4:
low **75,736.38** at 03:00 UTC — under the Oct 30 low (76,325.98) and level with the STH cost basis (75,757, Nov 3),
above the Sep 15 low (74,968); then **81,196.01** in the 15:00 UTC hour (3,942 BTC, the largest hour read), ~80,670 at
16:45. The move started in the 14:00 hour, before ISM services (15:00 UTC); it coincided with a US equity rally after
the midterms (Dow +2.9% midday, press) and an ~8% intraday fall in Brent. **No BTC-specific headline found; the
coincidence is recorded, not a cause.** Liquidations ~$378M of shorts in one hour (CoinGlass via crypto.news).
F&G (alternative.me, direct): Nov 4 34, Nov 3 26, Nov 2 37, Nov 1 34, Oct 30–31 30.

**Funding (last / 7d, %/8h; 0 negative prints of 21 on every series):** Binance USDT +0.0100 / +0.0089, COIN-M
+0.0100 / +0.0095; Bybit linear +0.0100 / +0.0077, inverse +0.0014 / +0.0088; OKX USDT +0.0100 / +0.0091, USD
+0.0100 / +0.0098. **No capitulation in funding on any venue**, through the theft and the restart. Binance OI
94.8–99.0K BTC over 8 days, no flush. Context only (§5).

**`lth` — new low, faster.** BGeometrics 16,254,878.58 (Nov 3): 7d −106,886, **30d −296,031**, −3.58% from the
Jul 24 record, 354,424 under the Aug 11 trough. Nov 1 → Nov 3 −71,906 in two days. **Not a record:** the free window's
most negative 30-day change is −1,086,391 (Nov 25, 2025) and its largest one-day drop −535,874 (Nov 21, 2025).
**Hypothesis, not measured:** part of Nov 2–3 is coin-age reset from Binance moving its own long-held reserves during
the restart (the 18,270 stolen BTC already left on Oct 29–30). It would make the row event-contaminated, but the
convention would lift it to PARTIAL and the row was NOT YET for weeks before the event — the same reasoning that kept
`cbp` NOT YET on Oct 30. Stays NOT YET. Testing the hypothesis needs Binance-labelled outputs by coin age; not done.

**`hash`:** 30d/60d 1,043.6 / 994.2 EH/s = **+4.97%** (Nov 4), Up since Sep 1 (~65 days). Stays PARTIAL (Oct 6 call).
Next retarget ~Nov 13 ~06:30 UTC, est **−3.12%** at 40.8% of the epoch (was −4.43% at 6.3%); `EVENTS.retarget5`
time and text updated.

**On-chain (data.json):** SOPR **0.9938** (Nov 1) — PARTIAL, 0.004 above the 0.99 ACTIVE bar, the marginal row per
§5; Puell 1.05 (Oct 28), no longer marginal; STH MVRV 1.031 (Nov 1), spot ~1.06; MVRV-Z 0.79; NUPL 0.31.

**Strategy (EDGAR, read by the subagent from data.sec.gov):** Oct 26 8-K — nothing bought or sold, $204.9M STRC
bought back, 848,517 BTC. **Nov 2 8-K — 811 BTC for $65.5M at $80,846**, funded by $164.0M of MSTR ATM; $208.2M STRC
bought back; **849,327 BTC**, average $75,451; USD Reserve $4.79B. STRC daily dividends from Nov 1. Buying, not
selling: the gate's Strategy-specific mechanism stays de-armed.

**Macro (primary where marked).** Rates (FRED / Treasury par curve): 10y 4.94 / 4.91 / 4.95 (Oct 30, Nov 2, Nov 3),
2y 4.56 / 4.59 / 4.61, real 10y 2.60 / 2.62 (Nov 3 n/a). Refunding Nov 4 (treasury.gov): $125B, sizes unchanged and
guided unchanged "for the next several quarters"; **liquidity-support buybacks up to $70B** this quarter (prior up to
$38B, secondary) plus $25B cash management. ISM manufacturing 55.5 (Sep 54.5), prices 75.2 (press; ISM pages 403/404);
ISM services 54.5 vs 54.9 (press, title only). December hike ~75–81% on CME (Nov 3, press; 71–73% ~Oct 30); Musalem
Oct 30 "a rate hike is needed soon" (headline). No post-midterm odds found. Claims 194K (Oct 24, FRED). Payrolls Nov 6
13:30 UTC, consensus ~59–100K (press); CPI Nov 10 (bls.gov). Midterms: Democrats projected to win House and Senate
(CBS live blog, press); NYDIG before the vote: a Democratic Senate makes CLARITY unlikely next Congress — regulation is
not a checklist input. Brent 111.20 (Nov 2) and 103.60 (Nov 3), sources not reconciling on daily changes; Oct 30
settle not found; >8% down intraday Nov 4 (CNBC). Equities (FRED): S&P 7,580.07 / 7,541.40 / 7,568.92, Nasdaq
25,437.00 / 25,164.36 / 25,372.01 (Oct 30, Nov 2, Nov 3). Broad dollar 121.67 (Oct 30, FRED); DXY −0.39% Nov 4 (press).

**Polymarket — read directly this time.** The Gamma host resolved natively today (it did not on Oct 30), so no
`--resolve` override was needed. Event `what-price-will-bitcoin-hit-before-2027`, open contracts, `outcomePrices`
mid, ~17:00 UTC Nov 4, **after** the 15:00 squeeze: ↓$70K **31.5** (50.5 Oct 30), ↓$65K 19.5, ↓$60K **13.5** (18.5),
↓$55K **7.5** (10.5), ↓$50K 6.5, ↓$45K 2.75, ↓$40K 2.65; ↑$90K **42.5** (31.5), ↑$95K 22.5, ↑$100K 14.5. No-new-low ≈
100 − (7.5 + 0.56 × 6.0) ≈ **~89.1%** (85.0 Oct 30); gap ~19 points. A same-day read straight after a 6% move: the
read is dated to the hour for that reason.

**The 70%: held, a sixth time.** No pre-registered marker at stake: the owner did not adopt the Oct 30 downside
marker (default: none), and the week closed $78,354, above the ~$75.9K it would have used. For, since Oct 30: no
failure at the restart (checks 1–2), stolen BTC unspent, Strategy buying, funding positive on six venues, Brent
~$117 → $103.60, 10y 4.98 → 4.91–4.95 / real 2.63 → 2.62, refunding buybacks roughly doubled, market no-new-low 85 →
~89%. Against: ETF −$1.16B in three sessions and the trailing four weeks ≈ −$1.35B; LTH −296K on 30 days; 60 negative
premium closes with the adjusted form at its widest on Oct 30; December hike ~75–81%; the Nov 4 low at $75,736, the
lowest print since Sep 15. **Two-sided, and the number does not move on a ledger alone** (same rule as Oct 22, Oct 29,
Oct 30). Why this could be wrong: six consecutive holds is the pattern of a number that is no longer being tested;
the flow and holder legs — the two that the Sep 21 raise leaned on least — are the ones deteriorating; and the only
downside marker is a lower low under $57,800, which makes the probability structurally slow to fall. A prospective
downside marker remains the owner's to adopt; none was written in this pass, because writing one on the day price
printed its lowest since Sep 15 and then rallied 7% would be choosing it while looking at the answer.

**Recommendation.** Stage TOO EARLY; nothing deployed; bands unchanged ($52–57K probe 20%, $44–50K core 45%, $38–44K
capitulation 35%, un-gated on the catalyst). Deploy trigger not fired at Nov 2; at Nov 9 the flow leg needs ~+$2.1B in
three sessions and the premium a positive raw close from −0.15%. Failure-path check 3 closes ~Nov 8.

**Edited.** EN by script (39 exact-substring replacements, each asserted unique in the EN block) + `ev.retarget5`
and `EVENTS.retarget5.tm`; PT/ES mirrored by a sonnet agent against a digit-run checker: `an_asof`, `ev_asof`,
`mac_h`, `th_p` (new Nov 4 paragraph; adjudication sentences; "marginal readings only" → SOPR only; week 55 → 56),
`trig_n`, `trig[0..3]`, `fal[5]`, `cvp[3]`, `bs` hash / lth / cbp, `mac` Fed / Rates / Liquidity / ETF / Geopolitics /
Catalyst / Strategy / Events / Equities, `ev.anthropic` (S-1/A No. 1 filed Nov 2, retail brokers named, still no
range or date), `ev.retarget5`. **Not re-read:** `mac` Dollar, Credit, Recession (odds dated Oct 29), Trade; `resv`
(Sep 26, dated). README / og-card left dated (stage and bands unchanged). SpaceX lock-up row still withheld.
**Verified after the edits:** PT/ES 40 replacements each; digit-run checker clean on every edited key; parity 187/187,
events ids match, no `EVENTS` row without text; rendered en/pt/es with headless Chrome (`--lang`), **0 console lines
×3**: Too early · 0 of 4 families · 1 of 15 active · 3 partial · expert 12% / equal 17% — unchanged from before the
edits, as expected for a pass that moved no `st`.

---

## 2026-10-30 — Research pass after the Binance theft: the second crypto-native catalyst fired on the exploit leg, the capitulation gate opened, bands unchanged, 70% held a fifth time, failure-path test written down

Owner asked to update, search for new information, redo the analysis and the calendar, and give the new
recommendation. **A research pass** (`an_asof`, `ev_asof`, `mac_h` → Oct 30). **No threshold, weight, band, window,
falsifier, trigger or `st` changed.** Reads Oct 30, 18:00–18:30 UTC. Not an adjudication: the next is Nov 2.
`data.json` = the Oct 30 06:11 build: on-chain through Oct 23 (`sth_realized_price` Oct 29), macro fresh, ETF frozen
at Oct 8, `stale: ["etf","onchain"]`. Rendered before the edits (scratch copy, en): Too early · 0 of 4 families · 1
of 15 active · 3 partial · expert 12% / equal 17%, with the third partial SOPR on a week-old 1.0026 and the one
ACTIVE the frozen ETF figure; 0 of 15 · 3 partial · expert 7 / equal 10% on the hand ETF figure, from `BS_W`.

**The event.** Oct 29 from ~20:20 UTC: unauthorized withdrawals from Binance. Size: Chainalysis $5.912B, Binance
~$6.3B, TRM $6.36B. TraderTraitor (TRM, Chainalysis, via press). Compromised engineer's laptop, EIP-7702 delegation
"did not pass through our normal approval controls" (Teng, via Cointelegraph live blog). Binance: >$6.34B of company
funds reserved, ~$5B already held in matching tokens, ~$3B frozen at issuers (Tether, Circle), every loss covered
from SAFU plus company funds, no private-key leak, withdrawals paused (restart estimate 48h → 45h → **40h at 14:34
UTC Oct 30 ≈ Nov 1 06:30 UTC**), full proof of reserves by Monday. Deposits: suspended 00:07 UTC, reported normal
later. Liquidations $1.49–1.57B across crypto (CoinGlass via press; BTC $468–502M). All Binance statements read
through press, none at a Binance primary. **CNBC's "Why bitcoin held up better" returned 403, not read.** The CoinDesk
"Polymarket suspended international trading" item came through the research subagent and two searches did not
confirm it; not used.

**Read on-chain (mempool.space, 18:19 UTC), not from press:** root `bc1q0mtc2f5agpkvlq6hhahmfr3hlr55kyfjhl2mnm`
received 18,270.20 BTC and spent it through 10 intermediates into **19 wallets (17 × 1,000, 832.5, 437.7), sum
18,270.20, none spent, nothing in the mempool.** A first trace found 16 wallets because its transaction de-duplication skipped
spends seen before their sender was known; the second walked every spend and closes the sum. Stolen, not swapped, so nothing here is frozen. Attribution
of the root to the hack rests on CoinDesk. Binance has not said it will buy or sell BTC; it is buying altcoins to
match stolen quantities (Yi He, press).

**Tape (Binance).** Oct 29 hourly: 20:00 O 80,848 L 78,297, 4,134 BTC, the largest hour of the two days; low 77,910 at
23:00; close **77,991.89**, lowest close since Sep 17 ($76,417). Oct 30: low **76,500.11** ~02:00, 77,112 at 18:03 UTC.
Sep 15 low 74,968 and Sep 7–13 weekly close 76,842 not breached. −11.8% from the Sep 21 peak; 36.8% of the
57,800 → 87,396 rally retraced at the low; +33.4% over the cycle low; −38.9% from the ATH, week 55.6. F&G 51 → **30**.
SMA 20/50/100/200: 81,702 / 81,937 / 76,083 / 73,147. Realized Price 53,704 (Oct 23), 200W MA 67,301, STH cost basis
75,903 (Oct 29), spot STH MVRV 1.02.

**Funding, per the standing multi-venue read (last / 7d, %/8h):** Binance USDT +0.0100 / +0.0067 (0 of 21 negative),
COIN-M +0.0100 / +0.0092; Bybit linear +0.0100 / +0.0063, inverse +0.0100 / +0.0091; OKX USDT +0.0100 / +0.0080, USD
+0.0100 / +0.0098. **No capitulation in funding on any venue.** Binance OI 98.2K → 95.4K BTC over ~3 days: a small
reduction. Hyperliquid and Deribit not read.

**Standing address read.** `3GPnJf…` 204 txs, 11,566.66 received, balance 0, last Oct 7: nothing new.
`bc1qazcm…` 94,643.49, `bc1qa5wkga…` 69,370.18: balances unchanged, only dust-sized txs Oct 25–26.

**Premium.** Oct 29 raw **−0.2713%** (Coinbase 77,780.33 / Binance 77,991.89), the widest in the Coinbase candles read
(from Nov 15, 2025; prior −0.2294% Feb 4, 2026); USDT 0.99776, the lowest close of that span. Adjusted **−0.0474%**,
the widest of the same span (prior −0.0354% Mar 23); Oct 30 in progress −0.1959% / −0.0740% at 18:03 UTC. 55 negative
raw closes Sep 5–Oct 29. **Binance's withdrawals being paused contaminates this measure**, since Binance is its second
leg. Bitstamp's Oct 29 close (77,792.67) sits with Coinbase, so the gap is Binance against USD venues, mostly but not
entirely USDT. The row stays NOT YET: the event-contamination convention (§2b) scores PARTIAL when an event moved the
series, but this row was already NOT YET for 54 closes before it, and lifting it to PARTIAL on a widening would be
backwards. **For Nov 2:** the Nov 1 close sits ~17.5 hours after the target restart.

**ETF, by hand (tftc.io Farside-style table, data through Oct 29; farside.co.uk 403):** Oct 26 +110.3, Oct 27 +176.0,
Oct 28 +137.3, Oct 29 **+17.1** (IBIT 12.8). Sessions Oct 5–29 (19) = **−$164.2M**. Leg 3 at the Nov 2 window would need
**+$1,664M on Oct 30**, the largest day of 2026 being +$999M. Oct 30 unpublished. The published `etf.d20` is +$1.92B,
22 sessions old, and is the page's only ACTIVE.

**Catalyst: fired, on the exploit leg; not a solvency event as of Oct 30.** MAINTENANCE §2 and §3 and the `mac` row
define it as exchange failure, stablecoin depeg or >$500M exploit. ~$6B clears that by an order of magnitude. Binance's
coverage does not un-fire it: softening the bar after seeing the case is the retro-edit §2b forbids. Bitget (Sep 24)
stated two findings under its bar, and this entry keeps the same two.

**Gate: open, and a doc-sync finding.** §3 says the $38–44K tranche "becomes actionable". `lad[2].c` had said since
July that the gate "still needs an accelerating, forced sale plus funding z < −2", the Strategy-specific arming of Jul
24, while `th_p`, the `mac` row and §3 use the plain catalyst bar: two live specs for one gate, as with falsifier #6 on
Aug 21. **The published bar was applied**; choosing the stricter one in the pass where it would keep the gate shut
would be the motivated edit. The stricter wording's non-met state is stated in `lad[2].c`. **Practical effect today:
none.** The tranche is ~45–50% under spot, and the bands did not move.

**Event study (run Oct 30, daily Bitstamp closes on every event, for one index; base = close before day 0; the Oct 28
base is Bitstamp 81,250, against Binance's 81,343.50).** z = 90-day low ÷ (trailing 90-day daily σ × √90). pct = rank
of that low (or d30) among same-length windows within ±365 days.

| Event | day 0 | d30 % (pct) | 90-day low % (day) | pct | z |
|---|---|---|---|---|---|
| Mt. Gox halt | 2014-02-07 | −16.2 (28) | −55.5 (63) | 19 | −0.64 |
| Mt. Gox bankruptcy | 2014-02-24 | −4.7 (49) | −44.3 (46) | 43 | −0.60 |
| Bitstamp 19K BTC | 2015-01-05 | −14.0 (29) | −42.3 (9) | 30 | −1.32 |
| Bitfinex 120K BTC | 2016-08-02 | −5.8 (16) | −23.3 (0) | 19 | −0.75 |
| Coincheck $530M | 2018-01-26 | −14.0 (23) | −46.9 (11) | 18 | −0.78 |
| Binance 7K BTC | 2019-05-07 | +37.3 (93) | −0.5 (1) | 98 | −0.02 |
| Ronin $620M | 2022-03-23 | −6.3 (42) | −58.5 (87) | 3 | −1.74 |
| Luna/UST | 2022-05-09 | −11.3 (30) | −48.3 (40) | 9 | −1.52 |
| FTX halt | 2022-11-08 | −16.3 (17) | −24.8 (13) | 29 | −0.96 |
| Bybit $1.46B | 2025-02-21 | −12.5 (14) | −24.3 (45) | 32 | −1.16 |

Today: trailing σ 1.99%/day, σ₉₀ 18.8%. **A new low needs −28.9% from the base = z −1.53.** Median z −0.78 / −0.96 →
**$69,385 / $66,547**. Ronin is the only event past −1.53, and its low (day 87) is Luna's; Luna itself sits on the line.
About 10.9% of all 90-day windows in the sample reach z −1.53 with no event selected. **What the study supports:** a
downward tilt, not a new low. d30 is negative in 9 of 10, median about −12%; mean ranks 34 (d30) and 30 (low) against a
null of 50 with se ~9, so ~−1.8 sd, weak. **What it does not support:** the failure-path claim on its own terms. The
failures (Mt. Gox ×2, Luna, FTX) are not visibly deeper in z than the thefts: N = 4 and 6, with very different
volatility regimes. The failure path is treated as worse on mechanism (loss of custody and a cascade of forced sellers),
not on this table. Mechanical, not levels to plan on. The script and price cache were scratch files, deleted; the
study rebuilds from public Bitstamp closes.

**The 70%: held, a fifth time, and this is the hardest of the five.** Against, new since Oct 29: the theft itself; the
widest raw and adjusted premium; LTH new low **16,338,734 (Oct 29)**, 7d −29,657, 30d −144,684 (−183,244 Oct 27, the
base rolled, not an improvement); hot GDP; Brent ~$117 (press); Alphabet −13%, Nasdaq −1.4% (FRED 26,184.72), Intel −26%
premarket (press); F&G 30. For: 10y 5.05 → **4.98**, 2y 4.67 → 4.61, real 2.67 → **2.63** (Oct 29, Treasury); four ETF
inflow sessions, +$440.7M; S&P only −0.3% (7,720.39, FRED); funding positive everywhere; stolen BTC unspent. Why not cut:
(1) the shock is the kind the catalyst tip named as cascading, and it has not cascaded; (2) the study puts a covered
theft well short of the 30% this report already gives a new low; (3) the deciding facts land within about three days, and a
same-day move is not evidence (§5). Why this could be wrong: the study is N = 10 across regimes, the tilt is downward,
and five holds on worsening ledgers is itself a pattern to distrust. **Market read:** Polymarket's host does not
resolve here and the `--resolve` route in MAINTENANCE §2 was denied by the session's permission classifier, so it was
not worked around in the session. **The owner ran the read at ~19:00 UTC** (Gamma, open contracts, mid `outcomePrices`):
↓$70K **50.5** (34.5 Oct 29), ↓$65K 30.5 (20.5), ↓$60K **18.5** (15.5), ↓$55K **10.5** (9.5), ↓$50K 7.5, ↓$45K 4.55, ↓$40K 2.75;
↑$90K **31.5** (45.5), ↑$95K 17.5 (26.5), ↑$100K 11.5 (17.5). No-new-low ≈ 100 − (10.5 + 0.56 × 8.0) ≈ **~85.0%** (87.1 Oct 29), gap
~15 points. It fits the study: about even on a dip to $70K, little move at the cycle low. Volume not read; the first
commit of this pass labelled the card stale, and a second replaced that with this read.

**Failure-path test, written Oct 30 before either date.** Re-score the 70% at the next read, with no automatic number
and no capital effect, if any one holds:
1. BTC or USDT withdrawals not open by **Nov 3 00:00 UTC**, ~41 hours past the target;
2. no proof of reserves published by **Nov 4 00:00 UTC**, or one showing a shortfall;
3. Binance net outflows over **$10B in the 7 days after the restart** on a public tracker. The bar is judged: Binance
   took ~$6B net in 72 hours in Dec 2022 and did not fail (from memory, not opened).

Absent all three by Nov 10 the event is logged as a covered exploit. A sale from the 19 wallets is logged by amount
and date but does not re-score: stolen coins moving is expected laundering (Bybit's unit took ~10 days to swap, CoinDesk).

**Open for the owner, in the order they expire (defaults stand if nothing is said).**
1. **Downside marker before Mon Nov 2 00:00 UTC.** The Oct 29 entry named one and did not adopt it. **Assistant's
   recommendation: adopt a weekly close under the STH cost basis (~$75.9K) → cut to ~60%.** $76,842 is 0.3% away and
   would fire on noise. Written on Oct 30 with the weekly close two days out, it is prospective but close to the
   answer, and that is disclosed here. **Default: not adopted, no marker at stake on Nov 2.**
2. Leg-2 form for Nov 2. **Default: the pinned raw Sunday close.**
3. ETF source, open since Oct 11. **Default: by hand, and the page keeps showing the frozen ACTIVE.**

**Strategy.** Q3 8-K (EDGAR, read directly): 848,517 BTC (Oct 25), average $75,446; net income $19.53B; USD Reserve
$4.83B, ~3.4 years; **Q3 sold 5,552 BTC at an average $62,780**, $239.9M to dividends and $108.6M to STRC; Q2 sold 1,395
at $59,663; YTD ~$431.8M, which equals the two carrying values. The $62,780 average fits the Jul–Aug prices already
logged; the weekly 8-Ks were **not** summed to 5,552. Spot is ~2% over average cost. Call (Motley Fool transcript, 100K
of 116K characters read by the subagent): Le "a fraction of the Bitcoin we hold"; Saylor "entering a bull market". MSCI
list Nov 11: still unpublished; the $2.8B estimate still dates from 2025 and an exclusion does not force BTC sales
(DL News via TechFlow, Oct 29). Coinbase Q3 (8-K deck): revenue $1,215.6M, flat q/q, −35% y/y; net income $718.7M.

**Macro (press unless stated).** Q3 GDP advance 3.4% vs 3.1% (Yahoo) or 3.2% (FXStreet); September PCE 3.6% / core 3.1% y/y,
core +0.3% m/m, in line; bea.gov 404. ECB hold 2.50%, hike discussed; BoJ hold 1.25%, 8–1. December Fed ~21bp priced
(FXStreet, Oct 28). Claims for the week of Oct 24 not found. Brent $115.32 Oct 28, $114.88 Oct 29, ~$117.19, high $117.84
Oct 30 (headlines). S&P 7,743.98 → 7,720.39, Nasdaq 26,549.85 → 26,184.72 (FRED, Oct 28 → 29); a conflicting quote
board of 7,558 in a Yahoo live blog was not used. Oct 30 closes not in. Deribit Oct 30: ~$10.9B, max pain $78,000, settled
$78,119.01 (secondary). Next: Nov 27 $3.55B, Dec 25 $10.54B, max pain $75K (secondary).

**IPO test (Oct 29 entry) unchanged.** The theft lands before the Nov 10–25 window, so condition 3 does not catch it,
and any November fall will carry a second confound. Anthropic retail tranche 15–20% "under consideration" (Bloomberg via
The Next Web, Oct 28): recorded as reported, not announced, and per the test it changes nothing.

**Recommendation.** Stage TOO EARLY; nothing deployed; bands unchanged ($52–57K probe 20%, $44–50K core 45%, $38–44K
capitulation 35%, the last now un-gated on the catalyst). The deploy trigger is expected to miss on Nov 2: leg 1 fires,
leg 3 needs +$1.66B in one session, leg 2 needs a positive raw close from −0.2%.

**Edited.** EN by script (47 exact-substring replacements, each asserted unique in the EN block), PT/ES mirrored by a
sonnet agent against a digit-run checker: `an_asof`, `ev_asof`, `mac_h`, `th_p`, `trig_n`, `trig[0..3]`, `cvp[3]`, `bs`
hash / lth / cbp, `lad[2]`, `mac` Fed / Rates / ETF / Recession / Trade / Geopolitics / Catalyst / Strategy / Events /
Equities, `ev.anthropic`. `EVENTS` 68 → 73: `binance_wd` (Nov 1 ~06:30 UTC), `binance_por` (Nov 2), `ism_mfg` (Nov 2,
`'d'`), `retarget5` (Nov 13, est −4.43% at 6.3%), `nvda_q3` (Nov 17, via search). Dates re-checked at publisher through
the subagent: BLS, BEA, FOMC. **Corrected from the Oct 29 text:** the Oct 29 retarget landed +5.54%, not the +5.86%
estimate; "credit spreads near two-year lows" was stale (HY 3.14 against a 2.59–4.61 range). **Left:** README and og-card
(dated; bands unchanged); `mac` liquidity, dollar and credit tails; the Recession row's odds, dated Oct 29; `resv`
(Sep 26, dated). SpaceX lock-up row still withheld.

---

## 2026-10-29 — IPO event study (seven mega-IPOs): no consistent BTC effect; Anthropic roadshow and Nasdaq-100 fast entry added to `EVENTS`; an IPO-drain test pre-registered for Nov 10–25

Owner asked how the Anthropic IPO could hit BTC, how it compares with SpaceX, when an IPO-driven fall would
come and when this period's low would print. **No reading, threshold, band, trigger, falsifier or the ~70%
changed.** Calendar edits only, plus a test written down before the event. Disclosure given to the owner: the
assistant is built by Anthropic, so the answer rests on measured data and cited sources.

**Event study (measured, daily closes; Bitstamp before Binance's history, Binance after).** Day 0 = first
trading day. Each window's return is ranked against every same-length window within ±365 days of the IPO
(percentile; 50 = an ordinary window of that year).

| IPO (day 0) | $B | pre-14 % (pct) | pre-6 % (pct) | day 0 % | post-7 % (pct) | post-30 % (pct) | low in [−30, +30] |
|---|---|---|---|---|---|---|---|
| Facebook 2012-05-18 | 16 | −1.0 (33) | +1.4 (43) | +1.0 | +1.2 (40) | +23.3 (64) | day −8 (−3.0%) |
| Alibaba 2014-09-19 | 25 | −11.0 (21) | −10.5 (11) | −6.9 | −5.0 (31) | −8.8 (39) | day +16 (−23.9%) |
| Uber 2019-05-10 | 8.1 | +16.8 (88) | +7.6 (81) | +2.6 | +18.5 (94) | +22.9 (80) | day −29 (−19.2%) |
| Aramco 2019-12-11 | 25.6 | −3.8 (24) | +0.4 (47) | −0.2 | +0.7 (46) | +13.5 (58) | day +6 (−8.3%) |
| Rivian 2021-11-10 | 13.7 | +14.6 (83) | +6.4 (77) | −3.1 | −9.9 (15) | −29.6 (6) | day +30 (−29.6%) |
| Arm 2023-09-14 | 4.9 | +1.1 (52) | −0.1 (45) | +1.1 | +1.3 (56) | +2.4 (47) | day −3 (−4.0%) |
| SpaceX 2026-06-12 | 75 | −13.4 (6) | +4.2 (84) | −0.1 | −0.1 (51) | +0.2 (50) | day +18 (−7.9%) |

Pre-14 ranks average ~44 (null 50 ± ~11 for n = 7): −0.55 sd, nothing. Post-30 ranks average ~49. The local
low lands anywhere from day −29 to day +30. **Finding: no consistent IPO effect on BTC, before or after.** The
one large pre-listing fall is SpaceX, which carries its own confounds (below). The study script and price cache
were scratch files, deleted after use; the study can be rebuilt from public Bitstamp/Binance daily closes. No
academic BTC–IPO study was found (research subagent).

**SpaceX path, Binance closes:** public S-1 May 20 $77,552 → May 31 $73,674 → Jun 3 $64,143 → Jun 6 **$60,885**
(−21.5% from the S-1, nearly all Jun 1–6) → pricing Jun 11 $63,626 → debut Jun 12 $63,580 → Jun 15 $66,329 →
Nasdaq-100 add announced Jun 26 $60,097 → lowest close Jun 30 **$58,625** (intraday cycle low $57,800 Jul 1) →
index buy at the Jul 6 close $64,042. Two legs: one into the roadshow, then one ~18 days after listing, before
the index buy. Confounds in the first leg: Mt. Gox moved 10,422 BTC Jun 3, ~$1.86B liquidated in 72 hours,
spot ETFs −$2.4B in May and −$4.5B in June. SpaceX retail allocation was 20–30%, the most direct crypto
channel. BNP Paribas (Fortune, Jun 7), before the IPO: "Selling flows in recent winners and levered products
from retail to invest in SpaceX could be very large."

**Anthropic, as known Oct 29.**
- Read at EDGAR by the research subagent, not re-opened in the main context: public S-1 Oct 26; Nasdaq "ANT";
  22 underwriters led by Goldman Sachs and Morgan Stanley; size, range and valuation blank; primary and
  secondary shares; 180-day lock-up with staggered early releases from the first trading day; Class F holds a
  fixed 50.1% of votes; a European retail offering, no US retail allocation announced.
- Press only, and the sources disagree:
  - marketing from the week of Nov 9 (Bloomberg Oct 19, via secondary coverage);
  - pricing or first trade Nov 19–20, Nov 24, or "before Thanksgiving" (Nov 26);
  - size ~$100B ("match or beat SpaceX"), valuation $1.5–2T.
- Derived: the public S-1 has to be out 15 days before the roadshow, so Nov 10 is the earliest start.
  - Nasdaq-100 fast entry (rule effective May 1, 2026; secondary coverage, rule text not opened): a top-40 new
    listing joins after 15 trading days.
  - Counted with the debut as day 1 and Thanksgiving closed, a debut Nov 19 → index buy at the Dec 10 close;
    a debut Nov 25 → Dec 16.
  - The SpaceX count checks: Jun 12 → the Jul 6 close is 15 trading days, with Jun 19 and Jul 3 closed.
- S&P 500 kept its 12-month seasoning and positive-earnings rules, so it cannot add Anthropic before ~Nov 2027.

**Commentary, Oct 27–28 (press).** On the drain side, K33 (Lunde) says "the uncertainty itself may be enough
to soften BTC performance". On the skeptical side:
- Stormrake: "So far, we are not seeing the same drain on Bitcoin"; ETFs +$301M in the week to Oct 23, +$110M
  on filing day.
- Moon Pursuit: the IPO is either a "redistribution of existing capital or an expansion of overall risk
  appetite".

No source reports actual BTC selling to fund Anthropic allocations. BTC went from $80,151 (Oct 26 close) to
~$81.2K at this read.

**Why the channel is judged weaker than in June (judgment, not measurement).** Institutional allocations get
funded by selling other equities. The route into crypto runs through retail and risk appetite. SpaceX had a
large US retail tranche; Anthropic has announced none. The weakness already present has its own named causes:
four-week ETF flows ≈ −$0.36B, LTH distribution, a hawkish Fed, Brent ~$115. A November fall will therefore be
as hard to attribute as June's was.

**Analog calendar, scenario only (N = 1, not a forecast).** Mapping the SpaceX path onto Anthropic's dates:
- pressure ~Nov 7–12 (overlaps payrolls Nov 6, CPI Nov 10, MSCI list Nov 11);
- rebound into pricing ~Nov 12–20;
- second leg ~Dec 8–15 (overlaps SpaceX's reported main lock-up expiry Dec 8 and FOMC Dec 9);
- depth: SpaceX's −21.5% to −24% from the S-1, applied to ~$80K, gives ~$61–64K. That is a mechanical
  extrapolation and not a level to plan on. It stays above the $52–57K probe band, so the ladder is untouched.

For comparison, Polymarket on Oct 29 priced a 2026 close under $70K at 34.5%, under $65K at 20.5% and under
$60K at 15.5%.

**Pre-registered test (written Oct 29, before the roadshow).** Over **Nov 10–25** (roadshow start → last
reported listing day), an IPO drain on BTC is logged as **evidenced** only if all three hold:
1. Spot BTC ETF net flows over the window are ≤ −$1.0B, by hand from the Farside-style table while the feed
   stays frozen.
2. BTC underperforms the Nasdaq-100 by ≥ 10 points over the window, close to close.
3. No other named shock of comparable size lands in the same window: an exploit > $500M, a Mt. Gox or
   government wallet move > 5,000 BTC, a liquidation cascade > $1.5B in 72 hours, or a hike surprise at a
   scheduled release.

Partial combinations get logged as **not evidenced**, with the legs listed. If the listing date moves, the
window moves with it, from roadshow start to listing day. A US retail tranche, if one is announced, gets
recorded as a fact with its date and **does not change the test**. The result does not feed the checklist,
the trigger, the bands or the ~70%. It only decides whether IPO dates belong on the calendar as risk rows
or as context.

**`EVENTS` (all three languages):**
- `anthropic` re-dated from Nov 23–27 to **Nov 19–25**, undated inside the span (press disagreement made
  explicit); its text now carries the study result next to the SpaceX precedent.
- Added **`anthropic_rs`**, Nov 10–13, undated, `s:'s'`.
- Added **`ndx_ant`**, Dec 10–16, undated, `s:'d'`.
- The `mac` scheduled-events sentence updated to match.
- `ev_asof` left at Oct 29: no other date was re-checked.

**Deliberately not added:** a SpaceX lock-up row. Dec 8 (~798M shares) is still secondary, and the Oct 6
rule stands: open the 424B4 before adding a row.

**Checked:**
- parity 187/187 and `EVENTS` 68/68, via the MAINTENANCE parity snippet;
- digit tokens EN = PT = ES on the three `ev` entries and the `mac` events row;
- headless Chrome render en/pt/es: 0 console lines; the three rows present and sorted (~12 d, ~21 d, ~42 d
  from Oct 29).

**Not verified:**
- Nasdaq's fast-entry rule text;
- any Anthropic date or size (all press);
- SpaceX's roadshow dates (single source);
- the BNP quote beyond the Fortune report.

---

## 2026-10-29 — Research pass + the Oct 26 adjudication (run ~3 days late): the flow leg stops firing on any working measure; 70% held a fourth time on the most one-sided ledger since Sep 17

Owner asked to update, review, search for new information and give the new recommendation. **A research pass**
(`an_asof` → Oct 29): every narrative `mac` row was re-read, including trade, recession, geopolitics and
equities. **No threshold, weight, band, window, falsifier, trigger or `st` changed.** Reads Oct 29
~00:20–02:00 UTC (Oct 28 evening, Brazil), after the Oct 28 FOMC. `data.json` = the Oct 28 19:07 Action build:
on-chain through **Oct 21** (`sth_realized_price` Oct 27; flagged), macro fresh (FRED Oct 23–27, `macro` not in
`stale`), ETF frozen at Oct 8; `stale: ["etf","onchain"]`.

**Pipeline: the Oct 21 FRED fix is confirmed on live data.** Every macro block carries a date after the
maintenance episode except the monthly M2 and the weekly net-liquidity (Oct 21), and `macro` is not in `stale`
— the open "confirm one live run" item in MAINTENANCE §1 is closed. On-chain is 8 days behind and flagged;
nothing to do (provider lag, `merge_latest` behaving as designed).

**Falsifier #6, Oct 26 window (00:15 UTC Monday; run Oct 29): not fired, nothing deployed — 2 of 3 on the
arbiter as published, 1 of 3 on any working measure.** Leg 1: Binance 1w Oct 19–25 closed **$80,154.09** →
fired (lowest weekly close since Sep 7–13's $76,842; not a marker). Leg 2: Oct 25 close, Coinbase 80,053.16 vs
Binance 80,154.09, USDT-USD 0.99866 → **−0.1259% raw / +0.0081% adjusted** → missed on the pinned raw form. Daily
raw Oct 19–25: −0.1229 / −0.1083 / −0.0818 / −0.1338 / −0.1372 / −0.1465 / −0.1259 → weekly mean **−0.122%**;
any-positive-raw **0 of 7**; adjusted-Sunday **fires** — the form split is back after four all-miss windows.
Tally after ten windows: raw-Sunday 0/10, weekly-mean 0/10, any-positive-raw 2/10, adjusted-Sunday **5/10**. No
owner decision before the window, so the pinned raw Sunday close stood. Leg 3: `etf.d20` **+$1.92B frozen**
(Oct 8) → fired as published. By hand (tftc.io Farside-style table, secondary; the sessions Oct 12–16 reproduce
the −$228.6M of the Oct 22 entry): Sep 28–Oct 20 −118.8 (Oct 22 entry) + Oct 21 +528.4 + **Oct 22 −635.5** +
Oct 23 −137.9 → **≈ −$363.8M** for the 20 sessions Sep 28–Oct 23 → missed. Oct 22 is single-source (search
could not corroborate); without it the sum is ≈ +$271.7M — still far under +$1.5B, so the miss does not depend
on it. Oct 26 +110.3 (cryptobriefing/Farside agrees), Oct 27 +176.0 (SoSoValue 175.99 agrees). Oct 23 −137.9
(TokenPost −137.94). Oct 21 +528.4 (tradingnews +524.8). **The Nov 2 window is the 20 sessions Oct 5–30** and
already contains Oct 7–8 (−$731.4M), so leg 3 needs roughly +$2B of new inflow and a working feed.

**The page now overstates the checklist by one ACTIVE.** Rendered (Chrome headless, scratch copy served over
http, en, Oct 28 19:07 `data.json`): **Too early · 0 of 4 families · 1 of 15 active · 2 partial · expert 10% /
equal 13%**. The one ACTIVE is the ETF row on the frozen +$1.92B; on the hand figure the rule (4-week net >
+$1.5B ACTIVE, positive PARTIAL) reads **NOT YET**, which gives **0 of 15 · 2 partial · expert ≈5% (4.5) / equal
≈7% (1 of 15)** from `BS_W`. Partials: Hash Ribbons, reserves/SSR. Funding NOT YET (Binance 7d +0.0062%/8h, 1 of
21 prints negative). Macro composite 1 of 3 (M2 ✓, USD above 200d ✗, real 10y 2.66 vs 2.20 ✗). `CORE` 0%.
`data.json` was not hand-edited. The feed decision (open since Oct 11) is now what keeps the headline correct;
it is put to the owner with two options in the reply, not picked here.

**Tape (Binance).** Week Oct 19–25: O 82,116.00 H 84,898.00 (Oct 21) **L 79,220.74 (Oct 24)** C 80,154.09 — the
low is the lowest since Sep 18 (76,296). Closes Oct 22–28: 81,416.09 / 81,189.43 / 80,888.16 / 80,154.09 /
**80,150.56** (lowest close since Sep 17) / 80,909.77 / 81,343.50; Oct 29 ~81.2K. Closed-day SMA20 81,934 ·
SMA50 81,943 · SMA100 75,969 · SMA200 73,111. F&G 68 (Oct 22) → **51** (Oct 29). Glassnode WOC 43 (Oct 28, own
site): STH cost basis **$75.8K**, True Market Mean $77.9K, densest supply ~$77K; US spot ETF cost basis $81.5K
(search excerpt) — price sits on it.

**Ledger (written before re-reading `th_p`).**
- **Rates — for.** Treasury par: 10y 5.13 (Oct 21) → **4.96 (Oct 22)** → 5.00 / 5.00 / 4.99 → **5.05 (Oct 28)**; 2y
  4.81 → 4.65 → 4.67; real 10y 2.76 → 2.64 → 2.67. The Oct 22 one-day fall (−17bp 10y, −16bp 2y) has **no driver
  identified** — one targeted search found nothing; not attributed by proximity.
- **Fed — flat to against.** FOMC Oct 28 (federalreserve.gov, read directly): held 3.75–4.00%, **10–2, Cook and
  Hammack for +25bp**; "expanding at a strong pace" (Sep: "solid"); "Inflation remains elevated." Whether the
  Sep "timelier return" sentence was dropped is not settled (the two readers disagree) and is not claimed.
  Warsh: no pre-commitment for December (press). Polymarket Gamma Oct 29 ~01:00 UTC, December: +25bp **79.5**,
  hold 17.5, +50bp 2.45 (78.5 / 18.5 on Oct 22). CME FedWatch December hike 86% (CoinDesk, Oct 28) — a different
  basis, not mixed in. The hold was priced (87.5% on Oct 22), so it is not a surprise either way.
- **Data — against (press only).** Claims 194K (Oct 22); flash PMI composite 57.6, manufacturing 56.0 (53-month
  high), selling prices fastest since Aug 2022 (Oct 23); durable goods +1.8% vs ~0.6% (Oct 27); Conference Board
  91.7 vs ~81 (Oct 27), 12-month inflation expectations 5.8%.
- **Oil/geopolitics — against.** Brent futures ~$115.3 Oct 28 (CNBC via search summary; Trading Economics 114.83);
  FRED Brent spot 128.12 (Oct 26) / 123.10 (Oct 27); WSJ-reported plan for renewed US strikes on Iran after the
  Nov 3 midterms; Iran offers Hormuz reopening for lifting the blockade, no deal. OPEC+ Nov 1.
- **ETF — against.** Four-week ≈ −$0.36B through Oct 23 (above). Glassnode: "Most of the October 19 ETF inflow has
  left again"; "over the past two weeks, the funds took in only $67M net".
- **LTH — against.** BGeometrics `long-term-hodler-supply-btc` (one call): new low **16,344,121 on Oct 26**,
  16,361,765 Oct 27; 7d −32,857, **30d −183,244** (−118,516 Oct 20; −50,218 Oct 10); 247,538 under the Aug 11
  trough → NOT YET by the Sep 27 rule.
- **Premium — against on raw, flat adjusted.** 54 negative raw closes Sep 5–Oct 28; widest of the record **−0.1769%
  on Oct 26** (USDT 0.99837), then −0.1465 Oct 24; adjusted range Oct 19–28 −0.014 / +0.008. CryptoQuant's "33
  consecutive days" (Crypto Briefing, Oct 27) is a different index and is not used.
- **Market — against, small.** Polymarket yearly (vol $79.1M), Oct 29 ~01:00 UTC: ↓$70K **34.5** (28.5), ↓$65K 20.5
  (19.5), ↓$60K **15.5** (11.5), ↓$55K 9.5 (9.5), ↓$50K 7.5, ↓$45K 3.95, ↓$40K 3.15; ↑$90K **45.5** (64.5), ↑$95K
  26.5, ↑$100K 17.5. No-new-low ≈ 100 − (9.5 + 0.56 × 6.0) ≈ **~87.1%** (89.4 Oct 22).
- **Supply events — for, small.** Mt. Gox deadline extended to **Oct 31, 2027** (Tokyo District Court, Cointelegraph
  Oct 20; ~34,400 BTC held per Arkham). No exploit > $100M, no depeg, no US-government wallet move found Oct 20–28.
- **Strategy — flat.** Oct 26 8-K (EDGAR, acc. 0001193125-26-431146): **no BTC bought or sold** Oct 19–25, no ATM,
  $204.9M STRC bought back from USD cash; 848,517 BTC (avg $75,446); USD Reserve $4.83B; remaining authorizations
  $956.8M preferred / $1.0B common (the Oct 22 entry's "$2.0B → $3.0B" is the
  authorization; this filing states what remains of it). Oct 28 8-K: daily dividend record dates approved (STRC from Nov 1, others Jan 1, 2027).
  Q3 Oct 29 after the close. MSCI list Nov 11 — Strategy's inclusion still unpublished; the only JPMorgan
  forced-selling estimate found ($2.8B) dates from Nov 2025.
- **Recession — flat.** Polymarket "US recession by end of 2026" 6 / 94 (last 8), Oct 29 — the row's first reading
  since Oct 6 (7.5%).
- **Trade — flat.** No new US tariff action found; IEEPA refunds via CBP; Section 122 appeal pending as of Oct 12
  (trade press).
- **Hash — unchanged, PARTIAL.** mempool.space 3-month daily, 30d/60d 1,025.4 / 984.9 = **+4.11%** (Oct 29);
  next retarget est. **+5.86%, ~18:10 UTC Oct 29** (94.4% through the epoch).
- **Equities — flat.** S&P 7,744 / Nasdaq 26,550 (Oct 28, press; record status unresolved between sources); gold
  ~$4,078.

**The 70%: held, deliberately and not silently.** One for (rates, plus the small Mt. Gox item) against six
(flows, LTH, premium, oil, hot data with a hawkish hold, the market's own read) — the most one-sided ledger since
the Sep 17 pass. Two things were weighed. (1) The leg-3 miss is a *trigger* fact; MAINTENANCE §2b keeps capital and
probability separate, so it does not by itself argue for a cut. (2) The items that worsened are exactly the
ones `th_p` already names as the reason the report sits under the market, and the market — which sees the same
tape — moved only ~2 points. No pre-registered marker was at stake (the only downside marker is a lower low under
$57,800; price is ~40% above it). The report has not moved the number on a ledger alone in either direction since
Sep 21 (Oct 22's mixed ledger did not raise it), and cutting it now, on a ledger, would break that symmetry. The
gap narrows to ~17 points by the market's move alone. **What would justify a prospective cut** — for the owner,
not adopted here: pre-register a downside marker the way the +45.7% one was, e.g. a weekly close under the STH
cost basis (~$75.8K) or under the Sep 7–13 weekly close ($76,842).

**Recommendation unchanged:** stage TOO EARLY, nothing deployed, ladder bands unchanged ($52–57K probe 20%,
$44–50K core 45%, $38–44K capitulation 35% gated). The deploy trigger is further from firing than at any window
since Aug 24: two legs now miss on working measures.

**Facts that could change it, dated.** Oct 29: GDP Q3 advance + September PCE (12:30 UTC), Strategy and Coinbase Q3
after the close, retarget ~18:10 UTC; Oct 30 Deribit expiry (~$10.7–12.2B, max pain ~$78–79K, secondary);
Nov 1 OPEC+; **Nov 2 window** (leg 3 needs ~+$2B; leg 2 needs the Nov 1 raw close > 0); Nov 3 midterms (+ the
reported Iran-strike plan); Nov 6 payrolls; Nov 10 CPI; **Nov 11 MSCI list**; Anthropic pricing reported week of
Nov 23 (S-1 public Oct 26, EDGAR — found via search, not opened).

**Edited.** EN by script (`edit_en.py`, 34 exact-substring replacements, each asserted unique in the EN block),
PT/ES mirrored by a sonnet agent against the digit-token checker: `an_asof`, `ev_asof`, `th_p` (ten windows,
Oct 26 clause, Oct 29 re-score block, "week 55", ~17 points), `trig_n` (status Oct 29: 0 fired · 1 partial · 3 not
fired), `trig[0..3]`, `fal[5]` (tenth adjudication), `cvp[3]`, `mac` Fed / Rates / ETF / Recession / Trade /
Geopolitics / Catalyst / Strategy / Events / Equities (the Fed row's truncated "then Dec 8–9 with one" tail fixed
to "Dec 8–9, with a dot plot"), `bs` hash / lth / cbp, `ev` mtgox / anthropic / retarget4. `EVENTS`: `mtgox`
→ 2027-10-31 `'s'` (it moved; it did not land), `anthropic` → Nov 23–27, `retarget4` `tm` ~18:10 UTC. Staleness
sweep on `12.5%`, `87.5`, `89.4`, forty-seven, ninth, `Oct 26`, `1.72B`, `0.55B`, `78.5`, 18/19/21 points, `Oct
27–28`, Mt. Gox, `Oct 31`, `83–84K`, `week 52` — every remaining hit is dated. **Left:** `bs` `resv` (SSR Sep 26,
dated), `mac` liquidity / dollar / credit narrative tails (their live figures update themselves), README and
og-card ("0%" dated Oct 11; `CORE` still 0%). Not added: a Strategy Q3 event row (it is today).
**Verified:** digit-token checker (working tree vs HEAD, added/removed digit runs per key, EN vs PT vs ES)
ALL PASS on 29 keys; parity 187/187, no BS/EV mismatch, every `EVENTS` id with text; `<b>`/`</b>` balanced in
all three blocks (a stray `</b>` left by the geopolitics-row edit was found by the PT/ES agent and removed in all
three); EN block byte-identical before and after the PT/ES edit (agent's check). Rendered en/pt/es from a scratch
copy (language set by a localStorage shim injected into the copy only): research badge Oct 29 and the ~87.1% /
Nov 2 text present in each; console capture proven by a probe line, 0 other console lines ×3. **Not verified:**
PT/ES prose beyond its numbers — two blocks sampled, not read in full.

---

## 2026-10-22 — Interim check + the Oct 19 adjudication (run ~3 days late): 2 of 3 a ninth time; the flow leg rolls under its bar; FRED's maintenance page published as data

Owner asked to analyse the data, update, search the news and check whether any fact changes the recommendation.
**Not a pass** (`an_asof` stays Oct 11: trade, recession odds and geopolitics `mac` rows were not re-checked) —
the owed Oct 19 adjudication, an interim ledger, and a pipeline fix. **No threshold, weight, band, window,
falsifier, trigger or `st` changed; 70% not re-scored.** Reads Oct 22 ~01:50–02:30 UTC (Oct 21 evening, Brazil).
`data.json` is a local build at 01:54 UTC with the fixed parser: on-chain through **Oct 15**
(`sth_realized_price` Oct 20), macro the 06:14 Oct 21 values (FRED through Oct 19) kept and flagged,
ETF Oct 8 frozen; `stale: ["macro","etf","onchain"]`.

**Pipeline: the Oct 21 19:10 build published FRED's maintenance page as data (commit 9462e60).**
`fredgraph.csv` answered HTTP 200 `text/html` ("Site Maintenance | St. Louis Fed") for every series, with
both the Action's User-Agent and curl's default. `csv.reader` split its
`<link href="…Open+Sans:300,400,700" …>` line into `("<link…:300", "400", …)`, so every macro series got
one observation of 400.0 dated with that fragment: `m2.level` 400, `netliq` −400 (`assets` 0.4 = 400/1000),
rates/OAS/dollar 400 with `yoy`/`w4` null — and `stale` stayed clean because no series was *missing*. Live
for ~7 hours. Fix (`0a61e9c`, pushed before the rest of this entry): `parse_fred_csv` requires `rows[0][1]
== sid` and every date to parse as ISO; otherwise the series is skipped, the stored block is kept and `macro`
is flagged. `data.json` was restored from `5ba30da` and rebuilt live: nine "not a FRED CSV" lines,
`stale` includes `macro`. Regression test `FredMaintenancePage` (fixture = the real page head) fails on the old
parser (1 error, 1 failure) and passes on the new. **Not verified:** the header check against a live CSV —
confirm the next run after FRED returns prints all nine series.

**Falsifier #6, Oct 19 window (00:15 UTC Monday; run Oct 22): 2 of 3 — not fired, nothing deployed.**
Leg 1: Binance 1w Oct 12–18 closed **$82,116.00** → fired. Leg 2: Oct 18 close, Coinbase 82,006.85 vs Binance
82,116.00, USDT-USD 0.99875 → **−0.1329% raw / −0.0079% adjusted** → missed. Daily raw closes Oct 12–18:
−0.1313 / −0.0806 / −0.1417 / −0.1392 / −0.1416 / −0.1385 / −0.1329 → weekly mean **−0.129%**; any-positive-raw
**0 of 7**; adjusted-Sunday miss. Fourth window (Sep 14, Oct 5, Oct 12, Oct 19) in which every form misses;
tally after nine windows raw-Sunday 0/9, weekly-mean 0/9, any-positive-raw 2/9, adjusted-Sunday 4/9. The
script reproduces this log's earlier figures to the fourth decimal (Oct 11 −0.1132, Oct 12–14). Leg 3:
`etf.d20` **+$1.92B frozen** (Oct 8) → fired. By hand, tftc.io Farside-style tables (secondary), September and
October pages: the 20 sessions Sep 11–Oct 8 sum to **+$1,917.6M** — the frozen SoSoValue figure — so the
hand basis matches the arbiter's. 20 sessions Sep 21–Oct 16: Sep 21–30 +2,334.4, Oct 1–16 −617.2 →
**+$1,717.2M** → fired on either figure.

**The flow leg rolls under its bar now.** Oct 19 +526.6 (IBIT +665.2), Oct 20 +23.2; Sep 21 (+999.0) and
Sep 22 (+714.7) left the window → **≈ +$553M through Oct 20**. The Oct 26 window is the 20 sessions Sep 28–
Oct 23; Sep 28–Oct 20 sum to **−$118.8M**, so Oct 21–23 must net **≳ +$1.62B** for leg 3 to fire. Absent that,
Oct 26 reads at most 1 of 3 on the hand basis (2 of 3 only on the frozen figure — the page's live ETF row
still shows +$1.92B ACTIVE, which overstates the checklist by one ACTIVE → PARTIAL on any working feed).
The source decision stays the owner's (open since Oct 11); this entry does not pick one.

**Tape (Binance).** Week Oct 12–18: O 83,773.12 H 84,352 **L 79,800.00 (Oct 15)** C 82,116.00 — the Oct 15 low is
under the Sep 20 low (80,126) and is not a marker (the only downside marker is a lower low under $57,800).
Closes Oct 15–21: 82,245.93 / 81,615.64 / 81,491.04 / 82,116.00 / 81,938.40 / 83,028.15 / **84,093.42**; Oct 22
~83.5K. Closed-day SMA20 83,241 (83,615 five days earlier — falling) · SMA50 81,743 · SMA100 74,832 · SMA200
72,774; 20W 71,578 · 50W 76,584 · 200W 66,847. RSI14 (Wilder) 56.8; 90-day momentum +29.2%. Realised vol
(daily log closes, √365) 10d 24.4% / 30d 22.8% / 90d 37.4% — not the method of the Oct 15 figures, not
comparable to them. F&G 53 → **68** (Oct 15 → Oct 22). Binance OI 93.1K → 98.0K BTC (Oct 15 → 22); account
L/S 1.77 → 1.02. **Funding %/8h, last / 7d avg:** Binance USDT-M +0.0005 / **+0.0061** (0 of 21 negative) ·
COIN-M +0.0045 / +0.0087 · Bybit linear +0.0019 / +0.0057 · inverse +0.0009 / +0.0072 · OKX USDT −0.0047 /
+0.0057 · USD +0.0034 / +0.0077 — leverage rebuilt into the bounce; the live funding row left PARTIAL (rule:
PARTIAL at 7d ≤ +0.003%).

**Readings, rendered** (Chrome headless, scratch copy, en, 01:55 `data.json`): **Too early · 0 of 4 families ·
1 of 15 active · 3 partial · expert 12% / equal 17%** (Oct 15: 4 partial, 16% / 20%); `CORE` **4%, 0 of 8**
(SOPR 0.9992 PARTIAL). The partial that left is funding — rendered with the Oct 15 `data.json` too, and that
render also reads 3 partial, because funding is fetched live at render time. SOPR, Hash Ribbons and
reserves/SSR are the three partials; ETF (frozen) the one active.

**Ledger, read not re-scored (written before re-reading `th_p`).** **Fed — for:** Polymarket Gamma Oct 22
~02:00 UTC: Oct 28 hold **87.5** / +25bp **12.5** (27.5 Oct 15); December +25bp 78.5, hold 18.5; 2026 hikes
one 20.5 / two **69.0** / three 8.6. Press: Polymarket 86/15 Oct 20, FedWatch ~80% hold Oct 19 (rg.org,
secondary); speakers in blackout. **Rates — for:** Treasury par 10y 5.19 (Oct 14) → 5.10 → 5.09 → 5.15 → 5.12 →
**5.13 (Oct 21)**; real 10y 2.84 → **2.76**; 2y 4.82 → 4.81; 30y 5.52 → 5.42. **Data — against, secondary:**
September PPI 6.3% y/y vs 5.3% expected (investinglive, phemex; phemex alone gives +1.3% m/m and core +0.7% m/m /
5.0% y/y — BLS not read); retail sales +0.8% vs +0.3%; housing starts −5.2%/−5.9% to 1.221M, pending home
sales 66.0. The market priced the hike *down* through that data. **ETF — against on the window, for on the
day:** Oct 12–16 −$228.6M (tftc; 247wallst agrees; primexbt says −$409.2M — different basis, not used), Oct 19
+$526.6M; four-week ≈ +$0.55B. **LTH — against:** BGeometrics `long-term-hodler-supply-btc` (one call): new low
**16,392,320 on Oct 16**, 16,394,622 Oct 20; 7d −22,770, **30d −118,516** (−50,218 on Oct 10); 214,681 under the
Aug 11 trough → NOT YET by the Sep 27 rule. **Premium — against on raw, flat adjusted:** 47 negative raw closes
Sep 5–Oct 21; the widest is still Oct 14 (−0.1417), narrowing since Oct 16 to −0.0818 on Oct 21 as USDT-USD
recovered 0.99859 → 0.99919; adjusted range Oct 12–21 −0.018 / +0.011. **Hash Ribbons — unchanged, PARTIAL:**
mempool.space 3-month daily, 30d/60d 999.0 / 964.5 = **+3.57%** (Oct 22; +2.37% Oct 12, +3.01% Oct 17); Oct 16
retarget +5.92%, next est. **+5.24%, Oct 29 ~20:16 UTC** (41.7% through the epoch) — `retarget4` text and `tm`
updated from +7.35% / ~14:05. **Strategy — for, small (primary, EDGAR 8-K Oct 19):** 267 BTC for $22.1M at
$82,900 (Oct 12–18), funded by $22.0M of MSTR ATM; holdings **848,517** (avg $75,446, aggregate $64.02B); $193.1M
of STRC repurchased; repurchase authorization $2.0B → $3.0B. Q3 results Oct 29 after the close
(strategy.com release via search summary — page 403; TipRanks' Nov 4 was an estimate). **MSCI (primary,
app2.msci.com announcement Oct 15 20:48 GMT):** "MSCI will implement the proposal to define and classify
non-operating companies as ineligible"; final list Nov 11; effective at the close of Nov 30; interim measures
discontinued. Whether Strategy is on the list: not published — the potentially-impacted spreadsheet was not
opened. A JPMorgan $2.8B forced-selling figure appeared in a search summary only. **Polymarket yearly (vol
$77.2M):** ↓$70K **28.5** (42.0 Oct 15), ↓$65K 19.5 (24.0), ↓$60K **11.5** (16.5), ↓$55K 9.5 (9.5), ↓$50K 7.5,
↓$45K 4.1, ↓$40K 2.9; ↑$90K **64.5** (54.5), ↑$95K 42.5, ↑$100K 25.5. No-new-low ≈ 100 − (9.5 + 0.56 × 2.0) ≈
**~89.4%** (86.6 Oct 15) — the gap to ~70% is ~19 points. **Cross-asset (secondary, cappnotes Oct 20):** Dec Brent
108.79 after a 111.99 high on Hormuz mine strikes (IRGC: two tankers ablaze; Kpler: ≥18 ships attacked in two
weeks), reversing on Iran-deal hopes; gold ~4,143; S&P 7,712.57, Nasdaq 26,424.82 (Oct 20); Dow ~52,800 Oct 21.
Glassnode (Oct 21, own site): price "swept to about $80K on October 15, just under the cost basis of the US
spot ETFs and corporate treasuries", bids "refilled within days", asks and liquidation clusters ~$85–87.5K.

Four for (Fed odds, rates, Strategy, market no-new-low up ~3 points), three against (LTH, the four-week flow
window, hot PPI) and the premium flat on its adjusted form. No pre-registered marker was at stake. Against
the Oct 11 ledger the rates/Fed items have turned *for* the low-is-in path and the LTH/flow items have
worsened — a mixed ledger that, if a pass re-scored it today, gives no clear reason to move the 70% in
either direction. **Recommendation unchanged:** stage TOO EARLY, nothing deployed, ladder bands unchanged
($52–57K probe, $44–50K core, $38–44K capitulation tranche).

**Facts that could change it, dated.** (1) **Oct 26 window** — leg 3 likely misses (see above); leg 2 needs the
Oct 25 raw close > 0. (2) **FOMC Oct 28** — a hike at 12.5% priced is the surprise case; the Oct 15 event study
says first-hour volatility ~2×, no direction. (3) Oct 29: Q3 GDP advance + September PCE, Strategy and
Coinbase Q3; Oct 30 Deribit expiry (~$12.2B, max pain $79K — cryptoticker, Oct 17, spot $81.4K); Oct 31 Mt.
Gox deadline (no extension or wallet move found). (4) **MSCI list Nov 11** — Strategy's inclusion re-arms the
forced-selling route the Strategy row names. (5) A lower low under $57,800 — the only downside marker; price
is ~44% above it.

**Calendar/other (news agent, secondary unless stated).** Tesla Q3 (Oct 21, primary exhibit): digital assets
$962M on Sep 30 vs $674M Jun 30, Q3 unrealized gain $288M; no sale per a KuCoin repost; no unit count.
Anthropic: no public S-1 found (EDGAR not checked directly); marketing mid-November, listing before Nov 26
(Bloomberg via itiger). CR funds the government through Dec 11. CLARITY Act: no status after the Sep 15
cloture failure. No exchange failure, stablecoin depeg or exploit > $100M found Oct 15–22 (DefiLlama 2026
largest still Bitget, $387M, September). BlackRock filed for another bitcoin ETF (Yahoo, Oct 21, no detail).

**Government wallets (mempool.space, ~02:00 UTC).** `3GPnJf…` 204 tx, 11,566.66 received, balance 0, nothing
new; `bc1qazcm76…` 94,643.49 and `bc1qa5wkga…` 69,370.18, unchanged. No sale of the Oct 7–8 9,261 BTC found
(Cointelegraph Oct 8: "an additional 2,456 BTC originated from previously unknown holdings"; a sale "would
conflict with a March 2025 executive order").

**Edited.** EN by script, PT/ES mirrored by a sonnet agent against a digit-token checker: `th_p` (nine windows,
Oct 19 clause, flow-leg roll-off, next Oct 26), `trig_n` (Oct 19 clause only — the rest stays the Oct 11 block,
as on Oct 15), `trig[0]` (premium, ninth window), `trig[1]` (ETF: hand sums, roll-off), `trig[3]` header
(~12.5% Oct 22), `fal[5]` (ninth adjudication), `cvp[3]` (Oct 22 snapshot), `mac` Fed / Rates / ETF / Strategy
(MSCI decided, Oct 19 8-K) / events (the "MSCI on or before Oct 16" and Oct 1 Anthropic dating flagged stale
on Oct 20), `bs` `lth` / `cbp` / `hash`, `ev.retarget4` + its `tm`; after the staleness sweep (on `27.5%`, `86.6%`, forty, `Oct 19`, eighth, `1.95B`, `16.5%`, "on or before Oct 16" — every other hit is dated and stays), the events row and `ev.fomc_oct` gained the Oct 15 / Oct 22 hike odds in all three languages. **Verified:** parity 187/187, no BS/EV mismatch, every `EVENTS` id with text; digit-token checker (working tree vs HEAD, added/removed numeric tokens per key, EN vs PT vs ES) PASS on all 17 keys; EN block byte-identical before and after the PT/ES edit; rendered en/pt/es from a scratch copy (language set through a hash shim injected into the copy only) — 0 console lines ×3, with capture proven by a probe page that logs, and the Oct 26 / ~89.4% text present in each. **Not verified:** PT/ES prose beyond its numbers — sampled, not read in full. **Left:** `bs` `resv` (Sep 26 SSR, dated),
`mac` trade / recession / geopolitics / equities / credit / dollar / liquidity rows, README and og-card ("0%"
dated Oct 11; `CORE` 4% is the §5 marginal row, not a material move).

---

## 2026-10-20 — Calendar refresh: MSCI decided Oct 15, events extended to Mar 2027
Events table only; no reading, trigger or probability touched.

**Checked at the publisher (fetched):** federalreserve.gov FOMC calendar (Oct 27–28, Dec 8–9; 2027 Jan 26–27, Mar 16–17; Oct minutes not yet listed, Nov 18 derived from the three-week rule); bea.gov schedule (Q3 GDP advance and Sept PCE both Oct 29 8:30 ET; Nov 25, Dec 23 as recorded); bls.gov schedules (empsit/cpi/ppi through Mar 2027, all 8:30 ET); ecb.europa.eu (Oct 28–29, Dec 16–17, Feb 3–4, Mar 17–18); boj.or.jp (Oct 29–30, Dec 17–18, Jan 21–22, Mar 17–18); mempool.space `/api/v1/difficulty-adjustment` (Oct 16 retarget landed +5.92%, earlier than the ~17:20 estimate; next est. +7.35%, Oct 29 ~14:07 UTC, 31.2% through the epoch, read 14:1x UTC Oct 20). UTC times: US DST ends Nov 1 and starts Mar 14, 2027, so Jan–Mar 12 releases are 13:30 UTC and the Mar 17 FOMC 18:00 UTC; Europe stays on CET until Mar 28, so ECB 13:15 UTC.

**Secondary only:** MSCI announced Oct 15 (The Block, Decrypt; MSCI page 404): methodology adopted, affected list Nov 11, effective at the Nov 30 close; Strategy/Metaplanet not yet excluded — the list decides; MSTR −~10% Oct 16. Anthropic: Bloomberg via Yahoo/CNBC Oct 19, marketing from the week of Nov 9, mid-November listing, up to $100B; confidential draft S-1 Jun 1, no public S-1 found. Coinbase Q3 Oct 29 after the close (BusinessWire repost). OPEC+ Nov 1 (opec.org press release via search). Deribit Oct 30: ~$10.7–11.3B, max pain $78–79K, largest strike $95K call (Crypto Briefing, Oct 8, BTC then ~$86K). Mt. Gox: Oct 31 deadline, no further extension or October wallet move found (trustee site not checked).

**Disagreements, not resolved:** Oct 28 hike odds — CME FedWatch 51.5% (Oct 14, InvestmentNews) vs an undated Polymarket 17% vs CoinDesk Oct 20 "widely expected to hold, hike priced for December"; `fomc_oct` text left at its dated Polymarket figures. Strategy Q3 date Oct 29 (Earnings Whispers) vs Nov 4 (TipRanks) — not added. Deribit Nov 27 and Dec 25 expiries unverified at Deribit (last-Friday rule only).

**Not verified:** CLARITY Act status after Sep 15, SEC ETF deadlines Nov–Mar, FTX distributions, debt ceiling, BEA 2027 dates, Nvidia earnings date.

---

## 2026-10-15 — Interim check + the Oct 12 adjudication (run 3 days late): 2 of 3 an eighth time; CPI core hot, October hike 16.5% → 27.5%; CORE back to 4% on SOPR; event study: scheduled releases time volatility, not direction

Owner asked to review the analysis, look for new information and the calendar, find when price starts moving
ahead of scheduled events, and look for ways to identify the trend. **Not a pass** (the badge stays Oct 11: the
narrative `mac` rows were not all re-checked) — interim check, the owed Oct 12 adjudication, and a
pre-registered event study. **`index.html`: only the text the Oct 12 window made stale** — `th_p` (eight
windows, next Oct 19), `trig_n` (Oct 12 clause), `trig` premium and ETF cards, `fal[5]` (eighth adjudication), `mac`
Strategy row (Oct 12 8-K), and the `trig[3]` Fed header (see below) — EN here, PT/ES mirrored by a sonnet agent against the digit-token checker. No
threshold, weight, band, window, falsifier, trigger or `st` changed; **70% not re-scored**. Reads Oct 15 ~11:50–13:30 UTC. `data.json` is the Oct 15 06:14
build (on-chain through **Oct 8**, `sth_realized_price` Oct 14, FRED through Oct 13, ETF through **Oct 8** —
`stale: ["etf","onchain"]`; ETF is the dead SoSoValue endpoint of the Oct 11 entry, unchanged).

**Falsifier #6, Oct 12 window (00:15 UTC Monday; run Oct 15, ~3 days late): 2 of 3 — not fired, nothing
deployed.** Leg 1: Binance 1w Oct 5–11 closed **$83,773.12** → fired. Leg 2: Oct 11 close, Coinbase 83,678.29
vs Binance 83,773.12, USDT-USD 0.99888 → **−0.1132% raw / −0.0012% USDT-adjusted** → missed on the pinned raw
Sunday form (no owner decision changed it before the window). Leg 3: `etf.d20` **+$1.92B** → fired **on the
frozen Oct 8 figure** — the feed has been dead since Oct 9 (Oct 11 entry); by hand from tftc.io's Farside-style
table (secondary) Oct 9 +21.1, Oct 12 −65.4, Oct 13 +175.6, Oct 14 −261.5 ($M), so the 20-session sum through
Oct 9 is ≈ +$1.95B and the leg would also fire on it. Forms: pinned raw-Sunday **miss**, weekly-mean raw
(Oct 5–11: −0.021 / −0.012 / −0.056 / −0.075 / −0.110 / −0.094 / −0.113) **−0.069% miss**, any-positive-raw
**0 of 7 miss**, adjusted-Sunday **miss** — the third window (Sep 14, Oct 5, Oct 12) in which every form
misses. Tally after eight windows: raw-Sunday 0/8, weekly-mean 0/8, any-positive-raw 2/8, adjusted-Sunday 4/8.
**Next window Oct 19.** Week Oct 12–18 so far: O 83,773.12, H 84,352, L **80,226.35**, ~81.0K — leg 1 fails
only under ~$70K; leg 2 raw closes Oct 12–14 −0.1313 / −0.0806 / **−0.1417%** (adjusted −0.0043 / +0.0114 /
−0.0097); leg 3 needs a working feed to be adjudicated on anything but the Oct 8 number — the owner's call
(Oct 11 entry), still open.

**Tape (Binance).** Oct 12 C 81,850.00 (H 84,352, L 81,750; press: $488.6M liquidated in 24h, $406.5M
longs — news.bitcoin.com citing CoinGlass, secondary); Oct 13 C 83,169.00; **Oct 14 C 81,682.01** (18,308 BTC);
Oct 15 L **80,226.35** (00:00–04:00 UTC), ~81.0K at 12:00. The Oct 15 low is under the Oct 8 low (80,393.56) and
$100 above the Sep 20 low (80,126.04). **Neither is a pre-registered marker**: the only downside marker is a
lower low under $57,800. Closed-day SMA20 83,848 (falling, −468 over 5 days) · SMA50 81,193 · SMA100 73,497 ·
SMA200 72,243 (the last three rising); 20W 71,156 · 50W 77,153 · 200W 66,520. RSI14 daily 46.8; realised vol
10d 28.0% / 30d 38.8% / 90d 37.7%; 90-day momentum +28.0%. Price trades under SMA20 and at SMA50; every
long-horizon trend rule of the Sep 21 test (SMA200, SMA100, 90d momentum) still reads long. F&G 53 (62, 57, 69
on Oct 14–12). Binance OI 92.4–93.4K BTC Oct 12–15, flat through the drop; global account L/S 1.29 (Oct 14) →
1.77 (Oct 15); taker 0.91–1.00. **Funding, %/8h, last print (Oct 15 08:00) / 7d avg** (context only): Binance
USDT-M +0.0066 / +0.0018 (6 of 21 prints negative) · COIN-M +0.0100 / +0.0065 · Bybit linear +0.0057 / +0.0025 ·
inverse +0.0095 / +0.0068 · OKX USDT +0.0053 / +0.0025 · USD +0.0100 / +0.0067 — all six 7-day averages
positive, no extreme.

**CPI, Oct 14 12:30 UTC (BLS via a fetch summary — re-read at the pass).** Headline +0.6% m/m, 3.7% y/y (energy
+5.2% m/m, +20.4% y/y; shelter +0.4% m/m); **core +0.3% m/m, 2.6% y/y against ~+0.2% / 2.4% expected**
(investinglive preview, secondary). BTC, 15-minute bars: 83,466 → 83,860 into the print (12:00–12:30), then
**−1.2% in the 12:30 bar on 1,512 BTC** (~9× the hour before), a second leg into the 13:30 cash-equity open,
81,641 by 16:00. Nasdaq Composite −1.9% (27,204 → 26,693), S&P −1.1% (7,805 → 7,719); Treasury par: 2y 4.79 →
**4.82**, 10y 5.21 → 5.19, 30y 5.56 → 5.52 — the front end rose, the long end did not. **Fed (Polymarket,
Gamma ~12:00 UTC Oct 15):** Oct 28 hold **72.5** / +25bp **27.5** (16.5 on Oct 11); December +25bp **78.5**,
hold 19.5; 2026 hikes in total: one 16.5 / two **67.0** / three 11.95; no cut in 2026 96.85. PPI (Oct 15 12:30
UTC): not out at the time of these reads (system clock 12:17 UTC); not read.

**Ledger, read not re-scored.** **Rates/Fed — against:** the October hike re-priced up 11 points on a core
beat; 2y up. **ETF — against:** −65.4 / +175.6 / −261.5 ($M, Oct 12–14, secondary). **Premium — against on the
raw form, flat adjusted:** **40 negative raw closes, Sep 5–Oct 14**; the raw widening is still the USDT leg
(Coinbase USDT-USD 0.99868 on Oct 14, the lowest close of this run; adjusted −0.0097%). **LTH — not read**
(bitcoin-data.com answered 404/unparseable on the endpoint tried; the hourly anonymous limit is the likely cause
— not retried). **Hash Ribbons — unchanged, PARTIAL:** 30d/60d 972.3 / 947.9 EH/s = **+2.58%** (mempool.space
3-month series), Up since Sep 1 by the Oct 11 entry; retarget estimate **+6.55%**, now **Oct 16 ~10:50 UTC**
(146 blocks left). **Strategy — for, small:** 8-K Oct 12 (primary, SEC): **bought 250 BTC** ($21.5M, ~$86,194)
Oct 5–11 on MSTR ATM, after 334 BTC Oct 1–4; holdings **848,250**, average cost $75,444; repurchased $192.4M of
STRC. A buyer, small. **Oil — flat/against:** Brent (Yahoo `BZ=F`) 106.65 (Oct 12) → 105.69 → 106.06 →
104.86 (Oct 15). Cross-asset: ICE DXY 102.0–102.6; gold 4,107.9 (Oct 14) → 4,172.6. Polymarket yearly BTC (vol
$75.6M): ↓$70K **42.0** (34.5 Oct 11), ↓$65K 24.0, ↓$60K **16.5** (14.5), ↓$55K 9.5 (8.5), ↓$50K 7.5, ↓$45K 5.2,
↓$40K 3.35; ↑$90K **54.5** (63.5), ↑$95K 34.5, ↑$100K 22.5. Market no-new-low ≈ 100 − (9.5 + 0.56 × 7.0) ≈
**~86.6%** (88.1 on Oct 11), same interpolation as the Oct 11 entry. One small for, four against: 70% is not
re-scored at an interim check, and the ledger is recorded for the next pass to weigh.

**Government wallet — attribution now has a press source.** tftc.io (Oct 8, secondary, citing Arkham, CoinDesk
first): **~9,261 BTC to Coinbase Prime on Oct 7–8**, Arkham label "US Government: Bitfinex Hacker Seized
Funds", "no sale has been confirmed". The on-chain reads of the Oct 7/8 entries sum to **833.60 + 8,427.62 =
9,261.22 BTC** into `3GPnJf…` — the same figure, so the address and the Oct 7 inbound are now attributed by a
publisher naming the move (rule 2 of the §5 standing read is met, at secondary grade). The same source reports
**12,267 BTC moved Oct 8 to new unlabeled addresses, not to an exchange** — not read on-chain here. Standing read
(mempool.space, ~12:00 UTC): `3GPnJf…` 204 tx, 11,566.66 received, balance 0, last tx Oct 7 18:05 UTC, nothing
since; `bc1qazcm76…` 94,643.49 and `bc1qa5wkga…` 69,370.18, unchanged.

**CORE is back at 4% — the README's "0% today" was stale by the first build after it was written.** Rendered
(Chrome headless, en, scratch copy of the repo at HEAD with the Oct 15 06:14 `data.json`): **Too early · 1 of 15
active · 4 partial · expert 16% / equal 20%**; `CORE` **4%, 0 of 8 active** — SOPR printed **1.0001** (Oct 8
data) against its 1.005 bar and is PARTIAL again (1.0098 on Oct 4 data took it out). This is the §5 marginal
row doing exactly what §5 says it does; the README sentence already says it "crosses that bar in both
directions" and is updated to the rendered figure. `og-card.html` / `og.png` carry the same figure: **left alone, deliberately.** Both say "0%" next to an explicit "(Oct 11, 2026, on-chain data through Oct 4)" in the
README and "0% now" on the card; the README figure is a dated statement (the staleness sweep's rule keeps it), and a
0 → 4 move on the row §5 names as noise is not the "moves materially" that MAINTENANCE §3 asks the card to be
regenerated for. If SOPR holds over its bar a week, the next pass regenerates both.

**Calendar (news agent, secondary unless stated).** Tesla Q3 results **Oct 21 after the close** (primary, 8-K)
— not in `EVENTS`. Deribit Oct 30 expiry: ~$10.7–11.3B notional, ~35% of Deribit BTC OI, max pain ~$78–79K,
largest strike the $95K call (cryptobriefing, undated, written with spot ~$86K — not verified at Deribit). Mt.
Gox deadline Oct 31 (no extension news; last wallet move Jun 2). MSCI outcome date, the SEC Oct 20 item, the
refunding date and the CR deadline: **not found**. Anthropic investor day Oct 14: no post-event coverage found.
No exploit >$100M, exchange failure or stablecoin depeg found Oct 9–15.

**Edited, and found by the staleness sweep.** Besides the Oct 12 keys listed at the top, the sweep on the Oct 11 lead
figures (`84K`, `1.92`, thirty-six, forty days, `16.5%`, `0% now/today`, "Status Oct 11") found one undated
present-tense figure: the `trig[3]` (Fed) card header said a second hike was "priced out of October (~16.5%)" —
rewritten in all three languages to ~27.5% on Oct 15 / ~78.5% for December. Every other hit is dated and stays.
**`trig_n` is knowingly mixed-date:** it is the Oct 11 status block ("Status Oct 11", thirty-six closes, −0.110%
widest, ~16.5%) with only its Oct 12 window clause replaced; its counts refresh at the next pass rather than in
three languages at an interim check. Same for `bs` `cbp` / `hash` (dated Oct 10).

**Readings, verified by rendering** (Chrome headless from scratch copies; en, pt, es via a `btc_lang` setter; 0
console lines ×3, twice — before and after the Fed-header fix; parity 187/187, no BS mismatch, every `EVENTS` id
with text; digit-token checker on the six Oct 12 keys × PT/ES, 0 mismatches — the sonnet agent's run, the Fed
header checked by eye in the three renders): **Too early · 1 of 15 active · 4 partial · expert 16% / equal 20%;
`CORE` 4%, 0 of 8**; "next adjudication … Oct 19" in all three. **Not verified:** PT/ES prose beyond its numbers —
checked by digits and sampled in the render, not read in full.

### Event study: when does price move around scheduled releases? (pre-registered before running)

**Design, written before any event-window return was computed** (scratch file, reproduced here verbatim in
substance). Binance `BTCUSDT` 1h klines **2017-08-17 → 2026-10-15 (80,184 bars)**. Events: **FOMC statements (75,
incl. the three unscheduled 2020 releases), CPI (110), Employment Situation (110)**, Aug 2017–Oct 14 2026, every
timestamp from federalreserve.gov press-release pages or the BLS archived release itself (its embargo line,
read through Wayback copies because bls.gov returns 403) — DST-correct UTC; October 2025 CPI and October 2025
payrolls were never published (shutdown) and are absent, September 2025 CPI is Oct 24 2025; plus **Deribit
monthly expiry** (last Friday 08:00 UTC, computed; 107). t0 = the hourly bar containing the release (for an
08:30 ET print that bar opens 30 minutes before it). Windows: PRE72 [−72h,0), PRE24 [−24h,0), R1 [0,+1h), R4
[0,+4h), R24 [0,+24h), POST [+24h,+120h). Test: event mean vs 10,000 placebo sets drawn from hours with the same
weekday and UTC hour, excluding ±5 days of any event of the type, per era (2017–22 / 2023–26). Direction: 4 types
× 6 windows × 2 eras = 48 cells, Bonferroni **p < 0.00104**; volatility (mean |return|) the same 48 cells,
one-sided. **Decision rule fixed in advance: nothing reaches the page unless a cell survives in both eras with the
same sign.** Mechanism: event-day change in FRED `DGS2` vs BTC R24 (Spearman, permutation; 6 cells, p < 0.0083).
Predictive: PRE24 → R24 and R24 → POST (16 cells, p < 0.0031).

**Volatility — the robust result.** Mean |return| in the first hour vs placebo: **FOMC 2.57× (2017–22) / 2.09×
(2023–26), CPI 1.70× / 2.07×**, all p ≤ 0.0003 — both types, both eras. Payrolls only in 2023–26 (1.78×; 1.05× in
2017–22). The excess fades fast: R4 FOMC 1.55× (p 0.012) / 2.15× (p < 0.0001), CPI 1.16× (p 0.14) / 1.51× (p
0.001); R24 ≤ 1.33× and nothing survives. **Before** the release there is no excess, and in places a deficit — not
pre-registered in that direction, so observation only: FOMC 2023–26 PRE24 0.72× and PRE72 0.76×; Deribit expiry
PRE72 0.74× / 0.75× and PRE24 0.75× / 0.85× in both eras (the pre-expiry "pinning" story, consistent, untested).

**Direction — nothing survives the rule.** Two cells pass Bonferroni in one era only, and neither is robust:
FOMC R1 2017–22 **+86bp** (p < 0.0001) is the two unscheduled March 2020 releases (+1,295bp on Mar 15, +792bp on
Mar 23) — median **+17bp**; 2023–26 −0.6bp (p 0.86). CPI R1 2023–26 **+43bp** (p < 0.0001, 61% up; median
+12bp, trimmed mean +33bp) is the 2023–24 disinflation run (largest +431bp Mar 14 2023); 2017–22 −6bp (p 0.51),
and Oct 14 2026 itself was −87bp. Everything else p ≥ 0.012 — including the pre-event drift windows PRE24/PRE72
for every type (largest: CPI 2023–26 PRE72 +153bp p 0.042, NFP 2023–26 PRE72 −106bp p 0.012 — opposite signs,
unadjusted, noise at 48 cells).

**Mechanism — the right sign at FOMC, not significant.** Event-day Δ2y vs BTC R24: FOMC ρ **−0.22** (p 0.15) /
**−0.37** (p 0.045) — 2y up → BTC down 53% / 62% of the time, mean −22 / −143bp; CPI −0.12 / +0.11; NFP +0.04 /
−0.05. Same-day and explanatory in any case: it describes what happens once the surprise is known, not before.

**Predictive — no.** PRE24 does not predict R24 (|ρ| ≤ 0.16 for the macro releases); R24 does not predict the next
4 days (|ρ| ≤ 0.19). The one near-miss is Deribit 2017–22: R24 → POST ρ −0.36, p 0.004 against the 0.0031 bar,
and −0.18 (p 0.23) in 2023–26.

**Verdict.** Scheduled US releases time **when** BTC moves — the first hour after an FOMC or CPI print is about
twice an ordinary hour, and the hours before are, if anything, quieter — but on 2017–2026 data neither the pre-
release drift nor the reaction says **which way**, and the reaction does not carry into the following days. The
direction is set by the surprise, which is not knowable in advance; the 2y yield is the cleanest real-time read of
it at FOMC. Consequence for the page: none (nothing passed the rule). Consequence for reading: an event day is a
volatility day — for a buyer working the ladder, a reason to have limit orders resting at the bands rather than to
anticipate a side.

**Regime context, measured the same day (not part of the pre-registration).** Daily BTC (20:00 UTC) vs Nasdaq
Composite and Δ10y, Yahoo/FRED: **last 30 sessions ρ 0.64, β 1.68 to Nasdaq, ρ −0.24 to Δ10y**; last 60 / 120
sessions ρ 0.38 / 0.40, β 0.87 / 0.79; two years ρ 0.47, β 0.97, Δ10y +0.03. BTC is trading as a levered
rate-sensitive equity this month — which is why the CPI print moved it with the Nasdaq. A 30-day β is unstable
and not a forecast.

**Trend identification — not re-tested.** The Sep 21 entry already tested trend rules (SMA sweep, 90d momentum,
vol targeting; nothing distinguishable from buy-and-hold after correction) and leverage data (no edge); re-running
those on three more weeks of data would be the window-shopping it warned against. On-chain trend filters (price vs
STH cost basis) cannot be tested here: `history.json` starts 2022-08, one cycle. State today is in the tape block
above: long-horizon rules long, short-horizon (SMA20) turned down.

Scripts were scratch (`dl_klines.py`, `evstudy.py`, `mech.py`); the rules above reproduce them. The events CSV
(295 rows, source URL per row) was kept in scratch only and deleted with it — rebuild from the two publishers.

---

## 2026-10-11 — Research pass: 70% held a third time on a ledger that leaned against it; the ETF feed is dead since Oct 9; the cycle clock reached its 370-day average

The weekly pass, on its scheduled day (owner asked to update, check whether any recommendation changed and list
the calendar). `an_asof`, `mac_h`, `ev_asof` → Oct 11. No threshold, weight, band, window, falsifier or trigger
changed; no `st` changed. Not an adjudication — the Oct 12 window is 00:15 UTC Monday and is owed. Reads Oct 11
~16:40–17:00 UTC; `data.json` is the Oct 11 06:14 build (on-chain through **Oct 4**, `sth_realized_price` Oct 10,
FRED through Oct 8, ETF through **Oct 8**; `stale: ["etf","onchain"]`). `build_data.py` was not run locally.

**A pipeline failure, not a lag: the SoSoValue ETF endpoint is gone.** `POST
api.sosovalue.xyz/openapi/v2/etf/historicalInflowChart` returns `{"code":1,"msg":"接口不存在"}` ("interface does not
exist") with both the Action's User-Agent and a browser one; `v1`/`v3`, GET and a sibling path return the same.
`etf` entered `stale` at the Oct 9 19:10 build and `etf.d` has been Oct 8 for four builds. `openapi.sosovalue.com`
answers the same path with "API Key is invalid or does not exist" — the endpoint appears to have moved behind a
key. Farside returns a Cloudflare challenge to curl. **Not fixed in this pass**: a replacement source is a design
choice (a keyed SoSoValue API, or another provider) and the row is the arbiter of falsifier #6's leg 3 — it is the
owner's to decide. Until then `etf.d20` freezes at 1.92 and the page's live ETF figures are Oct 8 figures; the
`mac` ETF row, `trig_n` and `trig[1]` now say so. This is the failure MAINTENANCE §1 predicted for an undocumented
endpoint.

**Counter-scenario: ~70%, left, on this ledger (written before the number).** The five residual items against
their Oct 6 readings. **Rates — for, small:** Treasury par curves (CSV, direct) 10y 5.31 (Oct 5) → 5.27 → 5.28 →
5.22 → **5.24 (Oct 9)**, real 10y 2.95 → 2.91 → 2.92 → 2.87 → **2.91**, 2y 4.80, 30y 5.60. The Oct 7 10-year
auction: 5.300% high yield, bid-to-cover 2.77, indirect 80.34% (Walter Bloomberg via an aggregator — secondary;
TreasuryDirect not read, tail not found). **Fed — flat:** Gamma, Oct 28: hold **83.5** / +25bp **16.5** / +50bp
0.35 (vol $32.1M); December +25bp **74.5**, hold 22.5; two 2026 hikes in total **70.5**, three 7.55; no cut in
2026 95.6. Waller, Oct 8 (Kitco wire, secondary): "I anticipate additional hikes…" / "The hikes do not need to
come at consecutive meetings." A press summary of the minutes (FXStreet/UOB, Oct 8) and a Bloomberg WIRP 19.4% for
October agree in direction. **ETF — against:** data.json through Oct 8: `d20` 2.08 → **1.92**, `d5` **−0.51**.
Daily, tftc.io (Farside-derived, secondary; its Oct 2–6 figures match SoSoValue's to the decimal, and Oct 5–8 sum
to the `d5` in `data.json`): Oct 7 **−487.1** (IBIT −207.7), Oct 8 **−244.1** (IBIT −5.5), Oct 9 **+21.1** (IBIT
+22.4). Oct 7 is larger than the −$450M of Sep 15. **LTH — against:** BGeometrics (one call, saved) Oct 7–10
16,480,393 / 16,458,605 / **16,446,389 (new low, Oct 9)** / 16,465,208; 7d −61,085, **30d −50,218**, 144,095 under
16,609,303 → NOT YET by the Sep 27 rule. **Premium — against on the governing form, flat on the adjusted one:**
raw closes Oct 6–10 −0.0119 / −0.0561 / −0.0754 / **−0.1099** / −0.0935 → **36 negative raw closes, Sep 5–Oct
10**; Oct 9 and Oct 10 are the widest of the record (Sep 17 was −0.089). USDT-adjusted +0.0041 / −0.0041 / +0.0026
/ −0.0159 / +0.0015. The whole widening is the USDT leg: Coinbase USDT-USD closed 0.99984 (Oct 6) → 0.99948 →
0.99922 → 0.99906 → 0.99905 (Oct 10), Kraken the same to the fourth decimal, Binance USDC/USDT 1.0008. **Checked
before calling it anything:** USDT-USD at or under 0.9991 on Coinbase closed on most days of late May–June, in
July and through Aug 17 — a 0.1% discount is ordinary for 2026, not a depeg signal; it was 0.9998 for the three
weeks before Oct 7, so what is new is the move, not the level. **Beside the ledger:** Brent (Yahoo `BZ=F`) 100.20
(Oct 7) → **104.28** → **104.72 (Oct 9)**; press ties it to Hurricane Isaias (62.89% of Gulf oil output shut in,
BOE Report Oct 8 citing the US agency) and to Hormuz (USNI via an aggregator: nine ships struck off Oman Oct 1–6;
"4 transits on Oct 4 against 85" — one site, not used on the page). Market no-new-low ~91.4% → **~88.1%** (↓$60K
14.5, ↓$55K 8.5 → 8.5 + 0.56 × 6.0 = 11.9). One for, one flat, three against, oil against, the market down three
points; **no pre-registered marker at stake**. The number has moved only on pre-registered markers (Aug 24, Sep
17, Sep 21) and was held on two-sided ledgers on Sep 27 and Oct 6; holding it on a one-sided ledger is the same
rule applied where it costs something, and the page says the ledger leaned against. Gap to the market ~18 points
(was ~21). `th_t`, `fal[1]` unchanged. What would have moved it: a trade under the Sep 20 low is not a marker
either — the only pre-registered downside event is a lower low under $57,800.

**Tape (Binance).** Oct 7 C 83,321.81; **Oct 8 O 83,321.81 / H 83,521.15 / L 80,393.56 / C 81,754.45** (21,677
BTC, the heaviest day of the week); Oct 9 C 82,635.55; Oct 10 C 82,988.36; Oct 11 ~83,894 at 16:42 UTC (H 84,000).
The Oct 8 low is the lowest since Sep 20 (80,126.04) — under the Sep 21 low (80,850) the Oct 8 entry named. Week
Oct 5–11 in progress: O 86,530, L 80,393.56, ~83.9K — leg 1 fires on anything above ~$70K. Closed-day SMA20
84,406: price is under it. F&G 61 (64, 59, 64 on Oct 10–8). Binance OI 96.4K (Oct 8 12:00) → 92.5K BTC (Oct 11
16:00). Days since the ATH: **370** — the `clock` row's date; price ~34% under the ATH against the −65% target,
which is the report's base case being late, not a falsifier (the window runs to week 60, Nov 30; `capend` Nov
9–19). **Funding, %/8h, last print (Oct 11 16:00) / 7d avg** (standing rule, context only): Binance USDT-M +0.0013
/ +0.0008 · COIN-M +0.0047 / +0.0043 · Bybit linear +0.0016 / +0.0021 · inverse +0.0050 / +0.0058 · OKX USDT
−0.0000 / +0.0026 · USD +0.0035 / +0.0054 — two of the last four Binance USDT-M prints negative, every 7-day
average positive.

**Deposit address (standing rule, context only; mempool.space, ~16:42 UTC).** `3GPnJf…`: 204 transactions,
11,566.66 BTC received, balance 0, no mempool transactions — **nothing since Oct 7 17:57 UTC**. `bc1qazcm76…`
94,643.49 and `bc1qa5wkga…` 69,370.18 BTC, unchanged. Press (news agent, two searches): no report of the Oct 7
move and no Marshals/DOJ/Treasury statement found; the attribution stays where the Oct 8 entry left it.

**Polymarket BTC (Gamma, ~16:40 UTC; `cvp[3]`).** Vol $74.7M: ↓$70K 34.5, ↓$65K 19.5, ↓$60K 14.5, ↓$55K 8.5,
↓$50K 6.5, ↓$45K 3.9, ↓$40K 3.55; ↑$90K **63.5**, ↑$95K 43, ↑$100K 28.5, ↑$110K 11.5. **Hash Ribbons:** Up Sep
1–Oct 10 = **40 days**, 30d/60d 970.6 / 947.0 EH/s = **+2.49%**; stays PARTIAL on the Oct 6 call (40 days is still
between the 28-day and ≥47-day precedents). Retarget estimate **+4.4%**, Oct 16 ~17:20 UTC, height 971,712
(mempool.space; `ev.retarget3` and its `tm` updated).

**Cross-asset (Yahoo).** S&P 7,765.36 (Oct 8), **7,811.54 (Oct 9)** — the Oct 6 record close of 7,818.93 stands
(AP wire agrees); Nasdaq Composite 27,193.34 / 27,366.17; ICE DXY 102.14 / 102.21; gold 4,157.0 / 4,216.3.

**News (sonnet agent; search summaries, not verbatim; coverage of Oct 10–11 thin).** **Not found:** a stated cause
for the Oct 8 drop (the equity wrap has a chip-led Nasdaq −1.25% that day — coincident, not attributed),
liquidation totals, September CPI/PPI consensus, a 30-year auction result, a US response to Iran's Hormuz
proposal, East-West pipeline status, post-landfall Isaias status, any Strategy 8-K after Oct 5 (EDGAR list read by
the agent, possibly cached), an MSCI result, Bitget status, any exploit >$100M or depeg dated Oct 8–11, a public
Anthropic S-1, Tesla/Coinbase/Strategy Q3 dates, Oct 30 expiry size. **Found, secondary:** a Halborn write-up of
the Liquid hack exists (URL only, not read — closes nothing). **SpaceX lock-up:** a third secondary source
describes staged tranches at 70/90/105/120/135 days and "180 days: Dec 8" — the sources now disagree on the
schedule and agree only on Dec 8; prospectus still not opened, still no `EVENTS` row. **CR:** the agent found Dec
4 and Dec 11 in different commentary; the page's Dec 11 (`cr`, `'s'`) is unresolved, not contradicted.

**Calendar at publishers (haiku agent, raw pages saved; one mapping error caught).** Fed calendar: Oct 27–28, Dec
8–9, September minutes "Released October 07, 2026". ECB Oct 28–29, Dec 16–17; BoJ Oct 29–30, Dec 17–18. **BEA —
the agent paired each title with the date after it and reported September PCE on Nov 4; the page is date-then-title
(re-read here from the saved HTML): GDP advance and September Personal Income and Outlays Oct 29, October PIO Nov
25, November PIO Dec 23 — the `EVENTS` rows are right, nothing moved.** BLS: curl 403; the summarising fetch read
CPI Oct 14 and PPI Oct 15 at 08:30 ET off the grid — consistent with `EVENTS`, **not a verbatim read**. Treasury
refunding page shows no November date (`refund` stays `'s'`); TreasuryDirect's upcoming table is script-rendered
and came back empty. The agent's "sandbox clock reads Oct 16" was a misreading of the retarget timestamp — `date
-u` here read Oct 11 16:43.

**Edited (en/pt/es).** `an_asof`, `mac_h`, `ev_asof`; `th_p` (the Oct 8 read block replaced by the Oct 11
re-score; "$86K" → "$84K"); `cvp[3]` `d` and tip; `bs` `hash` / `lth` / `cbp` `r` and the `fund` fallback;
`trig_n`, `trig[0..3].d`; `mac` Fed, Rates, ETF, Geopolitics, Scheduled events, Equities; `ev.retarget3`,
`ev.fomc_oct`; `EVENTS` `retarget3.tm`. EN written here; PT/ES mirrored by a sonnet agent against the digit-token
checker. **Not edited, and `mac_h` now dates the table Oct 11:** Liquidity, Dollar, Credit, Recession (Polymarket
not re-read), Trade (a third pass without re-research), 2nd catalyst, Strategy (no filing found after Oct 5),
`resv`, `puell` fallback, `fal[5]` (no adjudication ran), `ph_notes`.

**Readings, verified by rendering** (Chrome headless from scratch copies; en, pt, es via a `btc_lang` setter; 0 console
lines ×3; parity 187/187, no BS/MAC/EV mismatch, 47 `EVENTS` ids all with text; digit-token checker 22 changed EN
lines against their PT/ES twins, 0 mismatches; staleness sweep on the Oct 6/8 lead figures — every remaining hit is a
dated statement): **Too early · 0 of 4 families · 1 of 15 active · 3 partial · expert 13% / equal 17%** (Oct 8: 4
partial, 16 / 20). ACTIVE: ETF flows — **on the frozen Oct 8 figure** (+$1.92B; by hand through Oct 9 ≈ +$1.95B, same
status). PARTIAL: Hash Ribbons, exchange reserves/SSR, and the live `fund` row (Binance 7d +0.0008%/8h against its
+0.003 partial bar — a fast row, context by the Sep 21 test). **`CORE` 4% → 0%, 0 of 8**: SOPR printed 1.0098 (Oct 4
data) against its 1.005 bar and left PARTIAL — the marginal row the §5 convention names, not information. README
sentence and `og-card.html` stat updated to 0%; `og.png` regenerated (`build_og_card.py`, C4 to week 52.9 / −33.5%,
Chrome headless screenshot, image opened and checked; `test_build_og_card.py` OK). Events table: Oct 11 `clock`
shows as today, CPI Oct 14 12:30 UTC next. **Not verified:** PT/ES prose beyond its numbers was sampled (`th_p`
re-score block in PT, `cbp` in ES), not read in full. **Left for the next pass:** `th_p` still says the `CORE`
figure rests "on marginal readings only — SOPR and Puell sit within a day's noise of their bars"; with `CORE` at 0%
and Puell at 1.07 that sentence is loose, not wrong enough to rewrite in three languages unreviewed.

**Owed:** the Oct 12 adjudication (00:15 UTC Monday). Pre-staged: leg 1 fires (week Oct 5–11 trading ~$83.9K); leg
3 fires on the carried `d20` +$1.92B and on the hand figure ≈ +$1.95B; leg 2 on the raw Oct 11 close, −0.127% raw /
−0.023% adjusted in progress at 16:42 UTC — every form on course to miss. Leg-2 form: the pinned raw Sunday close
stands unless the owner decides otherwise before the window (tally raw-Sunday 0/7, adjusted-Sunday 4/7).

---

## 2026-10-08 — Interim check: the deposit address behind the Oct 6 government transfer took another 8,427.6 BTC on Oct 7; price under $82,563; LTH supply at a new low

Owner asked to refresh data, look for news, check the calendar, review the analyses and say whether the
recommendation changed. **Not the pass** (ran Oct 6; next ~Oct 13) and not an adjudication (next Mon Oct 12):
`an_asof`, `mac_h`, `ev_asof` stay Oct 6, **70% not re-scored**, no threshold, weight, band, window, falsifier,
trigger or `st` changed. Reads Oct 8 ~04:45–06:00 UTC. `data.json` is the Oct 7 19:11 build (on-chain through
**Sep 30**, `sth_realized_price` Oct 6, FRED through Oct 5–6, ETF through Oct 6; `stale: ["onchain"]` is the
3-day freshness rule, not a failure). `build_data.py` was not run locally.

**The new item — read on-chain, not found in the press.** mempool.space address API, tip not recorded. The
deposit address of the Oct 7 entry, `3GPnJfBN4A3zhaHAewQAfcnshf6kNKe2tw`, received **8,427.6175 BTC on Oct 7,
14:41–17:57 UTC** (~$0.70B at 83.2K), in the same test-then-full pattern as Oct 6, from eight wallets:
`bc1qw8pd8q…` 2,818.20 (funded 2024-02-28 — the day the Oct 6 Bitfinex-labelled wallet was funded), `bc1q8aflgg…`
2,456.03 (2022-11-17), `bc1qmgnv78…` 1,155.90 (2024-02-28), `bc1qd5p6jm…` 976.71 (2024-04-22), `bc1qhd5nns…`
657.92 (Apr 2023), `bc1qqeq6au…` 199.99 (2025-08-07), `bc1qdqfl30…` 135.02 and `bc1q8u0g6w…` 27.84 (both
2026-04-22). The eight sources show their full balance spent; the intermediate hops were not all read. The address swept each deposit within ~5–20 minutes
into pooled transactions paying `3MqUP6G1…` (the exchange operational wallet) — it holds 0 BTC, no mempool
transactions. Its inbound totals by day: Aug 28 dust, **Sep 16 210.70** (the Oct 7 entry found only 95.69 of
it), Oct 6 833.60, **Oct 7 8,427.62**. The two large wallets are untouched (94,643.49 and 69,370.18 BTC).
**What is and is not established:** the amounts, times and the shared deposit address are read directly; that
the address is the government's Coinbase Prime deposit rests on the Oct 6 press plus the amounts matching, and
**the Oct 7 wallets' labels were not verified** (no Arkham access; two searches found no report of an Oct 7
move — the latest government-transfer coverage found is Jul 13–14, ~3,800 BTC). A deposit is not a sale. Timing:
the Oct 7 low (82,787) printed in the 13:00 UTC hour, **before** the first test transaction at 14:41 and the bulk
at 15:33–17:57; price was 83.0–83.5K through the deposits. Size: 8,428 BTC is ~40% of Binance spot volume that
day (20,838 BTC) and ~6× the Oct 6 ETF net flow. Not a "2nd catalyst" by §2's definition; the catalyst row was
not edited.

**Tape (Binance).** Oct 6 C 85,549.93; **Oct 7 O 85,549.94 / H 85,598.22 / L 82,787.25 / C 83,321.81**
(20,838 BTC); Oct 8 low **82,227.56** in the 04:00 UTC hour, ~82.5K at 05:00 — the lowest since Sep 21 (80,850) and the
first trade under the Sep 28 low of 82,563 that `th_p` cites. Closed-day SMA20 84,203: price is under it. Week
Oct 5–11 in progress (leg 1 fails only under ~$70K). F&G 64 (73 on Oct 6). Binance OI 96.1K BTC (Oct 7 20:00),
flat through the drop. **Funding, %/8h, last print (Oct 8 00:00) / 7d avg** (context only): Binance USDT-M
−0.0010 / +0.0021 · COIN-M +0.0100 / +0.0020 · Bybit linear +0.0011 / +0.0029 · inverse +0.0100 / +0.0033 · OKX
USDT +0.0064 / +0.0035 · USD +0.0100 / +0.0027 — three of the last four Binance USDT-M prints negative, every
7-day average positive.

**Ledger, read not re-scored.** **Premium — against:** Oct 6 −0.0119% raw / +0.0041% adjusted, Oct 7
**−0.0561% / −0.0041%** → **33 negative raw closes, Sep 5–Oct 7**. **LTH — against:** BGeometrics (one call,
saved) Oct 5–7 16,508,140 / 16,499,934 / **16,480,393 — a new low**, under Sep 29's 16,483,418; 7d −6,805,
**30d −37,908**, 128,910 under 16,609,303 → NOT YET by the Sep 27 rule (latest day may be revised). **ETF —
flat:** SoSoValue Oct 6 **+$118.9M** (IBIT +122.0, secondary); `d20` 2.25, `d5` 0.17; Oct 7 not published.
**Leg 3 into Oct 12** = +$2.66B (Sep 14–Oct 6) + Oct 7–9: misses only if those three net ≲ −$1.16B. **Fed —
flat:** Polymarket Oct 28 hold 83.5 / +25bp **15.5** / +50bp 0.35 (vol $28.5M). **Rates — flat:** Treasury par
curve 10y 5.27 (Oct 6) / **5.28 (Oct 7)**, 2y 4.79 / 4.77, 30y 5.64 / 5.67, real 10y 2.91 / 2.92 — under the Oct
5 highs (5.31 / 2.95). Oil turned back: Yahoo `BZ=F` 100.58 (Oct 6), 100.20 (Oct 7), ~102.35 on Oct 8 — the
"back under $100" of the Oct 6 pass was intraday only. Two against, three flat, oil reversed; no pre-registered
marker at stake.

**Polymarket BTC** (Gamma, vol $73.8M): ↓$70K **35.5** (25.5 on Oct 6), ↓$65K 18.5, ↓$60K 11.5, ↓$55K 7.5,
↓$50K 5 → 7.5 + 0.56 × 4.0 ≈ 9.7 → **no-new-low ~90.3%** (91.4). ↑$90K **63.5** (78.5), ↑$95K 43.5, ↑$100K
30.5. `cvp[3]` left dated Oct 6. **Hash Ribbons:** Up Sep 1–Oct 7 = 37 days, gap +2.67%; mempool.space retarget
estimate **+5.7%**, Oct 16 ~13:40 UTC (`retarget3` text and time not edited).

**Cross-asset (Yahoo).** S&P **7,818.93 Oct 6 (record close)**, 7,801.77 Oct 7; Nasdaq Composite 27,599.79 /
27,538.69; ICE DXY 101.83 / 102.24; gold 4,187.1 / 4,140.7.

**News (sonnet agent; search and fetch summaries, not verbatim; Reuters, CNBC, Bloomberg bodies not opened).**
**FOMC minutes released Oct 7** (Fed calendar shows "Released October 07, 2026" — `fomc_min`'s derived date was
right): "most participants" saw another increase as likely appropriate by year-end, no count, no 50bp discussion
in the summary; headlines read it as another hike coming with no timing. Market reaction not found; the
agent's core-PCE figures disagree (3.0 vs 3.4) and are not used. **Iran** (Iran International liveblog): Axios —
CENTCOM told to finish preparing for possible resumed major operations, no strike date, no progress in talks,
Qatar awaiting Iran's reply; CENTCOM says traffic including 20M barrels is moving through Hormuz. **Oct 7 drop:**
Bitcoin.com has $412.6M liquidated in one hour, >97% longs, no single trigger; other totals $479–556M — sources
disagree, none used on the page. **Not found:** the Oct 7 10-year auction result, Fed speakers Oct 6–8, any
Strategy 8-K after Oct 5 (EDGAR list may lag), MSCI, Bitget status, Liquid post-mortem, a public Anthropic S-1,
any exploit >$100M or depeg dated Oct 6–8. **SpaceX lock-up:** sources still conflict (Dec 8 for the main
180-day lock-up; the October tranche undated) — prospectus not opened, no `EVENTS` row. Hurricane, CLARITY/SEC,
tariffs, miners: not searched. **Calendar:** BLS October schedule re-opened by the agent — CPI Wed Oct 14, PPI
Thu Oct 15, both 08:30 ET, unchanged.

**Edited (en/pt/es):** `th_p` (one dated Oct 8 block), `mac` Equities (record close), Geopolitics headline (oil),
Scheduled events (landed tail), `bs` `lth` `r` (`st` unchanged). **Corrected, same day (staleness sweep):** the Oct 6 block of `th_p` ("oil, back under $100") and the Geopolitics body ("near $98 on Oct 6, a third session down") described an intraday read as a close — the front-month settled $100.32 / $100.58 / $100.20 on Oct 5–7; both now say so, dated Oct 8. **Left dated Oct 5–6:** `trig_n`, `trig[0..3].d`,
`fal[5]`, `bs` `cbp` / `hash`, `cvp[3]`, the Fed / Rates / ETF `mac` narratives, the catalyst row, `ev`.
**Verified:** parity 187/187, no BS mismatch (the EV / `EVENTS` half of the snippet was not run — neither was
touched); digit tokens equal across languages on the five edited keys; Chrome headless en/pt/es from scratch
copies, 0 console lines ×3, the new figures present in each: **Too early · 0 of 4 families · 1 of 15 active · 4
partial · expert 16% / equal 20%** (Oct 6: 3 partial, 12 / 17). The fourth PARTIAL is the live `fund` row — its
bar is a 7-day average ≤ +0.003%/8h and Binance reads +0.0021 (+0.0033 on Oct 6); a fast row, and by the Sep 21
test not a signal. `CORE` 4%, SOPR (1.0012, Sep 30 data) the one PARTIAL. PT/ES prose was written with the EN,
not reviewed by a second reader.

**Owed before Mon Oct 12 00:15 UTC:** the leg-2 form is the owner's to decide (tally unchanged: raw-Sunday 0/7,
adjusted-Sunday 4/7, any-positive-raw 2/7, weekly-mean 0/7; this week raw −0.021 / −0.012 / −0.056, adjusted
−0.008 / +0.004 / −0.004). To watch: further deposits to `3GPnJf…`, the two large wallets, and any press
attribution of the Oct 7 move.

**Added ~12:50 UTC — the deposit address's full history, and a standing watch (owner asked whether this is a
sale risk and to keep following it).** mempool.space `address/…/txs/chain`, paginated to the first transaction:
`3GPnJfBN4A3zhaHAewQAfcnshf6kNKe2tw` has **204 transactions since 2025-12-23** and has received **11,566.66 BTC**
in total; Oct 7 alone is 73% of it. Inbound by day (≥100 BTC): Apr 27 651.64 · May 28 142.94 · **Jul 13
1,151.01** · Sep 16 210.70 · Oct 6 833.60 · **Oct 7 8,427.62**; fourteen smaller days Apr 10–Jul 10 (1.7–39.7
BTC). **Attribution, stronger but not closed:** Jul 13 is the day The Block / Arkham reported ~3,800 BTC moved
from US-government-labelled wallets to Coinbase Prime (found by search this morning; The Block post 408202) — the
address took 1,151 of it, so the rest went through deposit addresses not in hand. The Oct 7 source wallets remain
unlabelled here. No inbound since Oct 7 18:05 UTC, no mempool transactions (12:50 UTC, BTC ~82.4K). **Size:**
~40% of Binance spot volume on Oct 7, ~a third of the four-week ETF net (+$2.25B), ~2.6% of the ~323.7K BTC the
press attributes to the government. **Why a deposit is not a sale:** Prime is the Marshals' custodian; the
address forwards to the exchange operational wallet within minutes and nothing after that is visible on-chain.
The legal reading (the March 2025 reserve order bars sales of finally forfeited coins; coins from active cases
may fall outside it) is press from the same search, **not read in the order itself**. **Precedent, N=1:** the
Jul 13 deposit came 12 days after the $57.8K low and price rose afterwards — smaller, and one case. **What would
show selling:** nothing on-chain; the Coinbase premium is the nearest proxy — Oct 7 closed −0.056%, wider than
Oct 5–6 but inside September's range (to −0.089%): compatible with selling, not evidence of it. The watch is
written into `MAINTENANCE.md` §5.

---

## 2026-10-07 (02:35–03:00 UTC) — Read: a 15-minute drop to $83,577 with no headline found; nothing changed

Owner asked why BTC was falling and whether there was news. Log only: **nothing on the page changed**, no pass,
no adjudication, 70% not re-scored, page not rendered.

**Tape (Binance).** Oct 6 closed 85,549.93 (H 86,698.99). Oct 7: flat at ~85.5K until 01:45 UTC, then 85,311 →
**83,577** between 01:50 and 02:05 — ~1,850 BTC in three 5-minute bars against 10–40 per bar before it; 83.9–84.1K
by 02:35. The move started through 85,136 (Oct 6 low) and 84,972 (Oct 5 low) and stopped above 83,186 (Oct 1 low),
82,563 (Sep 28 low) and the closed-day SMA20 (~83.5K). 24h: BTC −1.9%, ETH −3.2%, SOL −2.0%.
**Derivatives.** Binance OI 96,142 (01:50) → 95,611 (02:05) → 95,964 BTC (02:20): about 0.5K BTC out and half
back — a stop run, not a large deleveraging. Taker buy/sell 0.51 in the 01:00 hour. Funding prints Oct 6–7:
−0.0025, −0.0016, +0.0022, −0.0007 %/8h (Binance USDT-M; other venues not re-read). Liquidation totals quoted in
press ($330M–$600M) were undated or dated Oct 2 — not used.
**Cross-asset at 02:25 UTC (Yahoo).** ES 7,876.5 (flat), NQ −0.1%, Nikkei −0.8%, Hang Seng −0.8%, gold −0.4%,
DXY 102.05, Brent 101.40 (+0.8%; 100.58 settle Oct 6, so the Oct 6 afternoon "~$98" did not hold). S&P closed
**7,818.93 on Oct 6 — a record close**, above 7,798.99 (closes that carry item; the Equities row says "traded
above it on Oct 6"). 10y 5.27% (Oct 6, `^TNX`).
**News (two searches, three fetches — summaries, not verbatim).** No headline timed to 01:50 UTC. investinglive's
feed for the preceding hours: oil up in Asia on a storm threatening US Gulf output ("first Atlantic hurricane of
2026", 01:19), Iran "expects US response today on Hormuz proposal", Goldman on the rates selloff, an RBI decision
due 04:30 GMT; its 23:27 item had Bitcoin "holding firm near $86,000". TechFlow's wire carries only price alerts
(<$85K at 01:55, <$84K at 02:01), German regulators rejecting Bitcoin.de's MiCA application (02:08) and a $4M
wallet hack (02:03) — neither market-sized. **Cause: not established.** Farside Oct 6 (02:37 UTC): partial −$3.2M (MSBT +7.8, BTC −11.0, others 0.0), **IBIT "-"** — incomplete.

**Added ~03:15 UTC — the item the read above missed (raised by the owner).** Wallets labelled US government moved
**833.6 BTC (~$71.6M)** and 40,285 BNB (~$31.6M) on Oct 6: news.bitcoin.com (published Oct 6 19:50 EDT = 23:50
UTC) puts the BTC at "approximately 11 a.m. Eastern" (**~15:00 UTC**), the first movement since Aug 26 — 568 BTC
from the Potapenko–Turogin (HashFlare) case to Coinbase Prime, and from the Bitfinex-hack wallet a 0.00115539 BTC
test to Coinbase Prime plus 264.86 BTC to a new wallet; ~323,694 BTC left. Crypto Briefing has all 833.6 going to
Coinbase Prime — sources disagree on the split; no tx hash opened, both read through a summarising fetch.
**Timing against the tape:** the 15:00 UTC hour on Oct 6 is the candle that reversed 86,699 → 85,721 (1,185 BTC,
the day's heaviest hour) — coincident with the transfer, cause not shown. The 01:50 UTC drop came ~11 hours after
the move and ~2 hours after that article. **Size:** 833.6 BTC is ~7% of Binance spot volume on Oct 6 (12,614 BTC)
and smaller than an ordinary ETF flow day; a Coinbase Prime deposit is also not a sale (Prime is the Marshals'
custodian). A plausible contributor to sentiment, not an established cause; the "test transaction before sending
the rest" reading (analyst quote) is the part to watch — the next wallet move, not this one.

**Added ~03:10 UTC — the transactions, read on-chain (owner asked whether anything else moved).** Found by
scanning the 42 blocks of Oct 6 12:00–18:00 UTC (blockchain.info `rawblock`) for the reported amounts, then
mempool.space address APIs; tip 970,278. Labels were **not** verified (no Arkham access) — attribution rests on
the press plus the amounts matching: 264.86266967 + 568.73428849 = **833.597 BTC**.
- `bc1qny6adj3ah3j9nw8qv37jwelzhazlpl2f69n2et` (funded 264.863 on 2024-02-28): **15:28 UTC** test 0.00115539 →
  `3GPnJfBN4A3zhaHAewQAfcnshf6kNKe2tw`, rest to a fresh `bc1q2khlx5…` (tx `6fffced1…`); **15:49** all 264.86266967
  → `3GPnJf…` (tx `53db1a73…`).
- `bc1qk2hd2uktr6dj4gppcrsu2cpx5el4mg3q83f9gd` (funded 568.735 on 2025-02-14): **17:45** test 0.0011684 → `3GPnJf…`,
  rest to a fresh `bc1q8cwmp5…` (tx `4d74e411…`); **17:59** all 568.73428849 → `3GPnJf…` (tx `89b8b8b8…`).
So the **whole 833.6 BTC reached one deposit address** — Bitcoin.com's "264.86 BTC to a new wallet" was the
14–21-minute intermediate hop, and its "~11 a.m. Eastern" is early: the transfers ran **15:28–17:59 UTC**, i.e.
*after* the 15:00–15:20 reversal from 86,699, so the timing coincidence noted above is withdrawn. The deposit
address was swept within 15–35 minutes into pooled transactions (16:04, 18:34) paying `3MqUP6G1daVS5YTD8fz3QgwjZortWwxXFd`
(118,638 txs — an exchange operational wallet) and two other addresses: ordinary exchange deposit handling, which
shows neither a sale nor its absence. **Anything else:** both source addresses and both hops are at **0 BTC**, no
mempool transactions; nothing after 17:59 UTC from them. The two large wallets read directly are untouched —
`bc1qazcm76…wczt` 94,643.49 BTC and `bc1qa5wkga…9hz6` 69,370.18 BTC (dust-only since September). **Not checked:**
the rest of the ~323.7K BTC the press attributes to the government (addresses not in hand), and the BNB leg.
**One thing the press did not report:** the same deposit address took **95.69 BTC on Sep 16** (22:14 UTC; 60.64 +
18.82 + 16.23 from three `bc1q` addresses), swept eight minutes later — if that address is the government's Prime
deposit, "first movement since Aug 26" is wrong; whose deposits those were is not established.

---

## 2026-10-06 — Research pass: 70% held a second time, the Hash Ribbons call made (stays PARTIAL), calendar extended to Jan 2027

The pass due Oct 4, run two days late at the owner's request, after the adjudication below. `an_asof` → Oct 6.
No threshold, weight, band, window, falsifier or trigger changed; no `st` changed. Reads Oct 6 ~15:00–16:30 UTC;
`data.json` is the Oct 6 06:15 build (on-chain through **Sep 29**, `sth_realized_price` Oct 5, FRED through Oct 2,
ETF through Oct 5; `stale: ["onchain"]`).

**Counter-scenario: ~70%, left, on this ledger (written before the number).** The five residual items of Sep 21,
against their Sep 27 readings. **Fed — for:** payrolls +29K / 4.2%, July −10K and August +133K after −60K of
revisions (bls.gov, opened by the news agent); Oct 28 hike 64.5% → **16.5%**, hold 81.5% (Gamma, vol $27.0M).
Deferred, not removed: two 2026 hikes in total 66.5%, three 9.65%, no cut 95.8%; ISM services 54.9, prices
**74.0** (PRNewswire release, Oct 5). **Rates — against:** Treasury par curves (CSV, direct) 10y 5.29 (Sep 30) →
5.24 → 5.28 → **5.31 (Oct 5)**, real 10y 2.93 → 2.88 → 2.92 → **2.95**, 30y 5.66 — past both Sep 27 figures (5.18
/ 2.85); press has an intraday 5.33 ("24-year high", Trading Economics — secondary). **ETF — faded, not failed:**
SoSoValue daily Sep 28–Oct 5: +31.1, +66.2, −148.7, +102.7, +189.8, **−89.9**; `d20` 2.71 → **2.08**, `d5` +0.12.
Farside Oct 2 complete at +189.9 with **IBIT +158.2** (closes the carry item); Oct 5 IBIT +69.9, FBTC −74.5, ARKB
−85.2. **LTH — flat:** low still Sep 29 (16,483,418); Oct 3–5 16,526,293 / 16,550,910 / **16,508,140**; 7d −5,528,
**30d −15,267**, 101,163 under 16,609,303 → the Sep 27 rule reads NOT YET. **Premium — flat/against:** 31 negative
raw closes, Sep 5–Oct 5 (Oct 5 −0.0209 raw / −0.0079 adjusted). Beside the ledger: oil back under $100 (Yahoo
`BZ=F` 102.25 Oct 2 — which settles the Oct 3 102.70/102.25 item in Newsquawk's favour — 100.32 Oct 5, ~98.2 Oct
6); market no-new-low 88.4% → **~91.4%** (↓$60K 9.5, ↓$55K 7.5 → 7.5 + 0.56 × 2); price 86.6K, range 82,563–87,220
since Sep 28. Fed and oil for, rates and flows against, LTH and premium flat, no pre-registered marker at stake: no rule-driven move
and no measured reason for a judgement one. The gap to the market is now ~21 points (was ~18); `th_p` says so.
`th_t` and `fal[1]` unchanged.

**Hash Ribbons — the reasoned call, owed since Sep 28: stays PARTIAL.** BGeometrics `hashribbons` (two calls, the
second saved): Up Sep 1–Oct 5 = **35 days**; 30d/60d 964.4 / 940.4 EH/s = **+2.55%** (peak +3.09% Oct 2). Actual
Oct 3 retarget **−0.03%** at height 969,696, 07:16 UTC (mempool.space API) — neither the +0.17% in `ev.retarget2`
nor the −0.33% of the Oct 3 estimate; next est. **+3.6%**, ~Oct 16 20:50 UTC. Every Up run in the 1,461-day
window was listed. The series opens on 2022-10-06 already Up and stays Up to 2022-11-26: the run **contained the
Nov 21, 2022 low**, at least 47 days in. Bear-phase runs that preceded lower lows: 28 days (Feb 26–Mar 25, 2026),
plus 2–7-day flickers in Jan and Apr–Jun 2026. (The classic buy cross of that bottom is the Jan 14, 2023 one, after the Nov 27–Jan 13 Down spell — the Oct–Nov run did not *mark* the low, it was merely in force through it.) So run length separates nothing — an Up run of ≥47 days was in
force *at* a cycle low and a 28-day one preceded a lower low; 35 days sits between them. No persistence rule is
written (unlike `lth` on Sep 27, there is no reading of this field that the window supports). The row's "after
capitulation" is the same question as whether the low is in, and it stays PARTIAL until that is answered
elsewhere. Not tested: what a run does once past 52 days in a bear phase — no instance in the window.

**Polymarket (Gamma, ~15:05 UTC; `cvp[3]`).** Yearly market vol $73.1M: ↓$70K 25.5, ↓$65K 14.5, ↓$60K 9.5, ↓$55K
7.5, ↓$50K 5 (book 4/6), ↓$45K 3.65, ↓$40K 2.95; ↑$90K **78.5**, ↑$95K 55.5, ↑$100K 36.5, ↑$110K 17.5. Recession
by end-2026 7.5% (end-2027 33.5%). Market-structure law in 2026 2.95% / CLARITY signed 4.85% — two contracts,
quoted as "3–5%"; the agent's "13%" snippet is not reproduced.

**Tape (Binance).** Oct 5 O 86,530 / H 86,999.11 / L 84,972.01 / C 85,766.87; Oct 6 ~86,630 at 15:00 UTC. A
fourth failure under 87,220–87,396. Closed-day SMA20 83,391 · SMA50 79,505 · SMA100 71,564 · SMA200 71,618; 200W
66,186. RSI14 64.6. F&G 73. **Funding, %/8h, last print (Oct 6 08:00) / 7d avg** (standing rule, context only) —
Binance USDT-M −0.0016 / +0.0033 · COIN-M +0.0053 / +0.0025 · Bybit linear +0.0001 / +0.0031 · inverse +0.0043 /
+0.0036 · OKX USDT +0.0044 / +0.0038 · USD +0.0047 / +0.0030: one negative print, every 7-day average positive.
Binance OI 98,659 (Oct 4 16:00) → 94,734 BTC (Oct 6 12:00). Yahoo closes Oct 5: S&P 7,773.95, Nasdaq Composite
27,477.31 (record, per press), DXY 102.17, gold 4,156.8; S&P ~7,834 intraday Oct 6, above the 7,798.99 record
close — the Oct 6 close was not available at this pass.

**Strategy (EDGAR, opened by the news agent through a summarising fetch — figures primary, wording not).** Oct 5
8-K: **334 BTC for $28.7M at $85,838.80**, funded by $15.7M of MSTR stock and $13.0M cash; **848,000 BTC**, cost
$63.97B, avg $75,440.70; STRC buyback 740,634 sh / $73.7M ($547.2M left); USD Reserve $4.88B. Period label
unresolved (rendered "Oct 1–4"; a snippet says Sep 28–30) — the page says neither. Sep 28 8-K re-read: 1,665 BTC,
**MSTR ATM 1,469,165 sh / $246.2M** — the Sep 30 edit recorded the purchase and missed that common-stock issuance
had resumed; the row says so now. **MSCI:** nothing announced by Oct 6. The Block (Sep 1) gives implementation as
"December 2026" against the November review in MSCI's own PDF (read Sep 17) — the page keeps the primary.

**News, secondary unless marked (sonnet agent; WebFetch summaries, not verbatim).** Oil: G7 release of up to 100M
barrels, **OPEC+ kept November targets** (Oct 4; CNBC/UPI headlines), Hormuz shipments "returning toward pre-war
levels" (Trading Economics); an AFP report of a new East-West pipeline halt on Oct 5 was contradicted by Bloomberg
sources the same day — unresolved, and a Houthi claim on Khurais (Oct 4) is snippet-only. **Logan:** FXStreet
dates the "additional 50 bps or more" to **Oct 1 23:40 GMT**; original still not found. Goolsbee (BNN Bloomberg,
Oct 2): "plenty of room for anything to be on the table". JPMorgan (Feroli, via press): a very strong CPI would
be needed to make October live; expects December. Bitget: no completion statement, no failure report. No exploit
>$100M dated Oct 3–6; September hacks $766M (PeckShield via Cointelegraph, snippet). Liquid post-mortem: still
not found. Anthropic: nothing new; no public S-1 found. **SpaceX lock-up:** two secondary sources a day apart
(Oct 9 / Oct 24 / Dec 8 attributed to the 424B4; Oct 10 / Oct 25 / Dec 9) — prospectus not opened, so narrative
mention only, **no `EVENTS` row**. A 10-year auction Oct 7 ($39B) rests on one newsletter. Stated cause for the
Oct 5 dip: none found. **Rejected:** a "+137K bpd" OPEC+ snippet (2025 meeting), a Brent $88.41 snippet (undated),
Yahoo's ATH of $128,198 (its own Oct 2 and Oct 5 pages say $126,198).

**Calendar at publishers (haiku agent).** Re-confirmed, no date moved: BLS payrolls Nov 6 / Dec 4, CPI Nov 10,
PPI Nov 13; BEA Oct 29 (GDP advance + September PCE), Nov 25; Fed Oct 27–28, Dec 8–9 (SEP); ECB Oct 29; BoJ Oct
29–30. **Added past Dec 11** (carry item): `cpi_nov` Dec 10, `ppi_nov` Dec 15, `ecb_dec` Dec 17, `boj_dec` Dec
17–18, `pce_nov` Dec 23, `fomc_jan` Jan 26–27, 2027 (all `'p'`); `deribit3` Nov 27, `deribit4` Dec 25 (`'s'`,
last-Friday rule, third-party); `ism_oct` Nov 4 (`'d'` — ISM's third-business-day rule, not a printed date);
`retarget3` Oct 16 (`'s'`). **Not used from the agent:** "minutes released October 7" (the bracketed gloss shows
it was inferred — `fomc_min` stays `'d'`), its "~Oct 9" retarget date (the timestamp it quotes is Oct 16), and
Treasury "Nov 2" (the financing-estimates release; `refund` stays Nov 4, `'s'`). congress.gov blocked again: `cr`
stays `'s'`. BEA has no January 2027 dates yet.

**Edited (en/pt/es).** `an_asof`, `mac_h`, `ev_asof` → Oct 6; `th_p` (seven windows, the Oct 6 re-score replacing
the Oct 1 / Oct 2 interim blocks, week 52); `cvp[3]`; `bs` `hash` / `lth` / `cbp` `r` and the `fund` fallback;
`trig_n`, `trig[0..3].d`; `mac` Fed, Rates, Dollar, ETF, Recession, Geopolitics, 2nd catalyst, Strategy, Scheduled
events, Equities; `fal[5]`; `ev.fomc_oct` plus ten new `ev` entries and `EVENTS` rows. EN written here; PT/ES
mirrored by a sonnet agent against a digit-token checker (every changed EN line and its PT/ES counterparts must
carry the same numbers). **Not edited:** Liquidity (one stale figure fixed by the sweep: "the 10-year reaching 5.18%" → 5.31%, Oct 5) and Trade rows (not re-researched — `mac_h` now dates them Oct
6 on no new reading; say so at the next pass), Credit, `resv`, `puell` fallback, `ph_notes`.

**Readings, verified by rendering** (Chrome headless; en, pt, es via a `btc_lang` setter on scratch copies; 0 console
lines ×3; parity 187/187, no BS/MAC/EV mismatch, 47 `EVENTS` ids all with text; digit-token checker 37 changed EN
lines, 0 mismatches): **Too early · 0 of 4 families · 1 of 15 active · 3 partial · expert 12% / equal 17%** (Sep
27: 13 / 17). `CORE` **4%**, unchanged — the one PARTIAL is now SOPR (1.0033 on Sep 29 data), not Puell (1.16);
README sentence updated, `og-card.html` stat unchanged, `og.png` not regenerated. Events table: 37 rows, first
Oct 7, last Jan 27, 2027. Not verified: the PT/ES prose beyond its numbers was sampled (`th_p`, `hash`,
`trig[0]`, two `ev` entries), not read in full.

---

## 2026-10-06 (earlier) — The Oct 5 adjudication, run ~39 hours late: 2 of 3 a seventh time, and every form of leg 2 misses

Run Oct 6 ~15:00 UTC on the values as they stood at the window (Mon Oct 5 00:15 UTC); legs 1 and 2 were already
recorded in the Oct 4 entry's 00:02 UTC addendum and are re-pulled here.

**Falsifier #6, Oct 5 window: 2 of 3 — not fired, nothing deployed.**
- Leg 1: Binance 1w candle Sep 28–Oct 4 closed **$86,530.00** → fired (the highest of the seven).
- Leg 3: `etf.d20` **+$2.89B** in the Oct 4 20:00 UTC build (commit 2951a24, the last before the window; `etf.d`
  **Oct 1** — the Oct 2 session was missing, the lag MAINTENANCE §2b warns about). With Oct 2 (+$189.8M) the Oct 5
  06:24 build reads **+$2.34B**. Fired on both. (The "+$2.155B + Oct 2" carried since Oct 2 was the forward
  estimate for the window; the arbiter's own figure is the one recorded.)
- Leg 2: Oct 4 close, Coinbase `BTC-USD` 86,507.11 vs Binance 86,530.00 → **−0.0265% raw** → not fired.
  USDT-adjusted **−0.0105%**. Read on the raw Sunday form, per the owner's Oct 1 decision.

Daily raw / adjusted, Sep 28–Oct 5: −0.0518/−0.0058, −0.0302/+0.0078, −0.0807/−0.0157, −0.0369/−0.0019,
−0.0155/+0.0065, −0.0134/+0.0046, **−0.0265/−0.0105**, −0.0209/−0.0079 — the Sep 28–29 and Oct 2–4 pairs reproduce
earlier entries. Forms for the window: raw-Sunday **miss**; weekly-mean raw **−0.0364%** miss; any-positive-raw
**0 of 7** miss; adjusted-Sunday **miss**. The second window, after Sep 14, in which every form misses — the
form question decided nothing. Seven-window tally: raw-Sunday 0/7, weekly-mean 0/7, any-positive-raw 2/7,
adjusted-Sunday 4/7. Streak: **31 negative raw closes, Sep 5–Oct 5**.

**The Oct 12 form is the owner's to decide and is not decided here.** Into that window leg 3 loses Sep 8–11
(−$463M together) and keeps Sep 21–23: from +$2.08B through Oct 5 it misses only if Oct 6–9 net ≲ −$1.0B. The
Sep 21–23 sessions (+$2.06B) leave on Oct 19–21 — the Oct 26 window is where leg 3 is next exposed.

---

## 2026-10-04 (23:30–23:45 UTC) — Short-term read: third test of $87.2–87.4K on a thin Sunday; levels tabled, no directional odds claimed

Owner asked for the odds of another leg up in the short term and for support/resistance. Log only: **nothing on
the page changed**, no pass (the Oct 4 pass is still owed), no adjudication (window Oct 5 00:15 UTC), 70% not
re-scored. **The page was not rendered** — no stage, family count or percentage is quoted here.

**Price (Binance, 23:33 UTC).** Spot **86,614**; Oct 4 candle open, H 86,800 on **7,676 BTC** (Oct 2: 26,498) —
the whole push is the 20:00 UTC 4h bar. Third approach to **87,395.67** (Sep 21) / **87,220** (Oct 2). Oct 3
C 84,753.56. Closed-day SMA20 82,467 · SMA50 78,578 · SMA100 71,043 · SMA200 71,462 (all rising); 20W 70,367 ·
50W 78,211 · 200W 65,839. RSI14 daily 63.7, weekly 61.6. ATR14 2,290. Realised vol 10d **12.3%** vs 30d 36.8% /
90d 37.8%; BB20 75,915 / 89,020. Compression, which says a larger move is due and nothing about its sign.

**Resistance.** 87,220–87,396 · 89,020 (BB upper) · 90,000 · **92,048** (50% of 126,296 → 57,800.19) inside the
87.5–92.5K shelf (10.9% of 365-day daily volume) · **94,589** (Dec 9, 2025 high) · **97,924** (Jan 14, 2026
high) · 100,131 (61.8%). Volume thins above 92.5K (95–105K bins: 6.4% combined).

**Support.** 84,000–84,700 (1h volume node, Oct 3 low 84,456, Oct 2 low 83,888, 38.2% at 83,966) · **82,563**
(Sep 28 low) on SMA20 · 80,126–80,850 (Sep 20–21) · 76,264–79,000 (node 77–79K, SMA50, 50W) · **74,968** (Sep
15 low) and STH realized price **73,897** (Oct 3) · 70,000–71,500 (SMA200/100 and falsifier #6 leg 1) · 65,839
(200W) · 62.5–65K (heaviest volume of the year) · 57,800.19.

**Funding, %/8h, last print (Oct 4 16:00) / 7d avg** — Binance USDT-M +0.0038 / +0.0038 · COIN-M −0.0021 /
+0.0029 · Bybit linear +0.0055 / +0.0028 · inverse +0.0041 / +0.0038 · OKX USDT +0.0048 / +0.0038 · USD +0.0033
/ +0.0033. Low and positive on all six; not an extreme, so not even the two-sided flag of the Sep 21 test.
**Positioning (Binance).** OI 92.5K (Sep 30) → **98,528 BTC** (Oct 4 20:00); global account L/S 1.22, top-trader
position 1.85, taker 0.93 (Oct 3). F&G **65** (74 on Oct 1).

**Premium.** Oct 3 daily close **−0.0134% raw: 29 negative raw closes, Sep 5–Oct 3.** The Oct 4 partial read
positive on a non-simultaneous fetch (+0.008% and +0.19% minutes apart) — a tick, not a reading.
**Added 00:02 UTC Oct 5, the Sunday close (the Oct 5 window's leg 2; adjudication not run here):** Oct 4 candle
C **86,530.00** (H 86,800, vol 7,993), Coinbase 86,507.11 → **−0.0265% raw / −0.0105% adjusted: a 30th negative
raw close, Sep 5–Oct 4**, negative on both forms. Week Sep 28–Oct 4 closed **86,530.00** (leg 1 input).

**Polymarket, October "hit" market (Gamma, 23:34 UTC; vol $2.3M — touch, not close).** ↑87.5K 91 · ↑90K **67.5**
· ↑92.5K 46.5 · ↑95K 32.5 · ↑97.5K 19.5 · ↑100K 11.5; ↓82.5K **59.5** · ↓80K 39.5 · ↓77.5K 24.5 · ↓75K 17.5 ·
↓70K 7.5. (↓85K shows 81.75 although the Oct 1 low was 83,186 — unexplained, not used. The yearly market
returned nothing.) A driftless walk at the 30d vol (reflection principle, 27 days) gives 70 / 36 up and 63 / 43
down for 90K / 95K / 82.5K / 80K: **the market is pricing volatility, not direction.**

**Verdict.** No indicator-derived probability is given: the Sep 21 test found no short-horizon edge in funding,
OI or trend rules. What holds: the trend is up on every average, the bounce (+51.2% at the Sep 21 high) is past
both bear-rally precedents, and a touch of ~90K and a revisit of ~82.5K are each better than even in October —
they are not alternatives. Against: 10y 5.24 / real 2.88 (Oct 1) near two-year highs, HY OAS 3.24, `etf.d5`
+0.19. Scripts were scratch and deleted.

---

## 2026-10-03 (~05:00 UTC) — Funding claim check: "most negative since May" not reproduced; multi-venue read becomes standing

Owner saw a headline that BTC funding is negative, the most negative since May. Checked against the exchanges'
public APIs. Log only: **nothing on the page changed**, no pass, no adjudication, 70% not re-scored, no
threshold touched. The `fund` row (Binance 7d, bar −0.005%) is unaffected and agrees with this read.

**Funding, %/8h (Binance, Bybit, OKX funding-history endpoints; 2026-01-01 → Oct 3 00:00 UTC; OKX from Jun 29).**

| Series | Last print (Oct 3 00:00) | 7d avg | 7d avg last this low | Print last this low |
|---|---|---|---|---|
| Binance USDT-M | +0.0046 | +0.0039 | Jun 30 | Sep 30 |
| Binance COIN-M | −0.0035 | +0.0040 | Sep 10 | Sep 26 |
| Bybit linear | −0.0046 | +0.0032 | Aug 12 | Jul 28 |
| Bybit inverse | −0.0059 | +0.0041 | Sep 14 | Sep 26 |
| OKX USDT | −0.0001 | +0.0030 | Jul 30 | Sep 28 |
| OKX USD | −0.0052 | +0.0034 | Sep 11 | Sep 26 |

Hyperliquid (hourly ×8) last-24h mean +0.0086; Deribit `interest_8h` last-24h mean +0.0057. Binance USDT-M 7d
low of the week: +0.0020 (Sep 29). Negative prints by month, Binance USDT-M: Feb 45/84, Mar 52/93, Apr 58/90,
**May 27/93 (min −0.0092)**, Jun 21/90, Jul 1/93, Aug 0/93, **Sep 5/90 (min −0.0026)**, Oct 0/7.

**Verdict.** Funding is low, not negative: every 7d average is positive (+3.3% to +4.5% annualised). One
shallow negative print on 4 of 6 series; only on Bybit linear is it the lowest since July. "Most negative since
May" fails on prints and on 1d/3d/7d/30d averages alike.

**The headline was not found** (research subagent, ~14 queries; fetched pages are tool summaries, not checked
verbatim). Nearest: CoinDesk Sep 28 — funding "flipped negative… minus 0.3% across major exchanges" (unit
unconfirmed), OI 652K BTC; CoinDesk Sep 30 — OI 625K BTC, lowest since Jan 1; CoinDesk Oct 2 — funding "risen
from around 3% to 10%". The Sep 26–28 dip is in the data (1d avg: Bybit inverse −0.0025 Sep 26, OKX USDT
−0.0013 Sep 27). Coinglass aggregate not read (page returns no numbers to a fetch).

**Trap: the Binance premium index is not funding.** `premiumIndexKlines` daily mean sat at −0.042% to −0.049%
Sep 20–Oct 3 — and −0.040% to −0.053% as a monthly mean in every month of 2026. Funding = P + clamp(0.01% − P,
±0.05%), so P = −0.045% gives ≈ +0.005%; funding turns negative only with P under −0.05%. A perp discount of
that size is the structural offset, not a signal.

**Precedent (Binance spot daily closes).** May cluster: May 5 $80,906 → −21.0% at 30d; May 27 $74,449 → −13.8%
at 7d; low close $58,624.71 Jun 30. Earlier: Feb 6 $70,580 → −6.5% at 30d (worst low −15.0%); Mar 2 → −1.0%;
Apr 17 / Apr 24 → +0.5% / −0.5%. Mixed, as in the Sep 21 test (funding < 0 → long: zero excess 2023–26).

**Positioning (Binance `futures/data`).** OI 109.2K (Sep 22) → 92.5K (Sep 30) → 98.2K BTC (Oct 3); global
account long/short 0.89 → 1.04–1.38; top-trader position ratio 1.88–2.18; taker buy/sell 0.94–1.04.
Deleveraging then a long rebuild in a flat tape — not crowded shorts.

**Decided (owner): check funding on every read**, across venues, and check any funding headline against the
APIs before repeating it. Procedure in `MAINTENANCE.md` §5. Context only — the Sep 21 verdict stands, no score
or trigger reads it. Scripts were scratch and deleted; the endpoints in §5 reproduce the table.

---

## 2026-10-03 (early read, 02:45–04:50 UTC) — Oct 2 closed under Oct 1, a 28th negative premium close, IBIT's Oct 2 flow still unpublished

Owner asked whether anything changed since the 17:53 UTC read, then for the ETF session. Log only: **nothing on
the page changed**, no pass, no adjudication, 70% not re-scored. **The page was not rendered** — no stage, family
count or percentage is quoted here.

**Price (Binance).** Oct 2 candle O 84,880.05 / H 87,220 / **L 83,888** (18:00 UTC hour) / **C 84,518.01** — under
the Oct 1 close; the low extended past the 84,300 logged at 17:53. Oct 3 ~84,670 at 02:45. Week Sep 28–Oct 4 in
progress at ~84.7K (leg 1 fails only below ~$70K).

**Premium — carry item closed.** Oct 2 daily close **−0.0155% raw / +0.0065% adjusted**: **28 negative raw
closes, Sep 5–Oct 2**. The Oct 3 partial (−0.018%) is a tick, not a reading.

**Derivatives.** Binance OI 95,639 → **98,937 BTC between the 20:00 and 21:00 UTC prints** with price flat at
~84.5K; 97,895 at 02:00 — back near the pre-payroll level (99,532) without the price. Observed, not explained.
Funding 0.0012% (16:00) → 0.0046%/8h (00:00). F&G 72 → **67**.

**Rates and closes.** Treasury par curve CSV (direct), Oct 2: 10y **5.28**, 2y **4.83**, 30y 5.63, real 10y
**2.92** — 1bp under the Sep 30 highs. Yahoo daily: S&P 7,722.72, Nasdaq Composite 27,190.86, DXY 101.92, gold
4,172.1, Brent (`BZ=F`) **102.70** — Newsquawk's wrap gives a Brent settle of **102.25**: unreconciled.

**Polymarket (Gamma, ~02:47 UTC).** Oct 28: hold **82.5** / +25bp **17.5** (vol $24.3M). BTC (vol $72.5M):
↑$90K 69.5, ↑$95K 49.5, ↑$100K 39; ↓$60K 13, ↓$55K 9.5 → 9.5 + 0.56 × 3.5 ≈ 11.5 → **no-new-low ~88.5%**.

**ETF — Oct 2 session incomplete.** Farside table (direct, curl with a browser UA; read 02:50, 04:39 and 04:50
UTC): FBTC +29.3, MSBT +2.4, others 0.0, **IBIT "-"**, partial total **+$31.7M**. SoSoValue (the arbiter's
source) still ends Oct 1. Leg 3 at the Oct 5 window stays **+$2.155B + the Oct 2 session**; on the partial it
misses only if IBIT prints ≲ −$0.69B.

**LTH — carry item closed** (BGeometrics `long-term-hodler-supply-btc`, one call): Oct 2 **16,512,328** (Oct 1
16,488,727; low still Sep 29 16,483,418); 7d −26,493, **30d −46,712**; 96,975 under 16,609,303. Sep 27 rule
applied mechanically: **NOT YET**. Row not edited.

**Retarget estimate changed sign** (mempool.space, 02:45 UTC): **−0.33%**, 34 blocks, ~08:27 UTC Oct 3 — against
the +0.17% in `ev.retarget2` and +0.13% at 17:53. Not edited: the row drops off at the end of UTC Oct 3 and the
actual figure is the pass's input for the hash row. (A press digest says +0.86%; the estimate above is the one read.)

**Build `5ebb4e9` (Oct 2 19:10 UTC).** HY OAS 3.12 → **3.24** (Oct 1), `sth_realized_price` 73,604.8 (Oct 1), RRP
1.5; on-chain still Sep 25, `stale: ["onchain"]` unchanged.

**News (sonnet agent — WebFetch summaries and search snippets, nothing verbatim).** **Oil:** still no headline for
the afternoon turn — Newsquawk US wrap: the morning fall was France releasing diesel and crude stocks plus the G7
"up to 100mln barrels", then prices "reversed course into the close on no clear headline catalyst". **Goolsbee**
was a Fox Business interview: "will not rule out any decision at the next meeting" (investinglive 17:09, summary).
**Logan** (Newsquawk wrap, summary; original and time not found): policy rate "needs to increase an additional
50bps or more". **The morning pushback — carry item closed on secondary sources:** Williams ("no need for
urgency") and Jefferson (investinglive 10:27; Yahoo/Reuters snippet). **Bitget:** one snippet says the remaining
services reopened Oct 2 08:00 UTC; no explicit completion statement found (CNBC 403). **ISM services:** Mon Oct 5
10:00 ET per a third-party calendar; ismworld.org required a login. **Nothing found:** Iran after 14:00 UTC Oct 2,
a crypto-native shock Oct 2–3, Anthropic, a stated cause for BTC's 87.2K → 83.9K. MSCI / Strategy snippets were
undated — not used. OPEC+ Oct 4: targets expected unchanged (tokenpost Sep 30, summary).

## 2026-10-02 (third read, 16:38–17:53 UTC) — The reversal timed to oil, not to a data print; the day's gain fully returned

Owner asked for the cause of the reversal, then for a re-check. Log only: **nothing on the page changed**, no
pass, no adjudication, 70% not re-scored.

**Timing (Yahoo 5-minute closes for `^TNX`, `BZ=F`, `DX-Y.NYB`, `ES=F`, `GC=F`; Binance for BTC).**

| UTC | Brent | 10y | BTC | |
|---|---|---|---|---|
| 12:30 | 99.52 | 5.168 | 86,829 | payrolls |
| 13:30 | 99.27 | 5.209 | 86,908 | slow give-back, oil still falling |
| 14:15 | **98.53** | 5.193 | 86,536 | oil low — stockpile-release headlines (investinglive 14:17) |
| 14:50 | 100.29 | 5.237 | 85,530 | oil turned; BTC lost $86K at 14:25–14:30 |
| 16:00 | 101.54 | **5.271** | 85,480 | |
| 17:53 (CNBC feed) | **102.47** | **5.281** | **84,800** | Brent +0.2% on the day; 10y +4.7bp on the day |

**Two legs.** 13:00–14:15: ~3bp of give-back with oil falling — ordinary fade of the first reaction. From 14:20:
another 7–9bp in step with a ~$4 Brent recovery, gold down ($4,222 → $4,165), dollar up, S&P futures off their
high — an inflation-shaped move, not a growth one. **The proximate cause is oil. The headline that turned oil
was not found:** investinglive carries no oil item between 14:17 and 16:07, and Trading Economics' three Oct 2
Brent notes describe only the morning fall (G7 to consider releasing up to 100M barrels; Pentagon weighing a
further carrier; three tankers attacked in Hormuz this week; Trump reportedly planning to resume bombing after
the midterms). A plain unwind of the morning sale is not excluded. **Ruled out:** factory orders (14:00, 0.1% vs
0.1%); no Fed speaker between 12:30 and 17:09. All press items here are WebFetch summaries of headline pages.

**New at 17:09 UTC — Goolsbee:** "Labor market is steady, inflation side of Fed's job is more important"
(investinglive headline + one-line summary; speech not opened). First Fed remark after the print, and it leans
against the relief. Polymarket Oct 28 unchanged at hold 81.5 / hike 18.5 (vol $23.9M).

**Closes a carry item from this morning.** The pre-payroll fall in hike odds (35.5 → 23.5%): investinglive
Oct 2 10:27 and 08:25, "key Fed members push back against October rate hike bets" / "dovish Fed comments signal
low appetite for tightening" — headline-level, the members are not named there.

**State at 17:53.** BTC day candle O 84,880.05 / H 87,220 / L 84,300 / last ~84,800 — **under the Oct 1 close**,
the whole post-payroll gain returned. Coinbase − Binance on the partial day −0.019% raw (would be the 28th
negative close). Binance OI 96,446 BTC (16:00); funding 0.0012%/8h at the 16:00 print (0.0100% at 08:00). 10y
5.281 / 2y 4.837 / 30y 5.632; DXY 101.91; S&P +0.73%, Nasdaq +1.18% (investinglive: Nasdaq at an all-time high)
— equities kept the gain BTC gave back. Polymarket BTC: ↑$90K **69** (80.5 at 12:35), ↑$100K 38.5; ↓$60K 13.5,
↓$55K 9.5 → 9.5 + 0.56 × 4.0 ≈ 11.7 → no-new-low ~88.3%. Press (search summary): >$120M of shorts liquidated
in 24h on the way to $87K — consistent with a derivatives-led push. Payroll figures corroborated by a second
outlet (cryptopotato: 29,000 / 4.2%). ETF Oct 2 session unpublished; retarget est. +0.13%, 78 blocks; F&G 72.
No new commits on `origin/main`.

**Not on the calendar:** ISM services next week (investinglive "week ahead") — date not opened at ISM.

## 2026-10-02 (later) — Payrolls +29K: the rates relief reversed inside four hours and price was rejected under the Sep 21 peak

Owner asked for the jobs number, then for rates, the dollar and a short-term read, then to commit. Same status
as the entry below: **not the pass, not an adjudication**, `an_asof` Sep 27, 70% not re-scored, nothing structural
changed. Two reads: **12:32–12:35 UTC** (minutes after the release) and **16:34 UTC**.

**The release (BLS Employment Situation, Oct 2 12:30 UTC).** Nonfarm **+29K** (consensus 84K CNBC / 90K
Bloomberg), unemployment **4.2%** (4.1), average hourly earnings **+0.1%** (+5c to $37.81); July revised
+21K → **−10K**, August +162K → **+133K**. **Source quality:** bls.gov refuses curl (Access Denied / "website is
busy"), so both pages were read through the WebFetch summarizer — the summary page (`empsit.nr0.htm`) and Table
B-1 (`empsit.t17.htm`) agree on +29K; unemployment, earnings and revisions rest on the summary page alone. The
same summarizer misread a Treasury column earlier today: re-read the release directly at the pass.

**Reaction, two snapshots.**

| | pre (≤12:29) | 12:35 UTC | 16:34 UTC |
|---|---|---|---|
| 10y (CNBC quote feed) | 5.216 (Yahoo `^TNX`, 12:20) | **5.172** | **5.268** (day range 5.157–5.271) |
| 2y | — | 4.723 | **4.833** (4.693–4.833) |
| DXY | 102.06 | 101.86 | 101.95 (101.67–102.13) |
| Polymarket Oct 28: hold / +25bp | 75.5 / 23.5 (12:05) | **86.5 / 14.0** | **81.5 / 18.5** (vol $23.8M) |
| BTC (Binance) | ~86.6K | 87,220 high, ~86.8K | **85,230** (day 84,520–87,220) |
| Binance futures OI (BTC) | 99,532 (11:00) | 99,214 (12:00) | **96,446** (16:00; 99,721 at 14:00) |

The first move was the textbook one (weak labour → yields and dollar down, hike odds down, BTC up); by 16:34
the 10-year and 2-year were **above** the Oct 1 Treasury closes (5.24 / 4.78) and at the day's highs. **Cause of
the reversal not established** — nothing was read between the two snapshots. S&P 7,721.55 (+0.72%), Nasdaq
+1.22%, VIX 15.68, Brent 101.34, gold −0.84% at 16:34.

**Price.** The post-release high **$87,220 did not exceed the Sep 21 peak ($87,395.67)** — a second rejection
there, 0.2% short. OI fell ~3.3K BTC between 14:00 and 16:00 as price lost $86K: a small long flush, not a
liquidation event (no liquidation feed was read). Daily RSI(14, simple) 72.5 and funding 0.0100%/8h at the 08:00
print, 0.0010% predicted at 16:34. MAs (Binance daily closes, read 12:35): 20d 82,187 · 50d 78,190 · 200d 71,420.
Coinbase − Binance **intraday** −0.030% (12:35) and −0.019% (16:34) — tick snapshots, not readings (§2b).

**Derivatives (Deribit public API, 12:35).** DVOL 36.4. Oct 30 expiry: 85,578 calls / 33,761 puts (P/C 0.39),
largest strikes 95K C (23,398), 90K C (14,097), 100K C (13,203). All expiries P/C 0.55.

**Polymarket BTC (Gamma).** 12:35 → 16:34: ↑$90K 80.5 → **70.5**, ↑$95K 57.5 → 53.5, ↑$100K 44.5 → 40.5;
↓$60K 13.5 → 12.5, ↓$55K 8.5 → 9.0 → 9.0 + 0.56 × 3.5 ≈ 11.0 → **no-new-low ~89.0%**.

**The short-term read given to the owner at 12:35 — and what happened to it.** "Bias up, test of $87.4–90K,
fragile: led by leverage, Coinbase premium negative, RSI > 70; failure signal = rejection at $87.4K with high
OI → $82–84K." Four hours later the failure branch is the one in play (rejection, OI down, yields reversed),
with price still above $85K. Recorded as given; it was a positioning read, not a scored forecast, and no marker
rests on it.

**IPO supply (sonnet agent, mostly search snippets — nothing here reached the page).** **OpenAI:** confidential
draft S-1 May 22, confirmed Jun 8; Altman to Fortune Sep 12 (page read by the agent): "I would say not 2026".
No other $5B+ listing found with a date inside the window: xAI merged into SpaceX, Databricks conflicting
(CEO "not this year" vs aggregators' Q4–Q1), Kraken Q2 2027, Jio ~$4B undated, Fannie/Freddie undated; Oura,
Holtec and Bamboo postponed Sep 29–30. **SpaceX lock-up is staggered** (Investing.com Jun 22, read by the agent):
employee tranches of 7% at 70/90/105/120/135 days (the last two ≈ Oct 10 and Oct 25 by day count), 28% after Q3
earnings in November (date not found), everything else at 180 days = Dec 8; Musk and select holders Jun 13,
2027. Aug 6 tranche ~911.5M shares / ~$116B (snippets). **Not added to `EVENTS`:** dates are secondary and the
prospectus was not opened — a candidate row for the pass, since the November tranche, the Anthropic roadshow
(Nov 9–26) and `capend` (Nov 9–19) share a month. Renaissance (Sep 9, read): US IPO proceeds $146B YTD, SpaceX
~$75B of it.

**Edited (en/pt/es):** `th_p` (payroll sentence appended to the Oct 2 one), `ev.fomc_oct` (18.5% after
payrolls), the `mac` events row (payroll outcome, post-release pricing). `nfp_sep` left to drop off by itself.
**Verified:** parity 187/187, 37 `EVENTS` with text; Chrome headless en/pt/es, 0 console lines ×3, payroll
sentence present in each; stage **Too early · 0 of 4 families**.

## 2026-10-02 — Interim check, before payrolls: Anthropic re-dated to Nov 9–26, October hike down to ~24%, premium 27 negative closes

Owner asked what moves BTC next, how things stand and when Anthropic lists, then asked for it to be recorded.
**Not the pass** (stays Sun Oct 4) and not an adjudication: `an_asof` stays Sep 27, 70% not re-scored, no threshold,
weight, band, window, falsifier, trigger or `st` changed. Reads Oct 2 ~11:45–12:10 UTC — **before the 12:30 UTC
jobs report, which is not in this entry**. `data.json` is the Oct 2 06:15 build (on-chain through Sep 25, FRED
through Sep 30, ETF through Oct 1).

**Anthropic.** EDGAR, direct (curl): full-text search `"Anthropic, PBC"` over S-1 / S-1/A / 424B4 since Jun 1
returns two hits, both SpaceX S-1/As; the company browse for "anthropic" lists 34 names, all third-party SPV
funds — **no public S-1**. Press, **search summaries and aggregator pages only, Bloomberg itself not opened**:
Bloomberg Oct 1, "Anthropic Is Said to Plan Pre-IPO Investor Day as Listing Nears" — investor day **Oct 14** at
the San Francisco headquarters, marketing "as early as the week of November 9", trading before Thanksgiving
(Nov 26); a Bloomberg Oct 2 headline repeats "before Thanksgiving"; Yahoo/Seeking Alpha "as early as
mid-November". Valuation $1.8–2T and proceeds "up to $100B" are aggregator figures — not used on the page.
Reuters Sep 5 (via CNBC) had the listing around the Nov 3 midterms, and snippets disagree on before/after; the
Oct 1 report supersedes it. **Derived, not reported:** a confidentially submitted S-1 must be public 15 days
before the roadshow, so a Nov 9 start implies a public filing by ~Oct 25. The Nov 9–26 span overlaps `capend`
(Nov 9–19).

**Ledger, read not re-scored.** (1) **ETF** (SoSoValue, direct): Oct 1 **+$102.7M** (issuer split IBIT +195.6 /
FBTC −60.7 / BITB −6.9 is secondary); `d20` **2.89**, `d5` 0.19. **Leg 3 at the Oct 5 window** = +$2.155B + the
Oct 2 session (window drops Sep 3 +730.9): misses only if Oct 2 nets ≲ −$0.65B. (2) **Premium** (Coinbase
BTC-USD − Binance BTCUSDT daily closes): Oct 1 **−0.0369% raw / −0.0019% adjusted** — **27 negative raw closes,
Sep 5–Oct 1**; no form fires. (3) **Fed** (Polymarket Gamma, 12:05 UTC, vol $22.6M): hold **75.5%** / +25bp
**23.5%** / +50bp 0.45% (63.5 / 35.5 on Oct 1) — cause not established. (4) **Rates** (Treasury par curve CSV,
direct): Oct 1 10y **5.24**, 2y **4.78** (−10bp on the day), 30y 5.61, real 10y **2.88** — first step back from
the Sep 30 highs (5.29 / 2.93). A WebFetch summary of the same page gave "2 Yr 4.10", which is the 1.5-month
column; the CSV is the figure. (5) **LTH** (BGeometrics `long-term-hodler-supply-btc`): Oct 1 **16,488,727**
(Sep 29 low 16,483,418; Sep 30 16,487,197) — still under 16,609,303; **30-day change not recomputed** (rate
limit hit on the second call), so the row is not re-read. Net since Oct 1: Fed and rates for, ETF for (one
session), premium unchanged.

**Price (Binance).** Oct 1 close **84,880.05**; Oct 2 ~86.4K at 12:05 UTC, intraday high **86,912.75** — 0.55%
under the Sep 21 peak of 87,395.67, not exceeded. Week Sep 28–Oct 4 in progress at ~86.4K (leg 1 fails only
below ~$70K). F&G 72. **Polymarket BTC** (Gamma, vol $72.3M): ↓$60K 13.5, ↓$55K 8.5 → 8.5 + 0.56 × 5.0 ≈ 11.3 →
**no-new-low ~88.7%** (88.1 Oct 1). ↑$90K **77.5** (68.5), ↑$95K 57 (48.5), ↑$100K 44 (34.5). `cvp[3]` left for
the pass. Retarget (mempool.space): **+0.18%**, 112 blocks left.

**Macro / crypto (sonnet agent + two direct searches; secondary unless said).** **ISM manufacturing Sep 54.5**
vs 54.6 in August, prices paid **77.9** (+6.8) — ISM release on PRNewswire fetched by the agent; closes the Oct 1
"not confirmed" item (the 54.6 seen then was August's). Payroll consensus 84K (CNBC Oct 1) or 90K (Bloomberg
Sep 26) / 4.1%. **Bitget:** every page found on the Oct 2 08:00 UTC full restart is a pre-announcement; **no
post-event confirmation found** — carried. Iran (Oct 1): Trump to decide "very soon" between a strike and talks;
Iran confirms it received the US response via Qatar. **Brent Oct 1: sources disagree** ($97.3 / $100.2 / $102.3
settle) — not quoted on the page. OPEC+ Oct 4: rollover expected. No Oct 1–2 MSCI announcement or Strategy
purchase/sale found; exchange failures, depegs and Mt. Gox moves were **not searched specifically**.

**Rejected.** Search hits "September US Jobs Report: 119,000 / 4.4%" are the delayed September **2025** report.

**Calendar.** `EVENTS` 36 → **37**: added `anthropic_day` Oct 14 (`s`); `anthropic` span Oct 1–31 → **Nov 9–26**
(`m:1`, `s`). `ev_asof` **stays Oct 1** — no publisher schedule was re-opened today.

**Edited (en/pt/es):** `ev.anthropic`, `ev.anthropic_day` (new), `ev.fomc_oct` (23.5% Oct 2), the `mac` events
row (FOMC pricing, Anthropic clause), `th_p` (one dated Oct 2 sentence). **Left dated Oct 1:** `trig_n`,
`trig[0..3].d`, `fal[5]`, every `bs` row, the Fed / Rates / ETF `mac` narratives. **Verified:** parity 187/187,
no BS/EV mismatch, 37 `EVENTS` all with text; Chrome headless en/pt/es from scratch copies, 0 console lines ×3,
31 calendar rows each, both Anthropic rows and the `th_p` sentence present in each language; stage **Too early ·
0 of 4 families** (the signal count and percentage were not read off this render).

## 2026-10-01 — Interim check: ETF streak ended, LTH supply at a new low, 10-year 5.29%; leg 2 stays raw for Oct 5 (owner)

Owner asked to close the carry list, refresh data, check news and the calendar. **Not the pass** (stays Sun Oct 4,
after payrolls — owner's choice today) and not an adjudication: `an_asof` stays Sep 27, 70% not re-scored, no
threshold, weight, band, window, falsifier, trigger or `st` changed. Reads Oct 1 ~13:05–14:30 UTC; `data.json` is
the Oct 1 06:15 build (on-chain through Sep 24, FRED through Sep 29, ETF through Sep 30).

**Leg 2 — owner's decision, Oct 1, four days before the window: the pinned raw Sunday close governs Oct 5.**
Asked with the four-form tally (raw-Sunday 0/6, adjusted-Sunday 4/6, any-positive-raw 2/6, weekly-mean 0/6) and
this week's closes, with no form near firing: raw −0.0518 / −0.0302 / **−0.0807** (Sep 28–30), adjusted −0.0058 /
+0.0078 / −0.0157. Streak: **26 negative raw closes, Sep 5–30**. Sep 30 is the second-widest of the record —
**the page's "widest were −0.080% on Sep 15 and 16" was wrong**: Sep 17 closed −0.0893 (already in the Sep 21
entry's series); `trig[0]` corrected. Oct 1 partial candle swung −0.055 → +0.050 within the hour: not a reading.

**The Sep 27 ledger, read not re-scored — both "for" items turned.** (1) **ETF** (SoSoValue endpoint, direct):
Sep 30 **−$148.7M**, ending nine inflow sessions (Sep 17–29); by issuer FBTC −125.6, BITB −13.6, IBIT −9.5
(secondary — Farside 403). `d20` 2.80 → **2.88** only because Sep 1 (−236.5) rolled out; `d5` 0.77 → **0.27**.
**Leg 3 forward read:** the 20-session window at Oct 5 starts Sep 4 (drops Sep 2 +101.1 and Sep 3 +730.9), so `d20` = **+$2.05B + (Oct 1 + Oct 2)**; it misses only if those two sessions net ≲ −$0.55B (cushion was $1.21B at Sep 28).
(2) **LTH** (BGeometrics free endpoint, through Sep 30): Sep 26 16,568,935 → **16,483,418 on Sep 29, a new low**
(−2.23% from the record), 16,487,197 Sep 30; 7d −16,768, **30d −93,728**, 122,106 under the Aug 11 trough. The
Sep 27 rule (PARTIAL iff 30d > 0 or supply > 16,609,303) applied mechanically: **NOT YET**; the four-day rise the
Sep 27 pass called ~1.7σ was noise. Row text rewritten (it opened "Off its low"). (3) **Fed** — for: Polymarket
Oct 28 hold **63.5%** / hike 35.5% (vol $20.2M), flat on Sep 30; Kashkari Sep 30 "still too high" (CNBC headline,
secondary); CME ~37–39% hike (press). (4) **Rates** — further against: Treasury par curve Sep 30 (agent, primary
page): 10y **5.29**, 2y 4.88, 30y 5.64, real 10y **2.93**; Oct 1 intraday 5.28–5.34 (press). ICE DXY 101.37 Sep
30, ~102 Oct 1, three-month high (press). (5) **Premium** — unchanged/worse, above. Net since Sep 27: one for,
four against or flat. No pre-registered marker is at stake; the judgement belongs to Oct 4.

**Price / derivatives (Binance).** Closes Sep 28 83,500.01 · Sep 29 83,663.66 · **Sep 30 83,623.60**; range
$82.6–85.6K, peak unchanged $87,395.67. Week Sep 28–Oct 4 in progress at ~$83.6K: leg 1 fails only below ~$70K.
OI 92,474 BTC (Sep 30) → 95,419 / $7.98B (Oct 1). Funding 7d +0.0029%/8h. F&G 74.

**Polymarket BTC** (Gamma, ~13:10 UTC, vol $71.9M): ↓$60K 14.5, ↓$55K 8.5 → 8.5 + 0.56 × 6.0 ≈ 11.9 →
**no-new-low ~88.1%** (87.7 Sep 30). ↑$90K **68.5** (74.5), ↑$95K 48.5 (52.5), ↑$100K 34.5 (38.5). `cvp[3]` left
dated Sep 27 for the pass.

**Hash Ribbons:** Up Sep 1–30 = **30 days**; gap +2.67% (958.0 vs 933.1 EH/s; +2.73 Sep 29). mempool.space
retarget **+0.17%**, Oct 3 ~06:45 UTC. Row stays PARTIAL; the reasoned call is the pass's.

**Data pipeline.** `stale: ["onchain"]` is the freshness rule (`FRESH_DAYS` onchain 3d), not a failure: Actions
green (four runs checked), series advancing one day per build at a ~7-day provider lag (Sep 24);
`sth_realized_price` alone is current (Sep 30). Rendered `CORE` 95% / **4%** (SOPR 1.0029 the marginal PARTIAL).

**Macro (sonnet agent; tools returned summaries, so "primary" means the publisher's page was fetched, not that
the text is verbatim).** No shutdown: CR through Dec 11, House 370–48 Sep 1, signed Sep 2 (Breaking Defense +
others, secondary); BLS October schedule lists the jobs report Fri Oct 2 08:30 ET. ADP Sep **+90K** vs 68K (CNBC);
Chicago PMI 58.8 vs 51.2 (Newsquawk; one headline says 55.8); JOLTS Aug 7.1M. NFP consensus 90K / 4.1% (Bloomberg
Sep 26). **ISM manufacturing (Oct 1 10:00 ET): not confirmed** — one search summary gave 54.6 vs 54.8, identical
to August's 54.6 and possibly the calendar's "previous"; do not quote. Jobless claims 197K: possibly a duplicate
of the Sep 24 print, unverified. S&P 7,651.54 (Sep 30, secondary). Brent: expiring Nov contract 103.53, active
~98, ~96.8 on Oct 1 (press; EIA spot not re-pulled). **Iran:** Trump rejected Tehran's proposal ~Sep 26 (CBS);
Iran received a formal US response Sep 30 (Reuters via Benzinga); no deal. **Saudi East-West pipeline restarted
Sep 22** (shut Sep 11; RTE, Quartz, Hydrocarbon Processing), full capacity 6–8 weeks — carry item closed on
secondary sources. **Canada:** import bans in effect Sep 29 00:01 ET, 68 HTS lines, ~$967M of trade (Dorsey
alert Sep 10, cbtnews) — secondary; no CBP/Federal Register page opened.

**Crypto (sonnet agent).** **Bitget:** USDT withdrawals reopened Sep 30; remaining services Oct 2 08:00 UTC; loss
$387.5M (CEO's revised figure); own proof of reserves 131%; protection fund "above $300M" (crypto.news,
Cointelegraph — no Bitget page opened). Under the bar. **Strategy 8-K Oct 1** (EDGAR acc. 0001193125-26-409863,
via summarizer): STRC rate held at 12.00%, dividends declared, special meeting Oct 28; no BTC line. **MSCI:**
nothing after the Sep 30 close. **Anthropic:** no public S-1; press now says November Nasdaq listing, public S-1
and roadshow in the first half of October, leaked draft prospectus Sep 28 (Reuters via CNBC, 403) — all
secondary. **Liquid:** peg-outs still paused (Sep 28), no post-mortem; outstanding ~602 BTC in one report vs
598.5 here. September hack losses ~$766M (PeckShield/CertiK via PANews). No new exchange failure, depeg or
>$100M exploit Sep 29–Oct 1; no Mt. Gox or government wallet move found. Futures OI lowest since March, IV near
a one-year low (Bitfinex, The Block). Glassnode via FXStreet: LTH share of realized profit 34% → 55% by Sep 29,
sell wall at $85K — consistent with the LTH series above. Oct 30 Deribit max pain ~$76K (secondary).

**Pinned to a primary — CLARITY cloture.** senate.gov (opened in a browser; curl gets 403): Vote **#234**, Sep
15, 2026 02:19 PM, cloture on the motion to proceed to H.R. 3633, 3/5 required, **Yeas 49 / Nays 50 / Not voting
1** (Coons); Republican nays Collins, Hawley, Moran, Tillis. **`nfp_nov`:** BLS December schedule, Employment
Situation for November on Fri Dec 4 08:30. Still secondary: `refund` (Nov 4; treasury.gov 404), `cr` (congress.gov
not reached), the Liquid post-mortem (unpublished).

**Rejected.** The macro agent's "FOMC minutes (Released October 07, 2026)" as a quote from the Fed calendar: the
page fetched directly shows release dates only for past meetings (latest "Released August 19, 2026"). Oct 7 is
kept as **derived** (three weeks after the decision), `s:'d'`.

**Calendar.** Added to `EVENTS`/`ev` (en/pt/es): `bitget` Oct 2 08:00 UTC (`s`), `opec` Oct 4 (`s`), `fomc_min`
Oct 7 18:00 UTC (`d`), `ecb` Oct 29 13:15 UTC (`p` — ECB calendar opened: 28/10 day 1, 29/10 day 2 + press
conference), `boj` Oct 30 (`p` — BoJ schedule opened: "Oct. 29 (Thurs.), 30 (Fri.)"), `deribit2` Oct 30 08:00
UTC (`s`). Updated `retarget2` (time, +0.17%), `anthropic`, `fomc_oct` texts. `ev_asof` → Oct 1 (BLS, BEA, Fed,
ECB, BoJ pages re-opened). Not added: Tether/PSI Oct 9 (a minority-report response date, no price mechanism),
Strategy's Oct 28 meeting (dividend timing), SEC Nov 11 options rule, token unlocks.

**Edited (en/pt/es):** `trig_n`, `trig[0..3].d`, `th_p` (owner's decision; dated Oct 1 ledger read), `fal[5]`
(form for Oct 5), `bs` `lth` `r` (`st` unchanged), `mac` catalyst (Bitget), Strategy, Geopolitics (pipeline date),
Trade (bans in effect), `ev`, `ev_asof`, `EVENTS`. Left dated for the pass: `bs` `hash`/`cbp`, `cvp[3]`, the Fed /
Rates / ETF `mac` narratives, `mac_h`. **Verified:** parity 187/187, no BS/EV/MAC mismatch, 36 `EVENTS` all with
text; Chrome headless en/pt/es, 0 console lines ×3: **Too early · 0 of 4 families · 1 of 15 active · 4 partial ·
expert 16% / equal 20%** — unchanged from Sep 30.

## 2026-09-30 (later) — The Sep 28 adjudication, run two days late: 2 of 3 a sixth time, the raw premium missed by 1.2bp

Owner asked for it after the interim check below flagged it as owed. Run Sep 30 ~13:50–14:05 UTC on the values
as they stood at the window (Mon Sep 28 00:15 UTC); nothing that landed after the window enters the verdict.
Not a pass: `an_asof` stays Sep 27; no threshold, weight, band, window, falsifier or trigger changed.

**Falsifier #6, Sep 28 window: 2 of 3 — not fired, nothing deployed.**
- Leg 1: Binance 1w candle Sep 21–27 (closeTime Sep 28 00:00 UTC) closed **$84,472.00** → fired.
- Leg 3: `etf.d20` **+$2.71B** in the Sep 27 19:09 UTC build (commit 8e7d3c6, the last before the window;
  `etf.d` Sep 25, no US session between it and the window, so no lag caveat); `d5` +2.39, `d60` +6.69 → fired,
  $1.21B over the bar.
- Leg 2: Sep 27 close, Coinbase `BTC-USD` 84,462.14 vs Binance 84,472.00 → **−0.0117% raw** → not fired.
  USDT-adjusted (× Coinbase `USDT-USD` 0.99972) **+0.0163%**. Read on the raw Sunday form, per the owner's
  Sep 27 decision recorded before the window.

Daily raw / adjusted closes (Coinbase Exchange candles, Binance klines), Sep 20–29: −0.0226/+0.0024,
−0.0289/−0.0079, −0.0122/+0.0008, −0.0229/+0.0011, −0.0294/+0.0056, −0.0082/+0.0098, −0.0195/+0.0015,
**−0.0117/+0.0163**, −0.0518/−0.0058, −0.0302/+0.0078. The Sep 20 pair reproduces the Sep 21 entry and the
Sep 22–26 adjusted values reproduce the Sep 27 entry, so the pull is the same series. Forms for the window
(week Sep 21–27): pinned raw-Sunday **miss**; weekly-mean raw **−0.0189%** miss; any-positive-raw-close
**0 of 7** miss; adjusted-Sunday **fires**. Across the six windows: raw-Sunday 0 of 6, weekly-mean raw 0 of 6,
any-positive-raw 2 of 6 (Aug 31, Sep 7), adjusted-Sunday **4 of 6** (Aug 24, Sep 7, Sep 21, Sep 28). The
raw Sunday reading, −0.012%, is the third-smallest miss of the six (Sep 7 −0.003%, Aug 24 −0.006%). Streak: last positive
raw close Sep 4 (+0.0180%); **25 consecutive negative closes, Sep 5–29**. Adjusted has been positive on 7 of
the last 9 closes.

**The Oct 5 form question is open and belongs to the owner.** The Sep 27 decision fixed Sep 28 only and said
any change applies from Oct 5 at the earliest, decided separately. Nothing here pre-decides it; what the record
now says for that decision is the 0/6 vs 4/6 split above, with the same caveat as always: the adjusted form is
the one closer to firing, which is exactly why choosing it while looking at the answer is the retro-edit.

**Counter-scenario held at ~70%.** An adjudication moves the number only through a pre-registered marker, and
none was at stake. The Sep 27 pass's two-sided ledger was re-read in the interim check below (Fed flipped
for, rates further against); that is the Oct 4 pass's input.

**Hash Ribbons (BGeometrics `hashribbons`, read Sep 30):** Up every day Sep 1–29 = **29 days**, past the 28-day
Feb–Mar run that failed. 30d/60d: +1.81 (Sep 20), +2.17 (Sep 22), +2.20 (Sep 24), 1.88 (Sep 26), 2.35 (Sep 27),
**2.72 (Sep 28), 2.73 (Sep 29)** (960.8 vs 935.2 EH/s) — the narrowing the Sep 27 pass described reversed.
mempool.space next retarget now **+0.11%** est. Oct 3 ~06:58 UTC (was −2.84% ~17:15 on Sep 27). The row stays
PARTIAL: outlasting the failed run is not the reasoned call its card requires, and that call belongs to the
Oct 4 pass, not an adjudication.

**Edited (en/pt/es):** `th_p` (six windows, the Sep 28 readings, next Oct 5), `trig_n` (status Sep 30),
`trig[0].d` (sixth window, forms, streak), `trig[1].d` (sixth Monday, +$2.71B at window, +$2.80B / d5 +0.77
through Sep 29), `trig[2].d` (29 days, gap, retarget), `trig[3].d` header — it said "the market prices another"
hike, false since Sep 29 (missed by the interim check below, which fixed the other three sentences), `fal[5]`
(sixth adjudication), Strategy `mac` row ("Next 8-K: Mon Sep 28" → the Sep 28 figures), `ev.retarget2` text and
`EVENTS` time. Left dated for the pass: `bs` `hash` (Sep 1–26) and `cbp` (Sep 26 close) rows. **Verified:**
parity snippet 187/187, no BS/EV mismatch; Chrome headless en + pt/es (`btc_lang` setter on scratch copies),
0 console lines ×3, new strings present; **Too early · 1 of 15 active · 4 partial · expert 16% / equal 20%**.

## 2026-09-30 — Interim check: the October hike un-priced (64.5% → 34.5%) while yields made new highs; the Sep 28 adjudication is still owed

Owner asked for news, what changed and the calendar. Not the research pass (next: Sun Oct 4) and **not the Sep 28
adjudication, which has not been run** — no entry exists and git shows only bot data commits since Sep 27. It is
owed as its own entry (leg 2 on the pinned raw Sunday close, per the owner's Sep 27 decision). `an_asof` stays
Sep 27; 70% not re-scored; no threshold, weight, band, window, falsifier or trigger changed. Reads Sep 30
~13:15 UTC; `data.json` is the Sep 30 06:15 build (FRED through Sep 28, ETF through Sep 29).

**Fed — the biggest move since the pass, and it runs toward the low-is-in path.** Polymarket
`fed-decision-in-october-20260617190323537` (Gamma, vol $14.8M → **$18.8M**): hold 33.5% (Sep 27–28) → 30.5
(Sep 28 15:00) → **47.5 at Sep 29 18:10 UTC** → 55.5 overnight → 54.5 at 12:20 → **65.5 at 12:40 UTC Sep 30**;
hike 25bp **34.5%**, 50+ 0.55%. Two steps, two catalysts: (1) Sep 29 ~14:10 ET, NY Fed's **Williams**: "no need
for urgency", one more hike this year suffices (Investing.com, Sep 30, secondary), on a day with soft JOLTS
(7.079M) and Conference Board confidence **81.9**, lowest since 2014, vs 89.2 consensus (US News/Reuters,
secondary). CME FedWatch per Investing.com: hold 49.1% → **62.9%**. (2) **August PCE (BEA release, primary,
opened):** headline +0.3% m/m / **3.4% y/y**, core +0.2% / **3.0% y/y**; income +0.2%, spending **+0.9%**.
Consensus 3.7% / 3.3% is one secondary source (FXStreet) and it also reports July revised 3.7 → 3.4 — not
checked against BEA tables; do not quote the "miss" size until it is. BTC 12:00–13:00 UTC candle 83,915 →
85,290 (+1.6%), coincident with the release. Rejected: the macro agent's "CME 72.5% hike after PCE" (contradicts
Investing.com's post-release update and Polymarket; likely a preview figure) and its Treasury table (2y 4.20 /
10y 5.06 on Sep 25 contradicts the Sep 27 pass's primary 4.81 / 5.17 — column misread).

**Rates and credit moved the other way.** FRED (`data.json`): 10y **5.24**, 2y **4.92**, real 10y **2.90** on
Sep 28 — each its `hi2y`; Yahoo ^TNX 5.26 (Sep 29), 5.23 intraday Sep 30; Treasury real 10y 2.91 Sep 29 (agent,
primary). **HY OAS 2.80 → 3.02** vs 2.83 average — first time above average in this stretch; the "credit calm"
phrase of Sep 27 no longer holds. Broad dollar 120.33 (Sep 25) vs 200d 119.34, further above the line.
S&P 7,743.41 (Sep 25) → 7,683.69 → **7,670.84** (Sep 29). Gold 4,321 → 4,168 (Sep 28) → ~4,242. Brent front-month
105.28 (Sep 28) → 102.59 → **97.69** intraday Sep 30 (Yahoo BZ=F; first print under $100 since early Sep);
Hormuz exports ~98% of pre-war per Bloomberg summary (secondary). EIA spot not re-pulled.

**Ledger read, not a re-score.** Of the Sep 27 five: Fed flipped **for** the low-is-in path; rates moved further
**against**; ETF still for but fading; LTH and premium not re-read. That is the Oct 4 pass's input.

**Price / derivatives (Binance).** Closes Sep 27 84,472.00 · Sep 28 **83,500.01** (L 82,563) · Sep 29
83,663.66; Sep 30 open, H 85,649.95. Peak stays $87,395.67; range $82.6–85.6K since Sep 23. OI (1d snapshots)
94,518 BTC / $7.98B (Sep 27) → **92,474 / $7.73B** (Sep 30), still deleveraging. Funding 7d +0.0023%/8h.
~$500M liquidations on the Sep 28–29 dip under $83K (Bitcoin.com, secondary).

**ETF (Farside, opened).** Sep 28 **+31.0M** (IBIT +54.8, GBTC −23.2, FBTC −10.9, BTC +10.3); Sep 29 **+66.2M**
(IBIT +51.1, ARKB +33.2, BITB −18.1). Nine inflow sessions Sep 17–29, decelerating hard. `d5` 0.77 reconciles
(346.9+190.7+134.5+31.0+66.2); `d20` **2.80**.

**Polymarket BTC (`what-price-will-bitcoin-hit-before-2027`, vol $71.7M).** ↓$60K 14.5, ↓$55K 9.5 → 9.5 +
0.56 × 5.0 ≈ 12.3 → **no-new-low ~87.7%** (88.4 Sep 27). ↑$90K 74.5 (71.5), ↑$95K 52.5, ↑$100K **38.5** (33.5).

**Crypto (crypto agent; primary where stated).** **Strategy 8-K Sep 28 (EDGAR, acc. 0001193125-26-403417,
read through a summarizer):** 1,665 BTC for $142.7M at $85,681; holdings **847,666**, avg $75,437; STRC buyback
1,534,530 sh / $151.7M; MSTR ATM net $246.2M; USD Reserve $5.02B. Second consecutive buying week — buyer, not
seller. **Bitget:** loss revised to **$387.5M** (Cointelegraph, BleepingComputer); phased restart — BTC Sep 28
08:00 UTC, ETH Sep 29, USDT Sep 30, rest Oct 2; >$464M protection fund said to cover. Under the §2 >$500M bar.
Senate PSI report on Tether/sanctioned addresses, responses due Oct 9 (secondary). CFTC registered Coinbase
Clearing as DCO Sep 28. MSCI: nothing new; feedback closed today. CLARITY: no movement since Sep 15. Not found:
depegs, government/Mt. Gox wallet moves, miner selling.

**Page prose that was false, now dated (en/pt/es).** `trig[3]` said Polymarket "prices a second hike on Oct 28
at ~65%" and the Fed trigger was "moving further"; the events-narrative row said "now priced ~65%"; the `fed` card opened "The market has since moved to the
dots", a present-state claim now false. All three now carry the Sep 27 → Sep 30 figures. The remaining ~65%
mention (`th_p`) is explicitly dated Sep 27 and stays as the dated record until the pass. **Rendered** (Chrome headless, en + pt/es via
`btc_lang` localStorage setter on scratch copies, 0 console lines each; new strings present in all three):
**Too early · 1 of 15 active · 4 partial · expert 16% / equal 20%** (Sep 27: 3 partial, 13/17) — a fourth
PARTIAL on noise rows per §5; not a move.

**Calendar.** `pce_aug` and `msci_close` drop off today. Next: **Oct 2 NFP** (consensus ~90K, UR 4.1%;
Bloomberg Sep 26, secondary) · Oct 2 Bitget full restart · Oct 3 retarget · **Oct 4 research pass** · **Oct 5
window 00:15 UTC** · Oct 7 FOMC minutes (Sep meeting) · Oct 9 Tether/PSI deadline · **Oct 14 CPI** · Oct 15 PPI
(not re-verified) · Oct 16 MSCI results · Oct 20 SEC comment close · **Oct 28 FOMC** (Fed calendar, primary) ·
Oct 29 GDP Q3 (BEA schedule, secondary) + ECB · Oct 30 BoJ · Oct 31 Mt. Gox · Nov 3 midterms. Deribit Oct 30
monthly: no dated source found, not added. `anthropic`: no new information. `ev_asof` stays Sep 27 (publisher
pages not re-opened this check). Not added to `EVENTS`: FOMC minutes, ECB, BoJ — candidates for the pass.

## 2026-09-27 — Research pass: 70% held on a two-sided ledger, the Trade row had carried an expired statute, leg 2 stays raw for Sep 28

The pass due Sep 24, run three days late at the owner's request, with the interim check below as its first
half. `an_asof` → Sep 27. No threshold, weight, band, window, falsifier or trigger changed; no `st` changed.
Reads Sep 27 ~03:10–04:40 UTC; `data.json` is the Sep 26 19:09 build (on-chain through Sep 19, FRED through
Sep 24, ETF through Sep 25) — the 06:00 build had not run when the page was rendered.

**Counter-scenario: ~70%, left, on this ledger (written before the number).** The Sep 21 residual — why the
report sits ~18 points under the market — named five items. Against the low-is-in path: **Fed** — an Oct 28
hike 45.5% → **64.5%** (+0.85% for 50bp; Polymarket `fed-decision-in-october-20260617190323537`, vol $14.8M),
two 2026 hikes in total 52% / three 39.8%, no 2026 cut 96.55%; **rates** — Treasury par curves (primary,
fetched by the macro agent): 10y 4.96 (Sep 22) → 5.11 → **5.18 (Sep 24)** → 5.17 (Sep 25), 2y 4.71 → 4.87 →
4.81, real 10y 2.63 → 2.76 → **2.85** → 2.83, 30y 5.49 (Sep 25); the Sep 21 ledger's 5.00 / 2.62 are both
exceeded. For it: **ETF** `d20` 1.76 → **2.71**, seven inflow sessions Sep 17–25 (Farside: 159.5, 433.0,
999.0, 714.7, 346.9, 190.7, 134.5); **LTH** off its Sep 22 low (below). Unchanged: **premium** — 22 negative
raw closes, Sep 5–26. Beside the ledger: the market's no-new-low read ~88.4% (flat since Sep 21), price
$83–85K through the yield spike and a 13% Binance OI flush. Two for, two against, one flat, market flat:
no rule-driven move and no measured reason for a judgement one. `th_p` carries the dated re-check; `th_t` and
`fal[1]` unchanged.

**`lth` stays NOT YET — and the reading rule is written down now, before it binds.** BGeometrics
`/v1/long-term-hodler-supply-btc` (free endpoint served through Sep 26, not the ~7-day lag of the scored
series): new low **16,494,957 on Sep 22** (−2.16% from the record), then four rising days to **16,568,935 on
Sep 26** — highest since Aug 31. 7d +53,144; 30d −21,035; 40,368 under the Aug 11 trough. The +73,979 four-day
rise is the largest of 65 four-day windows since Jul 24, but those windows run mean −17,460 / σ 43,010, so it
is ~1.7σ above zero and ~2.1σ above the mean — the Puell problem in slow motion. Two of the three facts the
Sep 17 move rested on still hold (below the trough, 30d negative). **Rule from here: PARTIAL when the 30-day
change turns positive or supply clears 16,609,303.** A reading convention, not a threshold change.

**Leg 2 — owner's decision, Sep 27, before the window.** Asked, with the adjusted form positive on every
close Sep 22–26 (+0.0008, +0.0011, +0.0056, +0.0098, +0.0015) and so almost certain to fire a switched
trigger tomorrow: **keep the pinned raw Sunday close for Sep 28; any form change applies from Oct 5 at the
earliest, decided separately.** Recorded in `trig[0]` and MAINTENANCE §2b. The sixth adjudication is Monday's
entry; nothing here pre-reads it.

**Two rows were false on the page, not merely stale.** (1) **Trade (`mac[7]`).** It said collection of the
10% Section 122 surcharge "continues while the appeal pends" and that the Canada 338 tariff "was paused at
its Aug 19 deadline". The surcharge **expired by statute on Jul 24** (150 days from Feb 24; Proclamation
11012), replaced the same minute by **Section 301 forced-labour tariffs of 10% / 12.5% on 60 economies**
(USTR press release and whitehouse.gov action, Jul 23 — primary pages listed by search, not opened; EY,
Holland & Knight, C.H. Robinson agree). The Canada 50% duty **took effect Aug 22** after a three-day
suspension; scope modified Sep 15; Sep 8 proclamations make some lines **import bans from Sep 29** (GHY,
internationaltradeinsights.com — secondary). The Sep 17 entry's "re-check found no dated change" was wrong:
the row carried an expired statute for ~9 weeks. Stay dates settled: Federal Circuit administrative stay
**May 12**, stay pending appeal **Jun 11** — both dates the carry list had were right, for different orders.
Not a scoring input; `e` unchanged. (2) **Dollar (`mac[3]`)** still said the index "holds below its 200-day",
false since the Sep 18 print (119.51 vs 119.36) that the `fed` row had already acted on Sep 23. Also stale:
`mac[5]` narrated September outflows after seven inflow sessions; `cvp[1].tip` said "Spot is 1.22× today"
(Aug; 84.5K / 52.9K ≈ 1.60× now) — sentence removed, the multiple is interpolated in `th_p` already.

**Brent: a price feed, and it disagrees with the press.** EIA `RBRTED` (spot FOB, release Sep 23): Sep 8–12
106.12 / 109.51 / **120.98** / 118.06, Sep 14–18 121.25 / **130.80** / 127.84 / 121.18 / 119.66, Sep 21–22
116.15 / 114.89. The page's "near $107 on Sep 15" was press futures; press put futures ~$104 on Sep 25. Both
quoted, labelled; spot/front-month divergence is itself a stress sign. Saudi East-West pipeline: restart
reported (Hydrocarbon Processing headline), date not pinned.

**Strategy (EDGAR, primary).** Sep 21 8-K (Sep 14–20): **950 BTC for $75.7M at $79,670**, no ATM common,
STRC buyback 1,771,238 sh / **$174.0M**, holdings **846,000**, cost $63.80B, avg **$75,416**, USD Reserve
$5.04B. Sep 24 8-K: Item 8.01, special meeting Oct 28 on daily dividend record dates. mNAV 0.86× basic /
1.12× EV (bitcointreasuries.net snippet, Sep 26). **MSCI:** the "delay"/"results" documents the agent surfaced
are the Oct 10, 2025 extension and the Jan 6, 2026 results (both opened) — the Sep 30 / Oct 16 / November
review dates rest on the Aug 2026 PDF read Sep 17 and stand.

**Crypto items.** Liquid: 598.5 BTC outstanding, Blockstream refused a ransom (The Block, Sep 11); promised
post-mortem not found. Bitget: $351.6M (Bloomberg, CoinDesk), $387.5M in one later report; withdrawals
suspended; >$464M protection fund said to cover — under the bar on either figure. BitMEX shut Sep 23 04:00 UTC,
withdrawals open. Deribit Sep 25: ~$15.9B, max pain $75K reported, no move. CLARITY 49–50 (senate.gov roll
call still not fetched — secondary only); Polymarket law-in-2026 6.4%. Recession (Polymarket) 9%. S&P
(Yahoo chart API): 7,551.81 (Sep 16) … 7,764.70 (Sep 21) … **7,743.41 (Sep 25)**; the 7,798.99 Aug 13 record
confirmed. Hash: mempool.space next retarget **−2.84%**, ~Oct 3 17:15 UTC (previous +4.16%).

**Rejected.** The macro agent's "Fed commentary" (Bowman and Waller arguing for cuts, Miran for 50bp, CME
85.5% cut on Oct 28) is 2025 content under 2026 search dates — contradicts the Sep 16 hike and Polymarket;
nothing from it is used. Its recession snippets (11–14%) replaced by the direct Gamma read.

**Calendar at publishers (haiku agent).** Confirmed: BEA PCE Sep 30 / Nov 25, GDP Oct 29; BLS payrolls Oct 2 /
Nov 6, CPI Oct 14 / Nov 10, PPI Oct 15 / Nov 13; Fed Oct 27–28 and Dec 8–9 (`fomc_oct`/`fomc_dec` → `'p'`);
Mt. Gox Oct 31 (`'p'`); SEC Reg Crypto Assets comments close Oct 20 (Federal Register). Not re-verified:
`refund` (treasury.gov 301), `cr` (congress.gov 403), MSCI (Sep 17 PDF), `nfp_nov` (agent's excerpt says
"October data" — inconsistent). Added `retarget2` (Oct 3, `'s'`). `anthropic` text: possible slip to
November (secondary). `ev_asof` → Sep 27 on that basis. Also on the BLS page, not added: JOLTS Sep 29.

**Readings, verified by rendering** (Chrome headless; en, and pt/es via a localStorage setter served from a
scratch copy — `--lang` does not reach `navigator.language` here; 0 console lines in all three; parity
187/187, no BS/MAC/EV mismatch): **Too early · 0 of 4 families · 1 of 15 active · 3 partial · expert 13% /
equal 17%** (Sep 21: 4 partial, 16/20). `CORE` **9% → 4%** (95% at the 2022 bottom unchanged): SOPR 1.0062 left its PARTIAL band on the Sep 19
data; Puell 0.8926 is the marginal one (its Sep 16–20 series: 0.888, 0.943, 1.039, 0.893, 1.078). Per §5,
the move is noise-dominated; the stage did not move. README headline and `og-card.html` stat 9% → 4%; the
`th_p` "marginal PARTIALs — SOPR and Puell" sentence reworded so it survives either side of the bars.

**`og.png`.** The carry-list label collision was worse than filed: any fixed offset collides again within a
week as the dot crosses the window, and the leader line blocked the whole x=933 column from −15% to −54%.
Captions moved to the top of the plot, leader line dropped, `now` label placed by `place_now_label()` (first
candidate clear of captions and the C4 line). **Regression test** `scripts/test_build_og_card.py`: passes on
the new card; against `git show HEAD:og-card.html` both tests fail (label box 859.6–958.6 × 179.4–198.3 on
the leader line; grid walk hits the old captions at week 49, −33%). Regenerated (week 50.9, −33%), Firefox
headless screenshot.

## 2026-09-27 — Interim check: October hike now priced ~65%, 10y at 5.18%, Bitget $387.5M hack, OI flushed; nothing re-scored

Owner asked for news/data that could move price, open interest and the calendar. Not the research pass (overdue
since Sep 24; `an_asof` stays Sep 17) and not the Sep 28 adjudication. No rule, threshold, trigger, falsifier,
band or UI key changed. Reads Sep 27 ~03:10 UTC, so Sep 25 and Sep 26 candles are closed.

**Price (Binance daily, closed).** Sep 25 H 85,255.00 / L 83,183.00 / C 84,099.99; Sep 26 H 84,473.58 /
L 83,798.00 / C 84,433.10. Peak stays **$87,395.67** (Sep 21); no lower low; range $82.9–85.3K since Sep 23.

**ETF (Farside, 200 with a browser UA).** Sep 24 **+190.7M** (IBIT +162.6, FBTC +12.9, MSBT +10.2, EZBC +4.9,
BITB +4.1, BTCW −4.0; the Sep 24 entry's +28.1M partial was IBIT-pending); Sep 25 **+134.5M** (IBIT +97.0,
FBTC +49.3, BITB −11.8). Seven straight inflow sessions Sep 17–25, decelerating. `data.json` (Sep 26 19:09
build, `etf.d` Sep 25): `d5` +2.39, **`d20` +2.71**, `d60` +6.69, AUM 108.4.

**Sep 28 window preview, not adjudication.** Leg 1 needs a −17% day to miss; leg 3 is fixed at `d20` 2.71 (no
session before 00:15 UTC Mon). Leg 2 rides on the Sep 27 close: raw Sep 25 **−0.0082%**, Sep 26 **−0.0195%**,
Sep 27 −0.019% intraday → streak **22 negative raw closes, Sep 5–26**. USDT-adjusted positive every day
Sep 22–27 (last negative Sep 21, −0.0079), so the form split recurs; the design-review call
belongs to the adjudication entry.

**Open interest (Binance `openInterestHist` 1d, 00:00 UTC snapshots, not closes).** 109,189 BTC / $9.45B
(Sep 22) → **94,518 BTC / $7.98B** (Sep 27), **−13.4%** in coin terms, the drop concentrated Sep 23–24 with
the $87.3K → $82.9K leg. Global long/short account ratio 0.89 (Sep 22) → 1.29 (Sep 26–27): fewer contracts,
more accounts long. Funding 7d +0.0038%/8h, neutral. Deribit quarterly expiry Sep 25 (~$16B notional,
call-heavy, reported as ~37% of Deribit BTC OI) rolled off with no move (Sep 25 range 2.5%). Context only —
the Sep 21 (later) entry found leverage data carry no edge; no checklist row reads OI.

**Fed / rates.** Polymarket `fed-decision-in-october-20260617190323537` (Gamma, vol $14.8M, liq $3.0M):
**hike 25bp 64.5%**, hike 50+ 0.85%, hold 33.5% — from hold 54.5 / hike 45.5 on Sep 17. Settles the research
agent's conflicting snippets (64/36 vs ~51/50). FRED unreachable from here (curl empty over HTTP/2 and 1.1), so
yields are the Sep 26 build's: 10y **5.18%**, real 10y **2.85%**, 2y **4.87%** on Sep 24 — all three at their
two-year highs (`hi2y` = value); the Sep 21 residual-weight ledger cited real 2.62 / nominal 5.00. Sep 25
unknown here (Kitco Sep 25 speaks of "5.2% yields"). HY OAS 2.80 vs 2.83 average — credit calm.

**Polymarket BTC (event `what-price-will-bitcoin-hit-before-2027`).** ↓$60K 14, ↓$55K 8.5 → 8.5 + 0.56 × 5.5 ≈
11.6 → **no-new-low ~88.4%** (87.3 Sep 24). ↑$90K 71.5, ↑$95K 48.5 (52.5), ↑$100K **33.5** (38). ↓$70K 32.5,
↓$65K 18.5.

**Other readings.** Hash Ribbons Up every day Sep 1–26 = **26 days**, 30d/60d +1.88% on Sep 26; ratio has
eased three days (2.20 Sep 24 → 1.91 → 1.88), not a turn; the 28-day comparison lands Sep 28. On-chain tail in
`data.json` is Sep 19, `stale:['onchain']` stands. **Puell not quoted as a move:** `data.json` 0.8926 (Sep 19),
the Sep 24 entry's 0.943 and bitcoin-data `/last` 1.078 (Sep 20) are the same series on three different days
(Sep 17 / 19 / 20) — daily noise, not a provider mismatch *(corrected the same day by the pass above, which
pulled the series)*.

**News Sep 24–27 (research agent, WebSearch snippets only, secondary unless stated).** **Bitget hack**
(CoinDesk Sep 25, parameter.io): $351.6M, with one later report at **$387.5M** *(the pass above found only
$351.6M in Bloomberg/CoinDesk; "revised" overstated it)*; Circle + Tether froze ~$318K; attacker holds
63K+ ETH. Below the §2 ">$500M exploit" tightening bar as reported; withdrawal/solvency status not found — the
one item to re-check before the Sep 28 entry. Equities Sep 25 S&P +0.5% to 7,743.41; gold ~$4,290 capped a
weekly loss; Brent ~$106 with US–Iran Hormuz talk (Sep 25, snippet). Strategy: nothing since the Sep 21 8-K;
next Mon Sep 28. MSCI: feedback Sep 30, results by Oct 16 (secondary; matches the primary dates already in
`EVENTS`). CR funds the government to Dec 11 (already `cr`). CLARITY: no new vote. Not found: exchange
withdrawal halts, depegs, Mt. Gox / government wallet moves, Fed speeches dated Sep 24–27.

**Calendar.** Next in `EVENTS`: Mon 00:15 UTC adjudication; Sep 30 PCE (Aug) + MSCI feedback close; Oct 2 NFP;
Oct 14 CPI; Oct 16 MSCI results; Oct 28 FOMC. PCE/NFP/CPI publisher dates **not** re-verified this check, so
`ev_asof` stays Sep 17. Nothing added; `bitmex` and `deribit` rows drop off by themselves.

**Assessment.** The macro side moved against the counter-scenario the report now rates 70%: an
October hike went from minority to ~65% priced and yields sit at cycle highs, yet price held $83–85K and ETF
inflows continued. That tension is the research pass's input, not an interim re-score. Deploy trigger heads into
Sep 28 at 2 of 3 unless the Sep 27 raw close prints positive.

## 2026-09-24 — Interim check: ETF flows +$2.86B four-week, premium twenty negative closes, `fed` card prose corrected; the research pass was not run

Not the research pass scheduled for today and not an adjudication: `an_asof` stays Sep 17, the 70% is **not**
re-scored, no rule, threshold, weight, trigger, falsifier or band changed. Owner asked whether news or the
day's ETF flows change the recommendation; answer: no. All reads Sep 25 ~01:10–01:20 UTC, so the Sep 23 and
Sep 24 daily candles are **closed** (the last two corrections here came from reading open candles).

**Price (Binance daily, closed).** Sep 23 H 87,278.54 / L **83,500.01** / C 84,397.60 — the Sep 23 entry's low
(83,864.07) was read intraday; no UI key carries it. Sep 24 H 84,942.45 / L 82,874.93 / C 84,410.24. Peak stays
**$87,395.67** (Sep 21); no lower low. Spot ~$84.8K at the read.

**ETF.** Farside (`farside.co.uk/btc/`, 200 with a browser UA; 403 to the research agent's fetcher) and SoSoValue
agree on Sep 21–23: **+999.0 / +714.7 / +346.9M** (Sep 21 is the largest day of 2026 in the SoSoValue series).
Sep 23 by issuer: IBIT +166.3, FBTC +143.2, MSBT +32.4, ARKB +5.0. **Sep 24 partial: +$28.1M with IBIT pending**
(FBTC +12.9, MSBT +10.2, EZBC +4.9, BITB +4.1, BTCW −4.0). SoSoValue had no Sep 24 row; `data.json` carries it at
the Sep 25 19:10 build, not 06:15. `d20` **+$2.86B**, `d5` +2.65, `d60` +5.85 through Sep 23. Leg 3 at the Sep 28
window: Aug 26–27 (+0.232, +0.242) roll off, so it misses only if Sep 24 + Sep 25 net ≲ **−$0.89B**.
Secondary-source slip, recorded because this file tracks them: a flash-news item quoted "IBIT +$166.3M" as Sep 24;
that is the Sep 23 Farside cell.

**Leg 2 (raw, Coinbase BTC-USD vs Binance BTCUSDT daily close).** Sep 23 84,378.31 vs 84,397.60 → **−0.0229%**;
Sep 24 84,385.46 vs 84,410.24 → **−0.0294%**. Streak: **20 negative raw closes, Sep 5–24**. Adjusted not computed.

**Polymarket (Gamma, event `what-price-will-bitcoin-hit-before-2027`, Sep 25 ~01:20 UTC).** ↓$60K 14.5, ↓$55K
10.5 → 10.5 + 0.56 × 4 ≈ 12.7 → **no-new-low ~87.3%** (88.5 Sep 23). ↓$50K 8, ↓$45K 5.15, ↓$40K 3.5. ↑$90K
**70.5** (72.5), ↑$95K 52.5 (53.5), ↑$100K 38 (38). ↓$70K 32.5, ↓$65K 19. Within a point or two; `cvp[3]` (dated
Sep 23) left.

**Other readings.** Hash Ribbons (bitcoin-data.com `hashribbons`): Up every day Sep 1–23 = **23 days**, 30d/60d
**+2.09%** (946.5 vs 927.2 EH/s) on Sep 23; sma_30 ticked down Sep 22 → 23 (947.5 → 946.5), not read as a turn.
The 28-day comparison lands ~Sep 28. On-chain tail advanced Sep 16 → **Sep 17**; `stale:['onchain']` stands.
`puell` 0.888 → **0.943** crossed back over 0.9 (the §5 noise case), so the partial count drops by one — not a
move. FRED: 10y 4.96 (Sep 22), 2y 4.71, real 10y 2.63, HY OAS 2.73; broad dollar still the Sep 18 print (119.51 vs
200d 119.36). Funding 7d +0.0056%/8h; Fear & Greed 71.

**News Sep 23–24 (research agent, snippet level unless stated).** Saxo headline Sep 24 "the ten-year hits a 2007
high" — **not verified**: FRED ends Sep 22 at 4.96 against a two-year high of 5.01; the Sep 24 close arrives with
the Sep 25 build. Equities flat, gold −0.85% to ~$4,251, miners −4 to −5%; Hormuz-reopening hopes cited as the
offset. No Strategy 8-K since Sep 21 (950 BTC, 846,000 held); the next is due Mon Sep 28. CLARITY still stalled
after the 49–50 cloture vote Sep 15, no new vote. SEC tokenized-securities relief (Sep 17) already counted.
Glassnode Week 38: price above True Market Mean (~$77K) and STH cost basis; an LTH supply cluster at $84–85K,
where spot sits. Not used: a "LTH >20% of supply" line (source undated, contradicts the `lth` row's own series)
and the agent's snippet-parsed Polymarket figures (read direct instead). Not found: PCE date confirmation, CME
FedWatch, Mt. Gox / government wallet moves, exchange incidents.

**Assessment.** Nothing here is a §3 event or re-score input. The two live legs: leg 3 has room again, leg 2 has
moved slightly further from positive. Deploy trigger unchanged at 2 of 3 going into Sep 28.

**Edited (three languages, parity 187/187, no BS/EV mismatch):** `trig_n` (Status Sep 21 → Sep 24), `trig[0].d`
(Sep 21–24 closes, twenty in a row), `trig[1].d` (recovery to +$2.86B, the −$0.89B miss condition), `trig[2].d`
(23 days, +2.09%), **`trig[3].d`** — it still said "the dollar leg still holds … the macro composite stays 2 of 3",
false since Sep 23 and contradicting the live `fed` row; now reads the marginal crossing and 1 of 3 — and the
`th_p` ETF parenthetical (+$2.86B through Sep 23, 5-day +$2.65B). Remaining "+$1.76B" hits are all dated to the
Sep 21 window.

**Readings, verified by rendering** (Chrome headless; en by default, pt/es forced via `localStorage.btc_lang` from a
scratch page on the same origin — `--lang` does not switch the page headless; 0 console lines each): **Too early ·
0 of 4 families · 1 of 15 active · 3 partial · expert 12% / equal 17%** (Sep 23: 4 partial, 15% / 20%; the
dropped partial is `puell`, above).

**Not done — the Sep 24 research pass.** Everything under "Carry into the next research pass" in MAINTENANCE
stays open: base-case framing re-score check, leg-2 form review for Sep 28, `lth`/`hash`/`cbp`/`resv` static rows,
README / `og-card.html` stat, Oct 28 FOMC inputs.

---

## 2026-09-23 — Interim check: peak corrected to $87,396 (+51.2%), Polymarket flat at ~88.5%, ETF flows reversed, macro composite PARTIAL → NOT YET

Not a research pass and not an adjudication: `an_asof` stays Sep 17, the 70% is **not** re-scored, no rule,
threshold, weight, trigger, falsifier or band changed. Four items carried from the Sep 21 entries.

**Peak.** The Sep 21 entry quoted $85,845.27 (+48.5%) read at ~14:30 UTC with the day open. The full Sep 21
Binance daily candle: high **$87,395.67**, close $86,620.00 → **+51.2%** off $57,800.19 (87,395.67 / 57,800.19 =
1.5120), still week 11.7. Sep 22 high 86,717.60, close 86,208.56; Sep 23 high **87,278.54** (read ~15:40 UTC,
day open, $117 under the peak), low 83,864.07. No lower low. The Sep 21 entry and MAINTENANCE row are left as
the dated record; `th_p`, `ph_notes[2].tip`, `fal[5]` and `cvp[3].tip` now carry $87,396 / +51.2% in all three
languages.

**Polymarket (Gamma API, Sep 23 ~15:57 UTC, open contracts only).** ↓$60K 13.5% (open copy; a closed-empty and
two settled copies also exist), ↓$55K 9% → interpolated to $57,800 = 9 + 0.56 × 4.5 ≈ 11.5% → **no-new-low
~88.5%**, flat on Sep 21 (~88%). ↓$50K 6.5%, ↓$45K 4.2%, ↓$40K 3.75% — the $40K-over-$45K inversion quoted Sep
21 is gone. Upside cooled: ↑$90K **72.5%** (79), ↑$95K 53.5% (56.5), ↑$100K 38% (39.5). Revisit: ↓$70K 33% (30),
↓$65K 19.5% (flat). `cvp[3]` rewritten on this snapshot, three languages.

**On-chain provider.** Tail still **Sep 16** (bitcoin-data.com `sopr` bare path, read Sep 23 ~15:55 UTC), after
advancing Sep 14 → Sep 16 between the Sep 21 and Sep 23 builds: a ~7-day lag, not a stall. `stale: ['onchain']`
stands. So every valuation row still predates the Sep 18–21 squeeze. Puell crossed 1.0054 → **0.8881** (< 0.9,
PARTIAL) on Sep 16 data — the §5 noise case; not quoted as a move.

**Moved since Sep 21 (not re-scored).**
- ETF (`etf.d` Sep 22): `d20` 1.76 → **2.83**, `d5` 0.01 → **2.01**, `d60` 2.41 → 5.27, YTD −1.45 → +0.26, AUM
  102.5 → 110.8. One of the five items the Sep 21 entry named as holding the residual ~18 points ("`d20` 3.31 →
  1.76 in five sessions") has reversed; leg 3's risk of failing on Sep 28 is gone for now. `th_p` gained a dated
  parenthetical saying so, three languages. `trig_n` / `trig[1]` still read "Status Sep 21" — left for the pass.
- Leg 2: Sep 21 close **−0.0289%** raw (Coinbase 86,594.94 vs Binance 86,620.00) after +0.084% intraday; Sep 22
  **−0.0122%** (86,198.05 vs 86,208.56). Streak: **18 negative raw closes, Sep 5–22**. Adjusted not computed.
- Macro: 2y 4.67 → 4.76 (= its two-year high), 10y 4.94 → 4.96, real 10y 2.62, HY OAS 2.66, M2 y/y 5.66
  (3m 5.39). **Broad dollar 118.21 → 119.51 vs 200d 119.36** (DTWEXBGS Sep 18 print): the dollar leg of the
  composite flipped, so **`fed` PARTIAL → NOT YET (1 of 3)**. It sits 0.13% above its average, so this is a
  marginal crossing; the rule reads it as is.
- Funding 7d +0.0067%/8h; Fear & Greed 70–78.

**Readings, verified by rendering** (Chrome headless, en / pt-BR / es-ES, 0 console lines): **Too early · 0 of
4 families · 1 of 15 active · 4 partial · expert 15% / equal 20%** (Sep 21: 1 · 4 · 16% / 20%). Composition
changed under an unchanged count: `puell` in (stale data), `fed` out (live FRED). STH-MVRV 1.15 on the page (live
price over STH cost $72,763).

**Framing question (item 4).** The thesis banner (`th_t` "projected bottom & buy plan", `th_win_v` Sep–Nov 2026,
core $44–50K) states the base case unqualified while `th_p` puts ~70% on the counter-scenario. §3 keys a thesis
rewrite only to falsifier #2 or a confirmed bottom, neither fired, so bands, window and ladder stay. The ladder
owner chose a one-clause qualifier on `th_t` only: "(the minority case since Sep 21: ~70% that the low is already
in at $57.8K)", three languages, rendered. Rejected: leaving it (the banner contradicted `th_p`) and a two-scenario
banner (a restructure §3 does not key to anything that has fired). The 70% now lives in `th_t`, `th_p` and
`fal[1]` — move all three together.

---

## 2026-09-21 (later) — Two trading-signal tests: leverage data carry no edge; trend-following does not beat buy-and-hold significantly

Reader questions after the adjudication: can leverage data (funding, OI, long/short ratios, liquidation
maps) or trend-following drive trades now? Tested, not adopted. **Nothing in `index.html` changed**; no rule,
threshold or trigger touched. Scripts were scratch and deleted; the rules below are enough to reproduce.

**Snapshot, Sep 21 ~15:00 UTC (Binance/OKX/Bybit public futures APIs).** Binance OI 107.8k → 111.5k BTC
intraday (+3.5%), Bybit −0.9% on its daily row — the venues disagree on the sign. Funding 0.004–0.010%/8h
(baseline). Retail account long/short flipped from 1.45–1.82 (Sep 12–18) to **0.90–0.96** (Sep 19–21)
on Binance; OKX 0.91, Bybit buy ratio 52%. Binance top-trader position ratio 2.19 (69% long), stable.
Liquidation heatmaps (third-party, via X posts through Grok, not verified): long clusters ~$80.1K
(24h/1W) and $75.8K (1M); a ~$314M band ~$86.6K (Hyblock, side unstated); the CoinGlass "short" levels at
$82.2–83.2K were already below price when posted. Hyperliquid whale positions quoted without wallet
addresses — unverifiable. Read: retail net short and baseline funding, so no crowded-long setup; the
at-risk long leverage sits ~7–12% below.

**Test 1 — leverage signals.** Binance BTCUSDT funding (8h, Sep 2019–), Binance USDT-M daily klines, Bybit
linear daily OI (~2020–). Forward 7d/14d return and min-low drawdown, eras 2019–22 / 2023–26. Adversarial
review (separate agent) ran circular-shift permutation (5,000), non-overlapping 14d trade sims with 0.13%
round trip and realised funding carry, and timestamp checks:
- Funding 7d top decile (>0.042%/8h), 2019–22: P(dd14 < −10%) 64% vs 39% baseline, **p=0.036 on 9
  episodes**; return p=0.51. Did not recur 2023–26 (p=0.89); short rule 2023–26 **−2.32%** net.
- Funding < 0 → long: 2019–22 +6.10%/14d (p=0.19); 2023–26 +2.36% vs buy-and-hold +2.00%, zero excess.
- Spearman(funding 7d, ret14) **0.00** (p=0.999) in 2023–26.
- OI/price combinations: p 0.15–0.45. The only p<0.05 cell used next-day OI (look-ahead), discarded.
- 30 p-values, min valid 0.036; nothing survives 0.05/30. Regime shift: days with funding >0.03% fell
  184 → 25 (3 episodes).
Verdict: context only. Extreme funding is a **two-sided** volatility flag (P(dd14<−10%) 52–64% and
P(up7>7%) 47–52%) — size down, don't pick a side. Long/short ratios and liquidations have ~30 days free
history and were not tested. **`data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/` exists from
2021-12 (verified)**: 5-min OI, top-trader and global long/short, taker ratio — the dataset that would test
the retail-flip idea.

**Test 2 — trend-following, rules fixed before running.** Binance spot BTCUSDT daily closes, evaluation
Jun 13, 2018 → Sep 20, 2026 (8.3y). Signal at close t, applied to t+1; 0.1% per side; cash 0%.

| Rule | CAGR | Vol | Sharpe | MaxDD | Trades |
|---|---|---|---|---|---|
| Buy & hold | 36.2% | 62% | 0.81 | −76.6% | 1 |
| **SMA200** (pre-registered primary) | 34.5% | 43% | 0.90 | −64.0% | 65 |
| SMA100 | 49.2% | 43% | 1.15 | −38.5% | 117 |
| Momentum 90d > 0 | 31.3% | 45% | 0.84 | −66.5% | 119 |
| SMA200 + vol target 50% | 30.4% | 35% | 0.93 | −53.7% | 59 |

- SMA200 − B&H Sharpe **+0.09**, 60-day block bootstrap 95% CI [−0.41, +0.64], P(≤0) 0.38. At equal
  risk (B&H at 0.69 weight, 43% vol): 29.2% CAGR, −61.7% MaxDD — the SMA200 gain is small.
- SMA sweep 50–300 (step 25): CAGR 29–59%, no plateau. SMA125 best (Sharpe +0.48 vs B&H, p=0.01) but
  best of 11 — fails Bonferroni (0.0045). SMA100 p=0.08.
- Eras: 2021–22 SMA100 +19% vs B&H −24%; **2023–26 B&H +53% beat every trend rule (36–39%)**.
- With cash at 4%: SMA200 37.1% CAGR.
Verdict: on one asset over 8 years, trend-following lowers volatility and sometimes drawdown but its
risk-adjusted gain is not distinguishable from noise; the literature's effect is multi-asset, century-long.
**Do not switch windows to SMA100/125 on this sample.** Defensible use: SMA200 as an exit/protection rule on
top of a position, not as a return engine.

**State at the Sep 20 close.** $81,178 vs SMA200 $70,540 and SMA100 $68,331; 90-day momentum +26.8%; 30-day
vol 37% → every rule reads long, full size (SMA200 long since Aug 19; last flips Oct 17–Nov 3, 2025).
**Convergence, not designed:** the SMA200 exit (~$70.5K) sits on falsifier #6's leg-1 bar (~$70K); a weekly
close under ~$70K would break both.

---

## 2026-09-21 — The Sep 21 adjudication: 2 of 3 a fifth time, and the pre-registered marker cleared the same morning — counter-scenario 35% → 70%

Adjudication plus the one re-scoring the Aug 24 entry wrote down in advance. Not a research pass: `an_asof`
stays Sep 17, the narrative `mac` rows and the static `bs` rows (`hash`, `cbp`, `lth`, `resv`) are left
for Thu Sep 24. No threshold, weight, trigger, falsifier or ladder band changed.

**Falsifier #6, Sep 21 window (00:15 UTC): 2 of 3 — not fired, nothing deployed.**
- Leg 1: Binance 1w candle Sep 14–20 closed **$81,178.00** → fired.
- Leg 3: `etf.d20` **+$1.76B** as carried by the Sep 20 19:10 UTC build (`etf.d` = Sep 18, the last
  session before the window, so no lag caveat) → fired, **$0.26B over the bar**, down from 3.31 at Sep 14 and
  2.78 on Sep 16; `d5` +0.01, `d60` +2.41.
- Leg 2: Sep 20 close, Coinbase 81,159.64 vs Binance 81,178.00 → **−0.0226% raw** → not fired.
  USDT-adjusted **+0.0024%**.

Daily raw / adjusted closes, Sep 14–20: −0.0182/−0.0042, −0.0797/−0.0077, −0.0801/−0.0021,
−0.0893/−0.0033, −0.0109/+0.0161, −0.0198/+0.0152, −0.0226/+0.0024. Forms from the design review:
pinned raw-Sunday **miss**, weekly-mean raw −0.046% **miss**, any-positive-raw-close 0 of 7 **miss**,
adjusted-Sunday **fires**. So the Sep 14 statement "not load-bearing while every form misses" no longer holds:
one form fires. Per the pinned convention the review stays prospective — any change applies from the Sep 28
window, never this one — and it was not run here.

**The marker.** Aug 24, written in advance: "If this bounce clears +45.7% — roughly $84.2K — without a lower
low, that argument is spent and the probability should go most of the way to the market's." Measured on one
index (Binance), peak-to-peak, intraday highs as the Sep 3 reading was (Sep 3 daily high 82,300.00 verified
this pass): cycle low **$57,800.19 (Jul 1)** × 1.457 = $84,215. Sep 21 hourly highs crossed it in the 08:00
UTC hour (84,174) and 09:00 (85,299); day high **$85,845.27 = +48.5%**, day 82 / week 11.7 off the low. No
lower low. Larger than 2018 (+45.7%, week 3.9) and 2022 (+43.1%, week 8.3) in size, as it already was in
time. Cause, secondary only (The Block, Cryptobriefing, Yahoo/Bloomberg, snippet-level): ~$648M of short
liquidations, Brent back under ~$102, SEC tokenized-securities approval Thursday; Strategy's Sep 21 8-K
reported as **950 BTC bought** (~$75.7M, 846,000 BTC, no ATM equity sold) — a return to buying, not a sale,
so it does not re-arm the capitulation gate. EDGAR filing not opened.

**Polymarket (Gamma API, Sep 21 ~14:30 UTC, open contracts only).** ↓$60K **13.5%**, ↓$55K **9.5%** →
interpolated to $57,800 ≈ 11.7% → **no-new-low ~88%** (75% Sep 17). ↓$50K 7.5%, ↓$45K 4.55%, ↓$40K 5.5%
(inverted against $45K; thin books, quoted as is). **↑$85K settled YES 11:40 UTC Sep 21**; next open rung
↑$90K **79%** (38.5%), ↑$95K 56.5%, ↑$100K 39.5%. ↓$70K 30% (66%), ↓$65K 19.5% (44%). **↓$75K settled YES
Sep 15** (Sep 15 low $74,968) — a re-listed downside contract, not a new-low read.

**Counter-scenario 35% → 70%.** "Most of the way" from 35 to ~88 means past the midpoint (~62); 70 is two
thirds of the distance. Rule-driven, not re-derived: the precedent envelope was the *only* content of the gap
the Aug 24/26 entries named, and it is spent. What holds the residual ~18 points is the part of the Sep 17
ledger that was never the envelope: the Sep 16 hike and a median dot with one more; real 10y 2.62% and
nominal 5.00% at two-year highs; LTH supply below its Coldcard trough and falling (last read Sep 15); `d20`
3.31 → 1.76 in five sessions; and not one positive raw premium close in the seven days before the window.
Not counted: the squeeze itself (price is already the marker; counting it again is double-counting) and the
positive intraday premium on Sep 21 (not a close). **Consequence stated in `th_p`: the counter-scenario is
now the more likely path by the report's own rule, and the ladder is the minority case.** The thesis
paragraph's base-case prose and the bands are not rewritten here — §3's "thesis invalidated" row is keyed to
a *sustained* ~$90K+ (falsifier #2, eight weekly closes), not to this. The Sep 24 pass has to decide how the
page frames a base case that is now the minority reading.

**Readings, verified by rendering** (Chrome headless, en / pt-BR / es, 0 console errors): **Too early · 0 of
4 families · 1 of 15 active · 4 partial · expert 16% / equal 20%** (from 5 partial, 19% / 23% on Sep 17). The
dropped partial is in Capitulation (2 partial now, 3 on Sep 17), on on-chain data still ending Sep 14
(`stale: ['onchain']`); per §5 Puell/SOPR sit inside a day's noise of their bars, so this is not quoted as a
move. README and `og-card.html` stat (9%) left for the Sep 24 pass with the rest of the on-chain refresh.

**Premium streak, measured Aug 24–Sep 21:** the last positive raw close was **Sep 4 (+0.0180%)**; Sep 5–20 is 16 consecutive negative closes. Across the five windows: pinned raw-Sunday 0 of 5, weekly-mean raw 0 of 5, adjusted-Sunday **3 of 5** (Aug 24, Sep 7, Sep 21), any-positive-raw-in-week 2 of 5 (Aug 31, Sep 7). Sep 21 raw was +0.084% at ~15:00 UTC, intraday.

**Peak caveat.** $85,845.27 is the Sep 21 high as of ~14:30 UTC, the day still open; the Sep 24 pass re-reads the peak. The marker being cleared does not depend on it.

**Other readings.** Hash Ribbons: BGeometrics series read Aug 28–Sep 20 (Down Aug 31, Up every day Sep 1–20: **20 days**), 30d/60d **+1.81%** (941.2 vs 924.4
EH/s). Sep 19 retarget **+4.16%** (mempool.space; estimate was +4.67%); next +0.82% est. ~Oct 3. STH cost
basis $71,806 (Sep 20).

**Edited (all three languages, parity snippet clean):** `th_p` (counter-scenario, trigger paragraph, why the
number moved), `fal[1]` (probability), `fal[5]` (fifth adjudication), `ph_notes[2].tip` (marker cleared),
`cvp[3]` `d`/`tip` (Sep 21 snapshot, ↑$90K as the rung), `trig_n`, `trig[0..2].d`. Staleness sweep on 35%,
~75%, 38.5%, 2.78B, −0.080%, 42.4%, "Sep 21", "fifteen": remaining hits are dated statements. `bs` rows 8
(`hash`) and 12 (`cbp`) still carry Sep 15/16 figures, dated — they are research-pass rows.

---

## 2026-09-17 — Research pass: the September hike landed, LTH supply broke its own trough, counter-scenario 40% → 35%

Full research pass, the one the Sep 14 entry deferred until both binaries resolved. `an_asof` → Sep 17.
No threshold, weight, trigger or falsifier changed. One **reading** changed (`lth` PARTIAL → NOT YET) and
the counter-scenario was re-scored. Three calendar items the page carried were checked at the primary
source; one of them was a year-off error.

**The Fed — primary.** federalreserve.gov press release Sep 16 (fetched): target range raised 25bp to
**3.75–4.00%, 12–0, no dissents**; "Inflation remains elevated. Today's policy action will support a
timelier return to the Committee's 2 percent goal." SEP table (fetched): fed funds median **4.1% end-2026**
(June 3.8%) — i.e. one more 25bp hike — 4.1% 2027 (3.6%), 3.9% 2028, longer run 3.2% (3.1%); 2026 dots
**12 at 4.125%, 4 at 4.375%**; core PCE 3.4 / 2.5 / 2.2 (June 3.3 / 2.5 / 2.1); unemployment 4.1% flat
(June 4.3 / 4.3 / 4.2). The Fed row's own tooltip had said "a hike at the September meeting would be a
genuine shock to the window" — the pre-committed reading is honoured below. Pricing after (Polymarket Gamma,
Sep 17 ~02:00 UTC): Oct 28 **hold 54.5% / hike 45.5%**; upper bound ≥4.25% before 2027 72.9%; no cut in 2026
94.9%. CME FedWatch hold 59.5 / hike 40.1 is snippet-only and not used. Market reaction was two-sided: the
18:00 UTC hour ranged $75,065–76,561 and closed $75,632; S&P 500 **7,551.81** (−0.45%, Yahoo chart API),
2.7% under the 7,757.64 record.

**Rates — FRED (primary, Sep 15 prints landed in the 01:56 UTC build):** 10y **5.00%**, real 10y **2.62%**,
2y **4.67%** — all three equal their own two-year highs in `data.json`. HY OAS 2.76, still tight.

**CLARITY Act — secondary only.** Cloture on the motion to proceed failed **49–50** (Sep 15; zero voting
Democrats for, four Republicans against — HomeCryptoInvest, CoinDesk live blog, Bitcoin.com); CoinDesk:
"essentially ends market structure legislative work in the Senate for 2026". Polymarket *law in 2026*
**6.8%** (Gamma, Sep 17). CNBC 403'd, senate.gov roll call not fetched. Regulation is not an input; it
resolved the priced way. The Sep 14 entry's "policy tailwind as a depth argument" no longer has an object
for 2026 and is withdrawn rather than carried.

**`lth` PARTIAL → NOT YET — a reading change, same series, same threshold.** BGeometrics
`/v1/long-term-hodler-supply-btc` (the series the Aug 19 pass quoted; its Jul 24 peak 16,859,102 and Aug 11
trough 16,609,303 reproduce byte-for-byte): **16,506,987 BTC on Sep 15**, −2.09% from the record,
**102,316 BTC below the Aug 11 trough** that was attributed to the Coldcard migration, −135,509 over 30 days,
−37,396 over 7, zero rising days at the tail. The Aug 19 PARTIAL rested on an eight-day recovery; it has
reversed on every horizon. No non-economic event is identifiable this time — long-term holders distributing
into a +42% rally is the economic reading — so the event-contamination convention does not apply. Threshold
"LTH supply rising" → **not met**. Families and stage unaffected (Supply & flows goes 1 active + 2 partial
→ 1 + 1 of 5; the family was not lit either way).

**`resv` stays PARTIAL, on the paywalled reserve leg — but SSR is now sourced.** `/v1/ssr` is free:
**5.95 on Sep 15**, 12th percentile of its 1,460-day window (min 4.58 Jun 30, 2026; **6.80 at the Nov 21,
2022 bottom**). The "SSR low" half of the row reads low on this series; the "multi-month reserve decline"
half still has no free measurement (`exchange-reserve-btc` 403), and `exchange-supply-ratio` — adjacent,
quoted as context only per §2b — rose 14.04% (Aug 18) → **14.18%** (Sep 15). Not wired LIVE: a two-leg
row with one leg sourced would be a spec change dressed as a data upgrade.

**`hash` stays PARTIAL.** BGeometrics state Up **15 consecutive days** (Sep 1–15), 30d/60d gap **+0.73%**
(931.85 vs 925.13 EH/s). Still under the 28 days a Feb–Mar 2026 run failed. Retarget **+4.67% est., Sep 19
05:45 UTC** (mempool.space, fetched).

**`cbp` NOT YET.** Raw daily closes Sep 13 −0.0549, Sep 14 −0.0182, **Sep 15 −0.0797, Sep 16 −0.0801** —
the widest negative closes in the adjudication record; USDT-adjusted −0.0119 / −0.0042 / −0.0077 / −0.0021.

**ETF.** SoSoValue daily: Sep 14 +160.0M, **Sep 15 −450.3M**; `d20` 3.31 → **2.78**, `d5` −0.71B. Sep 16
not yet in the endpoint.

**Polymarket card (Gamma, Sep 17 ~02:00 UTC).** ↓$60K 29.5%, ↓$55K 19.5% → interpolated to $57,800 ≈ 25%
→ **no-new-low ~75%** (77% Sep 7). ↓$50K 15%, ↓$45K 7%, ↓$40K 6.5%. ↓$65K 44%, ↓$70K 66% (52.5%). Upside:
↑$85K 58% (71.5%), **↑$90K 38.5% (49.5%)**, ↑$95K 25.5% (32%), ↑$100K 16.5% (24.5%). Recession by end-2026
**11.5%** (6.5% Sep 7).

**Calendar, checked at source.**
- **MSCI — primary, and the Sep 16 entry's citation was wrong.** The two MSCI URLs the Sep 16 entry leaned on
  are the **Oct 10, 2025 extension** and the **Jan 6, 2026 results** of the *first* consultation (withdrawn,
  no exclusion). The dates themselves survive on the right document: MSCI, *Consultation on Eligibility of
  Non-Operating Companies for the MSCI GIMI* (Aug 2026, PDF fetched) — "feedback … through September 30,
  2026 … announce the consultation results on or before October 16, 2026 … implemented as part of the
  November 2026 Index Review". Its simulation (as of May 2026) deletes **Strategy, Yellow Cake and
  Metaplanet** from ACWI IMI. Strategy's Aug 31, 2026 response letter (PDF fetched) corroborates the
  proposal. The Sep 16 entry is left unedited as the dated record; this is the correction.
- **FTX "cash distribution Sep 30" — withdrawn, a year-off error.** The Sep 30 date is the **2025** third
  distribution. In 2026 FTX paid the fourth on **Mar 31** and the fifth on **Jul 31** (record date Jun 16;
  PR Newswire, FTX on X); no Sep 30, 2026 distribution was found. Removed from `EVENTS`, the events row and
  the catalyst row. It had been carried in the page since at least Sep 2.
- **Mt. Gox Oct 31, 2026** — corroborated (CoinDesk Oct 27, 2025: trustee extended by one year). Press.

**Other.** Strategy's Sep 14 8-K (secondary coverage; filing exists on EDGAR): no BTC bought or sold,
second flat week, 845,050 BTC, $139.3M STRC repurchased. Geopolitics (snippets, labelled as such in the
page): Saudi East-West pipeline shut after an attack ~Sep 12–13, Brent reported ~$107 on Sep 15, Iran–Gulf
talks in Oman postponed. Liquid: block production resumed Sep 10, peg-outs still frozen, ~598.5 BTC
outstanding, Adam Back committed to cover the peg (secondary). Trade: no dated change found since the
Federal Circuit's May stay of the Section 122 ruling (snippet-level; the Sep 16 search found nothing newer,
which is an absence in an index, not established absence).

**Counter-scenario 40% → 35%.** Written as a ledger, both sides, because holding would need its reason stated
after a shock the page had named in advance.
*Against "the low is in":* the hike landed and the median dot adds another; real 10y, nominal 10y and 2y
all at two-year highs; the Coinbase Premium printed its widest negatives of the record on the two days after
the adjudication; ETF `d20` fell 0.53B in two sessions with a −$450M day; LTH supply broke below its
Coldcard trough; recession odds nearly doubled; the market's upside rungs fell 7–11 points; price is 7%
under the Sep 3 peak and the bounce gap to the +45.7% marker widened by retreat.
*For:* no lower low; the market's own no-new-low read moved only 77% → 75%; Hash Ribbons have held Up 15
days; credit spreads are tight; CLARITY's failure was already priced; price holds 7% above the STH cost
basis ($71,295).
The net is one-directional in the evidence and nearly flat in the market, which is why the move is five
points and not ten. **The report now sits ~40 points under the market's ~75%** and that disagreement is stated
in `th_p` rather than argued away. The Aug 24 marker (+45.7% / ~$84.2K without a lower low) still governs
upward.

**Readings after the pass, verified by rendering** (Chrome headless, EN/PT/ES, no console errors):
**Too early · 0 of 4 families · 1 of 15 active · 5 partial · expert 19% / equal 23%** (from 21% / 27% on
Sep 14; the drop is `lth` alone). Families: Valuation 0 + 0 partial of 4, Capitulation 0 + 3 of 5, Supply &
flows 1 + 1 of 5, Macro 0 + 1 of 1. `CORE` reads **9%** against 95% at Nov 21, 2022, on two marginal
PARTIALs (SOPR 1.0034 vs 1.005, Puell 0.8894 vs 0.9) — per §5 that figure is noise-dominated; the README
headline and the `og-card.html` stat moved 4% → 9% with it and `og.png` was regenerated.

**S&P record corrected.** Yahoo chart API, six months of daily closes: the record close is **7,798.99 on Aug 13, 2026**; the 7,757.64 the Equities row carried since Aug 19 was the Aug 7 close, so the Sep 9 carry item's "~1.6% under the record" understated the gap (it was ~2.1%). Sep 16 close 7,551.81 is 3.2% under the true record; Sep 3 close 7,747.71.

**Translation note.** PT/ES for the edited keys were produced by a delegated pass and checked mechanically
(tags, placeholders, entities, amounts). Its brief wrongly said the house style keeps English numerals; it
does not (`$80.342`, `$3,31B`, `0,08%`), and the dollar tokens were re-localised before insertion.

**Staleness set closed**, as bundled since Sep 10: "Brent above $95", "10-year at 4.77% (Sep 3) against a
4.79% two-year high", and the Liquid exploit date (Sep 7 → **Sep 6**). `mac_h` → Sep 17: Trade & tariffs and
Equities divergence re-checked.

---

## 2026-09-16 — Pre-FOMC interim check: CLARITY failed as priced, leg 2 moved further away, nothing re-scored

Same-day check at ~13:30 UTC, **before** the 18:00 UTC FOMC decision. No `index.html` edit, no
threshold, weight, trigger or falsifier touched, `an_asof` stays Sep 7; the counter-scenario (40%)
and all prose updates stay with the Sep 17 pass, per the MAINTENANCE footer.

**Pipeline.** `scripts/build_data.py` run locally changed only the `updated` timestamps in
`data.json`/`history.json` — reverted, not committed. The provider still ends most on-chain series at
**Sep 9** (`stale: ['onchain']`, now 7 days). Puell's history tail reads 1.0825 (Sep 9) → 0.8894
(Sep 10): the same day-to-day noise §5 documents, not a provider revision, so the PARTIAL stands and
stays marginal.

**Readings, verified by rendering** (Chrome headless, `localhost:8931`): **Too early · 0 of 4 families ·
1 of 15 active · 6 partial** — unchanged from Sep 14.

**Falsifier #6, current week (not an adjudication; window is Mon Sep 21 00:15 UTC).** Leg 1: last
*closed* week is still $76,842.01; spot $75,774. Leg 2 raw daily closes: Sep 14 −0.0182%, **Sep 15
−0.0797%**, Sep 16 partial −0.0818% — the widest negative in the adjudication record. Leg 3 (SoSoValue):
daily Sep 8 −46.6M, Sep 9 −120.2M, Sep 10 −282.6M, Sep 11 −13.3M, Sep 14 +160.0M, **Sep 15 −450.3M**;
`etf.d20` 3.31 → **2.78**, `d5` −0.71B — still clears +1.5B, shrinking. A research subagent returned
"Sep 15 +$260M, sixth consecutive inflow day" from search snippets; the endpoint contradicts it and it
was **discarded**.

**Price.** Sep 15 −3.3% (Binance close 75,644.48); the 18:00 UTC hour — the cloture vote was 18:15 UTC —
printed the day's low **$74,967.97**, the lowest daily low since Aug 21 ($73,027). Funding 7d +0.0054%.
Fear & Greed 51 (69 the day before).

**CLARITY Act.** Cloture on the motion to proceed failed, reported **49–50** (zero voting Democrats in
favour, four Republicans against); CoinDesk: "essentially ends market structure legislative work in the
Senate for 2026"; Polymarket *law in 2026* ~14%. **Secondary only** — CNBC 403'd and the senate.gov roll
call was not fetched. It resolved the priced way (~78% failure priced on Sep 14); regulation is not a
checklist input, so nothing moves. The catalyst row's "Clarity Act push continues" is now wrong, not
just under-specified — Sep 17.

**Macro.** FRED: 10y 4.97 and real 10y 2.60 on Sep 14, both at `hi2y`; `DTWEXBGS` 118.2126 vs 119.41
200-day = **1.0% below** (from 1.18%) — the dollar leg of the macro gate closed in, gate still 1 of 3.
Secondary, unverified: 10y ~5.0% and Brent ~$107 on Sep 15; pre-decision hike pricing ~84% CME (Sep 14).

**Strategy.** Sep 14 8-K (secondary coverage; EDGAR filing exists, not opened): no BTC bought or sold,
second consecutive flat week, 845,050 BTC, $139.3M STRC repurchased. Neither the buying pattern nor a
re-arm.

**Polymarket (Gamma API, Sep 16).** ↓$60K 31.5%, ↓$55K 19.5% → interpolated no-new-low **~74%** (from ~77%
Sep 7); ↓$70K 67.5%; ↑$85K 56.5% (61.5%), ↑$90K **41%** (49.5%).

**Calendar corrections for the events row (Sep 17):** MSCI results **Oct 16** (MSCI announcement title;
consultation closes Sep 30), not "mid-October"; BLS verified against `10_sched.htm` / `11_sched.htm`:
payrolls Oct 2 / Nov 6 / Dec 4, CPI Oct 14 / Nov 10, PPI Oct 15 / Nov 13; BEA: Aug PCE Sep 30, Q3 GDP
advance + Sep PCE Oct 29, Oct PCE + GDP second Nov 25. Confirmed from primary pages: BitMEX shutdown
Sep 23 04:00 UTC, SEC comment close Oct 20. Secondary: FTX $1.6B third distribution Sep 30, Deribit
Sep 25 expiry ~$14.6B BTC notional with max pain $72–75K (below spot), retarget ~Sep 19 at ~+4.7%.

---

## 2026-09-14 — The Sep 14 adjudication: 2 of 3 a fourth time, and the first window where every form of leg 2 misses

The adjudication, plus a premise check on the CLARITY Act triggered by a reader question that
described the act as revised **and signed by the president**. `an_asof` stays Sep 7; no threshold,
weight, trigger or falsifier touched; the counter-scenario was **not** re-scored — that is the
Sep 17 pass's call, after the two binaries on Sep 15 and Sep 16 resolve.

**Falsifier #6 — 2 of 3, fourth consecutive window. NOT FIRED. Nothing deployed.**

| Leg | Reading | Bar |
|---|---|---|
| 1 — weekly close | **$76,842.01** (Binance `BTCUSDT` 1w, open Sep 7, closeTime Sep 13 23:59 UTC) | ~$70K → **fires** |
| 2 — Coinbase Premium | **−0.0549% raw**, −0.0119% USDT-adjusted (Sep 13 close) | positive → **misses** |
| 3 — ETF 4-week net | **+$3.31B** (`etf.d20`, `etf.d` = Sep 11) | +$1.5B → **fires** |

Leg 2 arithmetic, per §2b: Coinbase `BTC-USD` Sep 13 close **76,799.85** against Binance `BTCUSDT`
**76,842.01** → −0.0549%; adjusted multiplies the Binance leg by the Coinbase `USDT-USD` close
(**0.99957**) → −0.0119%. Window texture, raw (adjusted where fetched): Sep 7 −0.0253, Sep 8 −0.0111,
Sep 9 −0.0287, Sep 10 −0.0420 (−0.0020), Sep 11 −0.0222 (+0.0008), Sep 12 −0.0205 (−0.0015),
Sep 13 **−0.0549** (−0.0119).

**The finding that distinguishes this window from the first three: all four forms in the design-review
table miss together.** Pinned raw-Sunday −0.0549%; weekly-mean raw **−0.0292%**; USDT-adjusted Sunday
−0.0119%; any-positive-raw-close-in-week **zero of seven**. The three earlier windows split 0 / 0 / 2 / 2
across those same forms, which is why the review existed — the answer depended on the convention. It no
longer does: this window reads **0 / 0 / 0 / 0**. Against a daily σ of ~2.1bp the −5.5bp Sunday reading
is ~2.6σ, the first adjudicated miss that sits outside the leg's own noise, where the prior three were
0.6, 2.2 and 0.3bp. **The prospective review is not thereby resolved** — a form is still a form, and
changing one in the window where it would not have changed the answer is as much a retro-edit as the
reverse. What changed is that the review is no longer load-bearing for the current reading.

**Readings, verified by rendering** (Chrome headless against `localhost:8931`, live Binance + the
Sep 11 `data.json`): **Too early · 0 of 4 signal families lit · 1 of 15 active · 6 partial ·
expert 21% / equal 27%.** Families: Valuation 0 of 4 + 0 partial, Capitulation 0 of 5 + 3 partial,
Supply & flows 1 of 5 + 2 partial, Macro 0 of 1 + 1 partial. No console errors. Per §5 the percentage
is quoted only with its marginal rows named: **Puell 0.8894 against its 0.9 bar** and **SOPR 1.0034
against 1.005**, and four on-chain series still carry `stale`, dated Sep 9.

**Price.** Weekly close **$76,842.01**, −4.4% on the week against the prior $80,341.83. Spot
$77,676.59. The bounce peak is **unchanged at +42.4% peak-to-peak** ($82,300 on Sep 3 off $57,800) —
the gap to the pre-registered +45.7% / ~$84,215 marker stays 3.3 points, now widening by retreat
rather than closing by advance. Drawdown −38.5% from the ATH against a deepest low of −54.2% and a
−65% target; day 343 of the ~370-day cycle clock. Spot sits **47.1% above Realized Price** ($52,794.62)
and 9.1% above the short-term-holder cost basis ($71,216.61); every prior bottom printed below
Realized Price.

**The CLARITY Act: the premise was wrong in the part that would have mattered, and right in the part
that does not move anything.** There is no enactment and there cannot yet be one — the Senate has not
voted. What exists: a revised **630-page text released Sep 10** by Lummis carrying **114
Democrat-requested provisions** and still no Democratic sponsor, and a **cloture vote on the motion to
proceed on H.R. 3633, Tue Sep 15 at 2:15pm ET**, filed by Thune on Aug 8. Sixty votes needed against 53
Republican seats, Paul and Hawley expected to defect, two Democrats (Gallego, Alsobrooks) conditionally
supportive, the count reported **7–9 short**. The presidential element is **endorsement, not signature**:
Trump pressed for "a fair version of the Clarity Act" at the Aug 19 White House summit and the
administration has said it is "fully committed" to September. Polymarket prices *signed into law in
2026* at **15.5–22%**.

*Sourcing, stated because it is weaker than this log's norm:* **congress.gov, senate.gov and the
Lummis press release all returned HTTP 403** to direct fetches. The Sep 15 date rests on The Block
(Aug 8) plus multiple secondary outlets; the Sep 10 text and its page count on secondary reporting
only (Blockhead, Crypto Times, DailyCoin, BeInCrypto); the vote-count arithmetic and Bernstein's
**10–25% correction on failure** on a Yahoo Finance analysis piece dated Sep 11, which also carries
Polymarket at 22%. Nothing from the White House dated Sep 12–14 was found, which is an absence in a
search index, not established absence. **Re-verify against a primary source before any of this
hardens into a stated fact.**

**Why it does not move the recommendation, and what it does move.** Regulation is not an input: none of
the 15 signals, neither ladder gate, none of the four aggressive-buy triggers and none of falsifiers
#1–6 reads a regulatory variable. So the answer to "does the recommendation change" is settled by the
adjudication above, not by the act. What the act does change is the **shape of the item**: it goes from
a narrative tailwind in the catalyst row ("the Clarity Act push continues") to a **dated binary inside
the window, 26 hours before an FOMC decision**, and it is added to the scheduled-events row on that
basis in all three languages. The asymmetry is recorded in both directions deliberately: passage is the
unpriced outcome, while Bernstein's 10–25% sits against a failure already ~78% priced, and a failed
cloture does not end 2026 because the motion can be re-filed — so the year-end market, not the vote, is
the number to track. Even enactment lands nothing inside Sep–Nov: the SEC gets **270 days
post-enactment** for the joint rules, which is a 2027 flow story.

**One point the act does touch, and it is about depth, not timing.** A structural policy tailwind
belongs in the same category as tight credit spreads — an argument that this drawdown is
crypto-idiosyncratic rather than embedded in a credit cycle, and therefore an argument for the damped
−65% target over the historical −78%. It is **deliberately not put in the score**, for the same reason
credit spreads are not: it would add a fourth collinear macro voice to a composite that exists to
collapse them. Noted here so a future pass does not rediscover it and wire it in.

**Macro, all of it against the counter-scenario.** August CPI (Sep 11) printed 0.4% m/m / 3.4% y/y
headline in line, with **core 0.3% m/m against 0.2% expected** — that closes the Sep 10 "core
consensus unverified" item **on the m/m leg only**; the 2.4% core y/y figure came back from
aggregation, not from a consensus source, so the y/y half of that item stays open. August PPI
(Sep 10) came in **+0.4% m/m and 5.4% y/y with diesel +24.1%**, which is the oil shock already
arriving in the producer data. September hike pricing went **51.5% (Sep 7) → 78% Polymarket /
85.5% CME FedWatch (Sep 12)**; an "at least one 2026 hike" reading of 86.5% is carried from the
same aggregation and is **not** primary-sourced. Treat every figure in this paragraph that is not
a BLS release or a `data.json` field as secondary until the Sep 17 pass re-pulls it. The 10-year closed **4.96% on Sep 11**, its highest
since 2023, and in `data.json` `real10y` **2.55 equals its own `hi2y`** while `nom10y` **4.95 equals
`hi2y`** — the binding constraint on the liquidity composite is at its tightest of the cycle. Brent
~$99–105 after US strikes on five Iranian tankers and Iranian attacks on US Navy vessels. Fed blackout
since Sep 5, so Waller (Sep 3) remains the last word. The capitulation tranche's macro gate stays
**1 of 3**: hike repricing plainly met, the dollar still 1.18% below its 200-day (`DTWEXBGS` 118.0732
vs 119.48) and moving away from a cross, the 200W MA not lost.

**Other.** The Liquid Network event **shrank**: ~3,400 BTC (~$268M) returned within about 24 hours,
~598.5 BTC (~$47M) outstanding, no custodian shortfall reported. Against the $500M 2nd-catalyst bar the
net figure is now ~$47M, so that row's case is weaker than it was on Sep 7, not stronger. ETF flows are
reversing: `etf.d20` 3.54 → **3.31**, `d5` **−$0.29B**. Strategy's 8-K for Sep 7–13 was not yet filed.
A continuing resolution passed **Sep 1 funds the government through Dec 11**, which removes a shutdown
from the window — not in `index.html` and carried to Sep 17. External bottom calls, as commentary and
not evidence: Galaxy Research **$40–46K in Q4 2026** with a panic case near $28K, which overlaps the
$44–50K core band from outside the framework; Cowen, Brandt and Martinez all name a late-September to
October low.

**Strings brought into line with the adjudication, because a page cannot carry two answers.** The
events row edit alone would have left `trig[0]` saying "third Monday, narrowest miss" and "Next
adjudication: Monday Sep 14", `trig[1]` "FIRED — for the third Monday running", `trig_n` "Status
Sep 7", `fal[5]` ending on "the next adjudication is Mon Sep 14", and `th_p` the same date — five
keys contradicting the events row on the same screen. All five updated in all three languages:
the ordinals, the four-window tally (−0.006%, −0.022%, −0.003%, −0.055%), the retired
"decided inside its own noise" claim, and the next date. **§2 names `fal[5]` as a key that has
repeatedly gone stale this way, and it had — one edit later this would have been the fourth
instance.** The narrative texture of the Sep 7 window inside those cards is dated prose and was
left verbatim, per §2's rule that a dated statement stays. `th_p`'s 40% is unchanged; only the
sentence stating the adjudication date and the reason for not re-scoring was touched. Verified by
rendering plus the `node` parity snippet: 176/176 keys in PT and ES, `bs`/`mac` logic fields
byte-identical, no console errors.

**Not done, deliberately.** The catalyst row still reads "regulatory clarity still runs the other way …
the Clarity Act push continues", which is now under-specified rather than wrong; the Brent/10-year
staleness set and the Liquid exploit date (`index.html` says Sep 7, it was Sep 6) stay bundled as the
single 4-keys × 3-languages edit the Sep 10 entry specified, because doing half of it is worse than
doing none. `mac_h` still reads "Reading (Aug 19, 2026)". All three go to Sep 17.

---

## 2026-09-11 — CPI day: a September hike went from coin-flip to priced, ETFs bled three sessions, and the provider went backwards

Same-day check (~13:30–14:30 UTC), not a research pass. `an_asof` stays Sep 7; no `index.html`
row edited; no threshold or trigger touched.

**Pipeline defect, found first because it changes what the page shows.** The Sep 11 06:14 build
published `realized_price`, `mvrv`, `nupl` and `sopr` dated **Sep 4**, after the Sep 10 builds had
them at **Sep 9**, and `history.json` shrank 1,483 → 1,478 days on those four series. Cause is
provider-side: bitcoin-data.com `/v1/sopr` fetched at ~14:00 UTC returns 1,455 rows, 2022-09-11 →
**2026-09-04**, with Sep 2–4 identical to what we stored — the tail was withdrawn, not restated.
Two builder bugs turned that into data loss: `extend_series` ended the merged series at
`max(new)`, and `data.json` took each series' latest from the fresh fetch unconditionally. The
page did say so (`feed stale — showing 2026-09-04`, via the 3-day freshness rule), so the reader
was not misled about age; the five history days were simply deleted. Fixed in
`scripts/build_data.py`: both ends of `extend_series` take the wider series (the start had the
mirror bug — a token-widened window starting earlier than `history.json` would have lost its new
head, and a fresh series wholly *before* the stored one came back **empty**, `v: []`); a new
`merge_latest()` never moves a reading backwards and marks `onchain` stale when the source
regresses, as the module docstring already promised. `scripts/test_build_data.py`: 3 tests, all
pass on the fix, **all 3 fail on the old code** (checked with `git stash`). Restoring Sep 5–9 is a
re-merge of `0df559b:history.json` with the current file through the fixed `extend_series` →
1,483 days on all four, tails back to Sep 9. **Applied the same day, in the commit after the fix:**
the four series are byte-identical to `0df559b`'s, the other four unchanged, and `data.json` holds
the Sep 9 readings with `stale: ["onchain"]` kept (the provider still ends at Sep 4). Rendered:
`feed stale — showing 2026-09-09`, no console errors, calibration still reads 95% at Nov 2022.

**Readings, verified by rendering** (Chrome headless, 06:14 data + live Binance): **TOO EARLY,
0 of 4 families lit** — Valuation 0/4, Capitulation 0 + 3 PARTIAL, Supply & flows 1 + 2 PARTIAL,
Macro 0 + 1 PARTIAL. The 21% headline is §5's noise case twice over: SOPR is the stale Sep 4 1.004
and Puell 0.8894 sits 0.0106 under its bar.

**Price.** Sep 10 closed **$76,568.72** (−2.22%). Sep 11: low **$76,047** in the 12:00 UTC hour (CPI
at 12:30), then **$79,4xx** by 14:00 (3,531 and 2,452 BTC in those two hours against ~300–500
typical). CoinDesk's live blog has the immediate reaction as a dip to $76.7K erased within minutes;
the extension to $79K is not explained by any source retrieved — oil falling on Sep 11 is
coincident, not established as the cause. Bounce peak unchanged at **+42.4%** ($82,300, Sep 3); gap
to the +45.7%/~$84.2K marker still 3.3 points.

**Falsifier #6, four days before the Sep 14 window.** Leg 1: Sep 7–13 candle in progress at ~$79.3K,
far above ~$70K. Leg 2 moved **away**: raw premium **−0.0420%** on the Sep 10 close (adjusted
−0.0020%), the widest of the window, after −0.0287% Sep 9; no positive raw close since Sep 4. Leg 3
still fires but is weakening: SoSoValue has Sep 9 **−$120.24M** and Sep 10 **−$282.56M** — three
straight outflow sessions, −$449.45M — and `etf.d20` fell **3.54 → 3.19**. The +$23.05M Sep 9 figure
carried in news (Sep 10 entry) is contradicted by the source; so is a MEXC-attributed "+$757M" for
Sep 10. `d5` +$0.46B is almost all Sep 3's +$730.87M, which rolls off with the next session. Base
case for Sep 14: **2 of 3 a fourth time**, on leg 2.

**Macro.** August CPI (CoinDesk): headline 0.4% m/m / 3.4% y/y, in line; **core 0.3% m/m vs 0.2%**,
2.4% y/y in line — the Sep 10 "core consensus unverified" item is closed. Polymarket September FOMC:
**+25bp 80.5% / hold 18.5%** (from 53.5% / 45.5% on Sep 10); CoinDesk puts futures at ~23bp, i.e.
essentially fully priced. 2-year +6bp to 4.61% on the print. FRED 10-year **4.83 on Sep 9**, a new
`hi2y` again; the tape was ~4.95% on Sep 10 (Bloomberg, "highest since 2023"). Brent ~$108 on Sep 10
on Houthi–Saudi escalation (EnergyConnects), falling Sep 11 (CNBC headline; body not retrieved;
aggregator levels inconsistent, $103.78–$106.74). Treasury's Sep 10 buyback took **$5.19B of the $6B
max** on $10.5B offered — the carry item from Sep 10 is closed. Capitulation tranche's macro gate:
hike-repricing leg now plainly met; dollar leg not (`DTWEXBGS` Sep 4 print still under its 200-day);
200W MA not lost. 1 of 3.

**Other.** Liquid: blocks resumed Sep 10 (Elements v23.3.4, Sep 9), peg-outs still disabled, 598.5 BTC
outstanding, Blockstream refusing the ransom (The Block, Sep 11) — under the $500M bar, no gate moves.
Strategy: preferred buyback raised to $2B (TechTimes, Sep 8), no BTC purchase found Sep 8–11. No
Anthropic public S-1 found. Polymarket BTC (Gamma API, ~14:00 UTC): ↓$60K 27.5%, ↓$55K 18.5% →
no-new-low **~76.5%** (flat vs ~77% Sep 7); ↑$85K 64.5%, ↑$90K **45.5%** (49.5% Sep 7). F&G 69 → 56.
Funding 7d +0.0044%/8h. mempool.space hashrate 30d/60d +0.76%, next retarget est +3.03%.

**Counter-scenario not re-scored** — that is the Sep 14 pass's call. The ledger this week leans
against it (premium further from positive, ETF flows reversing, a hike becoming certain) while price
and the prediction market held.

---

## 2026-09-10 — The headline moved 3 points on a row whose threshold sits inside its own daily noise

Not an adjudication and not a research pass — a same-day check of what changed since the Sep 9
entry, prompted by "how did the BTC and ETH ETFs do today, update the data, and did anything happen
that could move the price?". `an_asof` stays at Sep 7 and **no `index.html` row was edited**.

**`data.json` rebuilt at 03:25 UTC, `stale` empty.** On-chain advances to **Sep 9**: Realized Price
$52,760.15 → **$52,794.62**, MVRV-Z 0.8725 → **0.8495**, MVRV 1.4873 → **1.4808**, NUPL 0.3276 →
**0.3247**, SOPR 1.0022 → **1.0034**, Puell 0.8901 → **1.0825**, STH-MVRV 1.10 flat, STH cost basis
$70,955.89 → **$71,088.01**. Macro advances to **Sep 8**: the nominal 10-year prints **4.80**, and
because `hi2y` stood at 4.79 the build **reset the two-year high in the report's own series** — the
thing the Sep 9 carry list said tonight's FRED print might do, now done. The 2-year is 4.39, the
real 10-year 2.43 against a 2.47 high, `DTWEXBGS` unchanged at 118.0732 and still 1.18% under its
200-day. Net liquidity, M2 and HY OAS unmoved. **The ETF block did not advance: `etf.d` still reads
2026-09-08**, `d20` +$3.54B — see the ETF section below. `history.json` grew by exactly one day on
all eight series with the 2022-08-19 head intact.

**The finding of this pass, and it is about the instrument rather than the market.** Rendering the
page against three consecutive builds, holding today's price constant, gives **18% → 21% → 18%
ready** for the Sep 7, Sep 8 and Sep 9 on-chain data. Every point of that swing is one row: **Puell
0.9389 (NOT YET) → 0.8901 (PARTIAL) → 1.0825 (NOT YET)**, crossing its own 0.9 PARTIAL bar and
crossing back. Nothing else changed status; families read 0 of 4 lit at all three builds and the
stage stays TOO EARLY. Measured over the series itself, that is not an accident: over the last 30
days Puell has **mean 0.8994** — sitting *on* the bar — with **σ 0.1188** and a **median absolute
one-day move of 0.0647**, and it changed status **9 times in 30 days**; over 365 days, 52 times.
**SOPR is in the same position from the other side**: at 1.0034 it is **0.0016** from its 1.005 bar
while its median one-day move is **0.0036**, more than twice the remaining distance. So two of the
fifteen rows currently sit inside a single day's noise of their own thresholds, and together they
carry 11 of the 100 weight points.

This is recorded, not acted on. **No threshold was changed and none should be changed on this
evidence** — §2b's rule is that a threshold is never retro-edited because of the reading it just
produced, and 0.9 was specified long before this week. What the measurement establishes is narrower:
**a same-day reading of the headline percentage is not information when the marginal row is Puell.**
The daily entries should quote the family count and the stage, which did not move, rather than the
percentage, which moved 3 points on noise; that is now a bullet in `MAINTENANCE.md` §5. If the
ladder owner ever wants the percentage to be day-to-day meaningful, the prospective fix is to score
Puell on a smoothed value — its 7-day mean, say — rather than the daily print. That would be a spec
change, decided in advance of a reading, with the derivation logged here and the calibration re-run;
it was not made today.

**Correction to the Sep 9 entry.** It called SOPR "the checklist's single PARTIAL" (the carry list in
`MAINTENANCE.md` said "still the only PARTIAL"). On the Sep 8 build both were quoting, **Puell at
0.8901 was also PARTIAL** — the entry listed the 0.9389 → 0.8901 move without noticing it had crossed
the bar. That build carried **six** PARTIAL rows (SOPR, Puell, Hash Ribbons, LTH supply, exchange
reserves, macro composite) against one ACTIVE (ETF), and its headline was 21%. Today's build carries
five, Puell having dropped out.

**ETF flows — and the reason this section is shorter than the question asked for.** The
question was about "today", meaning the Sep 9 US session. **SoSoValue does not have it.** Queried
directly at 03:5x UTC on the same undocumented endpoint `build_data.py` uses
(`POST api.sosovalue.xyz/openapi/v2/etf/historicalInflowChart`), the latest session in **both**
`us-btc-spot` and `us-eth-spot` is **2026-09-08**. That is the structural lag the 19:00 UTC run was
added for, seen from the other side of it: the Sep 9 session will land in the 06:00 or 19:00 run
today. Web coverage does carry provisional Sep 9 figures — a BTC net **inflow of ~$23.05M** (IBIT
+$169M, ARKB −$72.29M) and an ETH net **inflow of ~$44.16M** (all of it ETHA), both attributed to
the SoSoValue dashboard — but they are single-sourced, the API contradicts them by omission, and the
BTC per-fund figures given do not reconcile to the stated total. **They are not written into
anything and did not adjudicate anything.**

What the source does support, as of the **Sep 8** session:

| | US spot BTC | US spot ETH |
|---|---|---|
| Sep 8 net flow | **−$46.65M** | **−$24.29M** |
| 5 sessions | +$0.72B | +$0.11B |
| 20 sessions | **+$3.54B** | +$1.73B |
| 60 sessions | +$2.03B | +$1.98B |
| Cumulative net inflow | +$55.57B | +$13.17B |
| Net assets | $99.5B | $15.72B |

The BTC column is what `data.json` publishes. **The ETH column is computed here from the same
endpoint and is not a project series** — ETH is not tracked in `data.json`, is not in `CORE`, and
nothing in the checklist scores it; it is reported because it was asked for. Wiring it up would be
the four-edit change §2b describes plus a `CORE` question nobody has asked, and was not started.

**This resolves a disagreement the research surfaced.** Coverage of the Sep 8 ETH session carried
three incompatible totals — −$24.29M in headlines, −$96.69M attributed to SoSoValue in body text,
and a per-fund breakdown summing to ≈−$106.5M. The endpoint says **−$24.29M**, so the headline
figure is the one on this source and the other two are not reproducible from it.

Two notes on reading the table. **Sep 7 was Labor Day** — there is no session, which is why "the
first outflow day in five sessions" on Sep 8 counts Sep 1, 2, 3, 4 and 8. And **`etf.d20` will move
when Sep 9 lands**: the window is rolling, so the direction depends on which day rolls off (around
Aug 11) as much as on Sep 9 itself. Leg 3 clears its +$1.5B bar by a wide enough margin that this is
not in doubt for Sep 14, but the published figure will not stay 3.54.

**Same-source deltas, Sep 9 → Sep 10** (measured 03:25–03:50 UTC, same sources as the Sep 9 entry).
**The Sep 9 bounce did not hold.** Binance `BTCUSDT` closed Sep 9 at **$78,306.43**, −0.19% on the
day, after trading $77,770–$79,760 — the Sep 9 entry caught it intraday at $79,480.93 and +1.31%,
and it gave all of that back by the close. **−38.0% from the ATH**, **+35.5%** above the Jul 1
intraday low ($57,800.19). The bounce's peak-to-peak measurement is **unchanged at +42.4%** (Jul 1
low → Sep 3 high $82,300), so the gap to the +45.7% 2018 precedent stays **3.3 p.p.** — no new high
printed, and per §5 that comparison, not the day's percentage, is the measurement that speaks to the
bottom. The weekly candle in progress (Sep 7–13) opened $80,341.83 and sits at $78,306.61: leg 1 of
the deploy trigger clears with room. Funding 7d +0.0048% → **+0.0047%/8h** (last print +0.0036%).
Fear & Greed 66 → **69**, back to the Sep 8 level, still Greed. Next difficulty retarget re-estimated
+2.07% → **+2.80%** at 31.4% of the epoch, dated **Sep 19 11:55 UTC** — hashrate accelerating again,
the direction the Hash Ribbons row already reads as PARTIAL.

**Coinbase Premium, leg 2 of the deploy trigger: it went the wrong way.** Raw daily close **−0.0287%
on Sep 9**, against −0.0111% on Sep 8 — **the widest negative raw close of the Sep 7–13 window so
far**, wider than Sep 7's −0.0253%. USDT-adjusted **+0.0003%**, barely positive and not the
adjudicating convention. The method reproduces the Sep 6 (−0.0034%), Sep 7 (−0.0253%) and Sep 8
(−0.0111%) figures the last two entries published, which is the check that it is the same
measurement. The Sep 10 day in progress is worse still at −0.0828% raw. **Four days to the Sep 14
00:15 UTC adjudication: legs 1 and 3 clear, and leg 2 has moved away from its bar rather than
toward it.**

**Polymarket** (Gamma, `what-price-will-bitcoin-hit-before-2027`, `closed:false`, 03:40 UTC):
↓$70K 54.5 → **55.5**, ↓$65K **38.5**, ↓$60K flat at **25.5**, ↓$55K flat at **17.5**, ↓$50K
**14.5**, ↓$45K **8.5**; ↑$85K 69 → **64.5**, ↑$90K 49 → **45.5**, ↑$95K **28.5**. The downside rungs
below $60K did not move at all while the upside rungs gave back 3.5–4.5 points — the market marked
down the bounce without marking up the bottom.

**Macro and events, Sep 9–10.** Sourcing note: the research pass that produced these was told to
collect rather than conclude, and several items came back with the disagreements intact. They are
carried that way.

- **Oil stayed through $100.** Brent **$100.71** on Sep 9 (TradingEconomics, +2.85% on the day) and
  above $101 in Asian trade Sep 10 (Bloomberg, Sep 10 dateline; CoinDesk Daybook Sep 9 has "above
  $101, up 2% over 24 hours"). WTI is **not resolved** — $97.19 and $96.70 from two contexts, no
  single settle corroborated twice.
- **The driver has a second track the Sep 8–9 entries did not name.** CNBC's Sep 9 headline is
  "Brent crude tops $100 as **U.S.-Iran tit-for-tat strikes** stoke oil supply worries"
  (`cnbc.com/2026/09/09/oil-prices-today-wti-brent-us-iran-hormuz-attacks.html`); the body was not
  fetched (CNBC 403s). The report already carries the Hormuz war in its narrative rows, so this is
  background rather than a new mechanism — but the last two entries attributed the oil move to the
  Sep 8 Houthi strikes alone, and at least one Sep 9 outlet attributes it to the Iran–US exchange.
  **No row was edited on a headline.** For scale, and *not* as a Sep 9 delta: Al Jazeera's Aug 27
  headline reports **Hormuz traffic down ~95%** from ~100 ships/day pre-war; search synthesis around
  it adds Gulf crude exports ~9M bpd against ~17M in 2025 and **direct via-strait crude ~2.2M bpd**,
  neither traced to a fetched article. Those last two are different measures, and a summary that runs
  "9M → under 2M" conflates them.
- **"Saudi retaliation" is not supportable and the Sep 8 entry's claim should be treated as
  withdrawn.** Everything found traces to Houthi spokesmen — 32 strikes (Amer, via AP/KSAT, Sep 9),
  54 and 121 in other Houthi-attributed accounts — plus a coalition statement that it "will take all
  necessary operational measures to deter the terrorist Houthi militia" (Al Jazeera, Sep 8). AP:
  "Saudi authorities didn't immediately respond to a request for comment." **No independent
  confirmation of a Saudi retaliatory strike.** The Sep 9 entry flagged this; it now resolves
  against the Sep 8 wording.
- **The Treasury buyback conflation is resolved, and it went the other way from the carry note.**
  `sb0607` is a **policy floor**: "This change is effective September 9, 2026 and will be in effect
  for the remainder of this refunding quarter (through November 4, 2026)", doubling operations from
  $2B to at least $4B, with no operation date given. Separately, **Treasury announced on Sep 9 a
  buyback of up to $6B in 10–20y nominals to be conducted Sep 10** — announced Sep 9, not conducted
  Sep 9. So "the first enlarged Treasury buyback on Sep 9" was indeed a conflation of an effective
  date with an operation date, and the operation is **today**. Reporting ties the yield move to it:
  TradingEconomics has the 10-year "around 4.85% on Thursday" citing "Treasury buyback announcements
  ($6 billion, triple the usual amount)" among the drivers. The $6B figure is search-synthesis
  sourced; **the TreasuryDirect results page was not published yet and was not read.**
- **The 10-year kept climbing.** ~**4.83%** Sep 9 and ~**4.85%** Sep 10 on the tape, against the
  4.786% close / 4.812% intraday high of Sep 8. `data.json` carries the FRED print at 4.80 with
  `hi2y` reset to match; the tape is above the series. The 2-year could not be isolated for Sep 9
  separately from Sep 8's 4.39.
- **Equities fell again.** S&P **7,636.36** (−0.48%), Nasdaq **26,253.34** (−0.64%), Dow
  **52,380.66** (−0.77%), two sources in agreement, "as rising Treasury yields and oil prices
  continued to rattle investors". The S&P is now **~1.6% under the 7,757.64 record** the
  `Equities divergence` row quotes — a row untouched since Aug 19, which widens the case for the
  Sep 14 pass to reach it.
- **Liquid Network: confirmed, and the date in the last two entries is wrong.** The exploit was
  **Sep 6, 2026**, not Sep 7 or Sep 8 — `index.html` says Sep 7. TRM Labs puts the drain at ~**$319M**
  and the return at 85%. The ~86% backing figure the Sep 9 entry single-sourced is now corroborated:
  ~**3,597 BTC** in the identified reserve against ~**4,200 L-BTC** outstanding, ~**598.5 BTC
  (~$47M) still outstanding**, the network **still paused** with deposits and withdrawals halted,
  and **no full technical post-mortem published**. So the Sep 8 entry's "closed" was the optimistic
  reading and the Sep 9 entry was right to reopen it. It stays **under the $500M 2nd-catalyst bar**
  either way, so no gate moves.
- **August CPI, Sep 11, 8:30 ET.** Release date and time confirmed twice. Headline consensus
  **3.4% y/y / 0.4% m/m** confirmed on 2026 sources (Nowflation, which also carries its own 3.36%
  call; Kiplinger). **The 2.4% core consensus this report carries was not verified** — no sourced
  core figure was found this pass. It is not contradicted either; it is simply unconfirmed, and the
  Sep 9 entry's dissolved 2025-article conflict does not cover it.
- **Fed pricing is flat, and the two markets disagree.** Polymarket September hike **53.5%**
  (unchanged from Sep 9), hold 44.5% → **45.5%**, read off `fed-decision-in-september-762`. CME
  FedWatch was **58.7%** on Sep 7; one outlet frames the futures-implied figure as low as 32%. A
  5–6 point prediction-market/futures divergence is itself the finding; nothing here moves the
  `Fed` row. **No Fed speaker on Sep 9 or Sep 10** — Waller on Sep 3 is still the last word, so the
  Sep 11 CPI remains the input his conditional rule points at.
- **Strategy: nothing.** No 8-K, purchase, sale or dividend news dated Sep 9–10. Two stories that
  surfaced are older and do not conflict with the Sep 8 8-K: the 4,603 BTC purchase is the Sep 2
  report of an Aug 24–30 buy, and Phong Le's "minuscule" defence of a 7,000 BTC sale is a Sep 1
  Bloomberg interview about a sale predating the Aug 31–Sep 7 window.
- **No crypto-native loss event above the $500M bar on Sep 9–10.** Liquid (~$319M, Sep 6) remains
  the largest and is under it. Liquidation totals disagree across sources again — $264M (Sep 8,
  verified date), $196M, and a $231M rolling-24h snapshot near query time with BTC $60.3M / ETH
  $36.9M. **None adopted**, as on Sep 8.
- **ETH, for context.** Closed ~**$2,507** Sep 9 in a ~$2,486–$2,560 range. Bitwise amended its ETH
  ETF S-1 for staking mechanics (Sep 7); BlackRock's staked-ETH ETHB held ~$851M in late August at a
  ~1.72% 30-day rate. None of this touches the report, which does not track ETH.

**Read.** The tape and the inputs point the same way today, which is the change from Sep 9, when they
pointed opposite ways: the bounce gave back its gain into the close, sentiment is flat, the premium
widened negative, upside prediction rungs came off 3.5–4.5 points, equities fell a second day, and
oil and the long end both held their highs. Nothing crossed a threshold. Stage TOO EARLY, 0 of 4
families lit, one ACTIVE row, ladder unfilled.

**Not changed:** thresholds, weights, `BS_W`/`BS_FAM`/`BS_SPEED`, the ladder, probabilities, the
counter-scenario at 40%, every `mac` row, `an_asof`, and every `index.html` string. **Not checked
this pass:** Hash Ribbons state beyond the difficulty estimate, LTH supply, exchange reserves, the
`Trade & tariffs` and `Equities divergence` narrative rows, the core-CPI consensus, and the
TreasuryDirect result of today's $6B operation.

---

## 2026-09-09 — Tape quiet, inputs loud: oil through $100, and a stale checkout corrected

Not an adjudication and not a research pass — a same-day check of what changed since the Sep 8
entry, prompted by the question "what are the next events, and did anything move?". `an_asof` stays
at Sep 7 and **no `index.html` row was edited**; what this entry carries is the delta set, four
items that read against what the report currently says, and one conflict that dissolved on checking.

**Same-source deltas, Sep 8 → Sep 9** (measured 12:32–12:40 UTC, the same sources the Sep 8 entry
used): BTC $78,455.80 close → **$79,480.93** intraday (+1.31%), day range $78,455.79–$79,760,
**−37.1% from the ATH**, +37.5% above the Jul 1 low, day 338 of ~370 on the cycle clock. The weekly
candle in progress (Sep 7–13) opened $80,341.83 and sits at $79,507 — leg 1 of the deploy trigger
(> ~$70K) would fire with room. Coinbase Premium
raw daily closes: Sep 6 −0.0034%, Sep 7 −0.0253%, **Sep 8 −0.0111%** — the method reproduces the
Sep 6 and Sep 7 figures the last two entries published, which is the check that it is the same
measurement. Funding 7d +0.0049% → **+0.0048%/8h** (last print +0.009%). Fear & Greed 69 → **66**,
still Greed. Polymarket ↓$70K 57 → **54.5**, ↓$60K flat at 25.5, ↓$55K 20.5 → **17.5**, ↑$85K
67.5 → **69**, ↑$90K 45 → **49**; the low-is-in interpolation at $57.8K moves ~77% → **~78%**.
September hike 54.5% → **53.5%** (hold 44.5%) on the same Gamma event; October hike 30.5%. Next
difficulty retarget re-estimated **+3.7% → +2.07%** at 26.7% of the epoch, dated Sep 19 14:20 UTC.
**Correction made during this pass:** it was first written up against a stale local checkout and
said `data.json` was still the Sep 8 19:10 build with the checklist unchanged "by construction".
It is not — the **06:14 UTC Action ran and did move the scoring inputs**, and the claim was wrong
before it was corrected. The build carries every on-chain series forward to **Sep 8**: Realized
Price $52,777.74 → **$52,760.15**, MVRV-Z 0.9116 → **0.8725**, MVRV 1.4997 → **1.4873**, NUPL
0.3332 → **0.3276**, **SOPR 1.0019 → 1.0022** (the checklist's single PARTIAL, moving *away* from
its 1.005 bar), Puell 0.9389 → **0.8901**, STH-MVRV 1.11 → **1.10**, STH cost basis $70,966.91 →
**$70,955.89**. ETF advances from Sep 4 to **Sep 8** and absorbs the outflow day: `d5` 0.99 →
**0.72**, `d60` 2.06 → **2.03**, YTD −1.0 → **−1.04**, AUM 101.3 → **99.5** (price, not
redemptions) — but **`d20` rises 3.44 → 3.54**, because a larger outflow rolled out of the
twenty-day window than the −$46.65M that rolled in. So **leg 3 of the deploy trigger reads +$3.54B
against its +$1.5B bar**, firing by more than it did on Sep 7; with leg 1 clear on the weekly, the
Sep 14 window is again a question about leg 2 alone. Macro advances from the Aug 28 prints to
**Sep 4**: nominal 10-year **4.78** (1bp under `hi2y` 4.79, so the two-year high still stands in the
report's own series), real 10-year **2.43** vs 2.47, 2-year **4.37**. **`DTWEXBGS` is 118.0732
against a 119.48 200-day — 1.18% below it, not the 0.67% the carry list recorded**: the dollar
moved *further* from a crossing, which strengthens the one macro condition working for the thesis.
Net liquidity, M2 and HY OAS are unmoved. Stage TOO EARLY, 0 of 4 families lit, ladder unfilled.

The lesson is the one this file already carries in another form: **`git fetch` before reading
`data.json`, because the Action pushes and the working copy does not follow.** A same-day check that
reads a stale checkout will report "nothing moved" with total confidence and be wrong about the only
file that scores the page.

**Macro of the day, dated Sep 8–9, and it is the whole story.** Brent **$98.61 → $102.05**
(Sep 9 ~11 UTC), through $100 after Houthi strikes on Abha, Khamis Mushait, Jizan and Najran on
Sep 8 — including the **Jizan refinery, ~400,000 bpd** — with ≥73 injured. The 10-year **closed
4.786% with a 4.812% intraday high**, above the 4.80% Aug 31 high the `rates` row cites and above
`nom10y.hi2y` (4.79) in `data.json`, so tonight's FRED print may set a new two-year high in the
report's own series; the 2-year is 4.396%. US spot ETFs took their **first outflow day in five
sessions, −$46.65M on Sep 8** (GBTC −$65.51M, FBTC −$17.05M, BTCO −$4.68M against BITB +$14.47M and
IBIT +$10.66M; SoSoValue via an aggregator, Farside 403'd). Equities: S&P 7,673.52 (−0.58%), Nasdaq
26,421.41 (−0.32%), with Sep 9 futures Dow −0.6% / S&P −0.2% / NDX +0.1%. **No Fed speakers on
Sep 8 or Sep 9** — Waller on Sep 3 is still the last word, and his conditional rule makes the Sep 11
CPI the input. Coverage attributed Sep 8 to oil, yields and long liquidations; the liquidation
figures disagree ($264M total crypto with $79M in BTC, against $55M in BTC elsewhere) and neither
was adopted.

So the read the tape gives and the read the inputs give point opposite ways: a +1.3% bounce with
sentiment cooling three points, against oil through $100 and the long end at a new high for the
move. Oil is the route to the CPI-reacceleration scenario the capitulation tranche's macro gate was
written for, which makes it the live variable rather than a headline.

**Four items that read against what the report currently says.** None was written into `index.html`
this pass; they are recorded here so the Sep 14 pass can act on them rather than rediscover them.

1. **The Liquid Network row is less closed than the Sep 8 entry says.** That entry concluded "under
   the bar, closed the way the 2nd-catalyst row expected". One source dated Sep 9 (Archyde, citing
   TRM Labs) reports ~3,597 BTC in the identified reserve against ~4,200 L-BTC outstanding — an
   **implied backing ratio of ~86%** — with L-BTC deposits and withdrawals **still halted,
   including at centralised exchanges**, no post-mortem published, and no statement from the
   federation on how the shortfall is covered. Single-sourced, so it is not written as fact and the
   row is left alone; but "closed" was the optimistic reading and the Sep 14 pass should confirm or
   drop this before the row stands.
2. **Anthropic's $15B pre-IPO credit facility (Bloomberg, Sep 3) is in no file in this repo** —
   verified by grep across `index.html`, `MAINTENANCE.md` and this log. It is a funding step, not a
   filing, so it does not satisfy the "Anthropic public filing" carry item; it is corroboration for
   the mid-October listing the scheduled-events row now reports (CNBC, Sep 5, which the report does
   carry).
3. **"Saudi retaliation" may be overstated in the Sep 8 entry.** Today's sources show the foreign
   minister saying "the road to diplomacy is not closed" alongside a pledge to defend the kingdom,
   and coalition language about deterrent measures — **no confirmed retaliatory strike**. Flagged
   for checking, not corrected: the Sep 8 entry may have had a source this pass did not see.
4. **The Treasury buyback: effective date, possibly not operation date.** The press release
   (`home.treasury.gov/news/press-releases/sb0607`) says the ≥$4B size is *effective* Sep 9 through
   Nov 4. Nothing found confirms an operation is *scheduled* for Sep 9, and no result was published
   as of 12:40 UTC. The scheduled-events row and the carry list both say "the first enlarged
   Treasury buyback on Sep 9", which may conflate the two. Worth pinning against the TreasuryDirect
   operation calendar before it is restated.

**One conflict, checked and dissolved.** The research pass surfaced an August CPI consensus of
2.9% headline / 3.1% core against the 3.4% / 2.4% this report has carried since Sep 8, which would
have been a material error going into the print. It came from a **2025** article: July **2026** CPI
printed **3.4% headline / 2.5% core** on Aug 12, which is what the `Fed` row already states (BLS
release; CNBC Aug 12, 2026). The contradiction is therefore not real. Note what this does and does
not establish — it removes the challenge to the 3.4% / 2.4% August consensus; it does not
independently re-verify it.

**Not changed:** thresholds, weights, ladder, probabilities, the counter-scenario at 40%, every
`mac` row including the 2nd-catalyst and Strategy rows, `an_asof`. **Not checked this pass:** Hash
Ribbons, Sep 9 yield levels and closes, independent confirmation of a Saudi strike, and `Trade &
tariffs` / `Equities divergence` — still untouched since Aug 19, though the S&P at 7,673.52 is now
~1.1% under the 7,757.64 record that row quotes. No crypto-native loss event above the $500M bar
occurred on Sep 8–9; Liquid (~$320M) remains the largest and is under it.

---

## 2026-09-08 — Two carry items landed; nothing else moved, and only one row was edited

Not an adjudication and not a research pass — a same-day check of what changed since the Sep 7
entry, 16 hours after it. `an_asof` stays at Sep 7 because only one narrative row was refreshed.

**Strategy's 8-K for Aug 31–Sep 7 was filed Sep 8** (EDGAR accession 0001193125-26-384402, read
from the filing itself): **no bitcoin bought or sold**, no ATM shares sold, **$176.3M of STRC bought
back** from USD Cash (1,810,885 shares), and the digital-credit repurchase authorisation doubled from
$1B to $2B with $1.19B still available. Holdings 845,050 BTC at $75,412 average. USD Reserve $5.10B,
USD Cash $1.44B (from $1.61B in the Aug 31 8-K, the STRC buyback). **The $5.10B reserve is not new**
— checked against the Aug 31 8-K, which carried the same figure as of Aug 30 — but it had never
entered the report, whose last recorded reserve was the $2.55B of July. Read: the Aug 24–30 purchase
was a one-off, but the third consecutive filing shows no sale, and retiring 12% paper lowers the
dividend run-rate the capitulation gate depends on. The gate's status (armed in name only) does not
change; the `mac` Strategy row's "no 8-K filed yet" sentence was replaced in all three languages.

**Liquid Network:** 3,400 of the ~4,000 BTC were returned on Sep 7; ~598 BTC (~$47M) outstanding as of
Sep 8; the network stays paused for fixes; no exchange reported a solvency problem. Under the bar,
closed the way the 2nd-catalyst row expected. Sources disagree on whether the exploit was Sep 6 or
Sep 7; the row keeps Sep 7 (first reports) and is otherwise left as written.

**Same-source deltas, Sep 7 → Sep 8:** BTC ~$78.9K → $78.35K (day low $77,620, 4.8% under the Sep 3
high); Coinbase Premium raw −0.024% intraday at ~20:00 UTC (informational — the leg reads the Sunday
close); funding 7d +0.0047% → +0.0049%/8h; Fear & Greed 69 → 69; Hash Ribbons no new day (Sep 7 still
+0.47% Up), next retarget estimated +3.7% at 22% of the epoch; Polymarket ↓$70K 52.5 → 57, ↓$60K
24.5 → 25.5, ↓$55K flat 20.5, ↑$85K 71.5 → 67.5, ↑$90K 49.5 → 45, low-is-in interpolation ~77%
unchanged; September hike 51.5% → 54.5% on the same Gamma event. `data.json`'s 19:10 UTC build
brought only HY OAS 2.65 → 2.68 (Sep 7) and RRP 0.7 → 0.6; every on-chain series is still Sep 7, so
the checklist state is the Sep 7 state by construction (not re-rendered for scoring today). Sep 8 ETF
flows are not published anywhere yet; by the measured lag they reach `data.json` at the Sep 9 19:00
UTC run. The bounce marker is unchanged (+42.4% peak vs +45.7%, gap 3.3), because it is measured at
the peak.

**Macro of the day, dated Sep 8:** Brent to $98 after Houthi strikes on Saudi energy facilities and
Saudi retaliation; Iran announced a maritime "exclusion zone" outside Hormuz; 10-year ~4.77–4.79%;
Treasury confirmed the enlarged buyback (≥$4B per operation) from Sep 9; August CPI consensus 3.4%
headline / 2.4% core for Sep 11. Coverage attributed the day's decline to oil, hike odds and long
liquidations. Nothing dated Sep 7–8 on the Anthropic filing or the MSCI consultation.

**Not changed:** thresholds, weights, ladder, probabilities, the counter-scenario at 40%, the
2nd-catalyst row, `an_asof`. The MAINTENANCE carry list was updated for the two landed items.

---

## 2026-09-07 — The Sep 7 adjudication: 2 of 3 a third time, the miss is now inside the noise, and the market finally moved

The third scheduled adjudication of falsifier #6. The pinned window was **Monday Sep 7, 00:15 UTC**
(MAINTENANCE §2b); this pass ran on the evening of Sep 7 in Brazil (≈03:00–05:00 UTC Sep 8), about
27 hours late. As on Sep 1 it is still a clean adjudication, because every input the window uses was
fixed before it opened: the Aug 31–Sep 6 weekly candle, the Sep 6 daily closes, and the ETF figure
`data.json` carried at 00:15 UTC Monday — the Sep 6 19:08 UTC build, through Sep 4, which every
build since has carried unchanged because Sep 7 was Labor Day and there was no US session.

BTC **~$78.9K**, **−37.5%** from the ATH, day 337 of ~370 on the cycle clock (week 48.1), week ~9.9
off the Jul 1 low of $57,800.19 and **+36.6%** above it. The window has been open a week; the cadence
is weekly.

**The recommendation is unchanged. Stage TOO EARLY, 0 of 4 families lit, ladder unfilled, nothing
deployed.** The probe (20%, $52–57K) and core (45%, $44–50K) tranches remain empty. Next
adjudication: **Monday Sep 14, 00:15 UTC**.

### Falsifier #6 at the Sep 7 window: 2 of 3, not fired

| Leg | Bar | Reading at the window | |
|---|---|---|---|
| 1 — weekly close | > ~$70K | **$80,341.83** (Aug 31–Sep 6 candle: $77,682 open, $82,300 high, $76,264 low) | **FIRED**, by 15% |
| 2 — Coinbase Premium | positive | **−0.0034%** raw, Sep 6 daily close (Coinbase $80,339.13 vs Binance $80,341.83); **+0.0026%** USDT-adjusted (tether 0.99994) | **NOT FIRED** |
| 3 — ETF 4-week net | > +$1.5B | **+$3.44B** (`etf.d20` through Sep 4, the figure live at 00:15 UTC) | **FIRED** |

Same configuration for the third Monday running, same leg missing. Two things about leg 1 are worth
having on the record without making anything of them: $80,342 is the **highest weekly close since the
week of May 4** ($82,210), and the Sep 3 high of $82,300 came $550 under the May 8 high of $82,850 —
the last lower high of the decline from January. A weekly close above ~$82.2K would be the first
higher high on the weekly chart since the top. Noted as structure, not written as a marker: the report
already has one marker for this rally and does not need a second one chosen while looking at the tape.

### Leg 2: three Mondays inside the noise — the design review's input, measured rather than argued

Daily closes for the adjudicated week and the two days after, raw convention (Coinbase `BTC-USD` ÷
Binance `BTCUSDT` − 1) with USDT-adjusted alongside:

| | Aug 31 | Sep 1 | Sep 2 | Sep 3 | **Sep 4** | Sep 5 | **Sep 6** | Sep 7 |
|---|---|---|---|---|---|---|---|---|
| raw | −0.0236 | −0.0521 | −0.0422 | −0.0079 | **+0.0180** | −0.0002 | **−0.0034** | −0.0253 |
| USDT-adj | +0.0134 | +0.0019 | −0.0012 | −0.0049 | −0.0020 | −0.0052 | **+0.0026** | −0.0083 |

One positive raw close in the week, on the Friday; the adjudicated Sunday missed by **0.34 basis
points** and was positive on the adjusted convention — the Aug 23 configuration again. The Sep 1 entry
said the streak-break was "the first evidence for the deferred design review" and deferred the review
because that pass was a reactive moment. This one is too, so the review is still not run. What this
pass does instead is measure every form of the leg that has been proposed, over all three windows, so
that whoever runs the review has numbers rather than a narrative:

| Window | Pinned: raw, Sunday close | USDT-adjusted, Sunday close | Any positive raw close in the week | Weekly mean, raw | Weekly mean, adjusted |
|---|---|---|---|---|---|
| Aug 24 (Aug 17–23) | **−0.0060** · no | +0.0070 · *yes* | 0 of 7 · no | −0.0370 · no | +0.0078 · *yes* |
| Aug 31 (Aug 24–30) | **−0.0217** · no | −0.0187 · no | 3 of 7 · *yes* | −0.0028 · no | −0.0006 · no |
| Sep 7 (Aug 31–Sep 6) | **−0.0034** · no | +0.0026 · *yes* | 1 of 7 · *yes* | −0.0159 · no | +0.0007 · *yes* |

The Aug 17–23 row was measured from the candles for this table, not inferred from the streak; it
reproduces the −0.0060% / +0.0070% the Aug 24 entry published. The dispersion of the raw daily
closes is **σ = 0.021%** over Aug 24–Sep 7 (n = 15, mean −0.010%) and 0.026% over Aug 17–Sep 7
(n = 22, mean −0.019%). The three Sunday readings — −0.60, −2.17 and −0.34 basis points — all sit
inside one standard deviation of zero; the Sep 6 miss is a sixth of one.

Read the table by column. The pinned form and its smoothed version (weekly mean, raw) agree on all
three Mondays: 0 of 3. The forms that disagree are the ones that either change the *convention*
(adjusted: 2 of 3, and the second of those a positive 0.07 basis points, which is noise on any
reading) or take the *best day* (any positive close: 2 of 3). So the pinned form is not producing a
different answer from a noise-robust version of itself; it is producing the same answer with no
margin. That is the finding. Whether a leg that governs 65% of the ladder should be read at the
resolution of ±2 basis points is the design question, and it is a decision, not a measurement:

- **Keep as pinned.** Raw Sunday close. Has read not-fired three times by margins that a daily σ
  covers three times over.
- **Weekly mean of raw closes > 0.** The noise-robust form of the *same* convention. It would have
  changed nothing so far — which is exactly why it is the one form that could be adopted prospectively
  without being a retro-edit.
- **USDT-adjusted convention.** The Aug 19 entry declined to switch to it when it flattered the
  reading and §2b says why. Its measured cost, stated as the Aug 21 pinning asked for: on it, the
  trigger would have fired on **two of three Mondays** and 65% of the ladder would be deployed.

Any change applies from the window after the decision, never to a window already adjudicated. Nothing
here is changed in this pass; the table is the standing input.

### The checklist did not move

`CORE` rescored through the same `RULE` object the calibration replays, on-chain values as of
**Sep 7** (`data.json`, built locally at 03:00 UTC Sep 8), spot ~$78.9K:

| Rule | Sep 1 | Today | |
|---|---|---|---|
| Puell | 1.0045 | **0.9389** | NOT YET (bar 0.9; it printed 1.1183 on Sep 6) |
| MVRV-Z | 0.8514 | 0.9116 | NOT YET |
| SOPR | 1.0046 | **1.0019** | **PARTIAL** (bar < 1.005) |
| Price ÷ 200W MA | +19% | +21.7% ($64,888) | NOT YET |
| Price ÷ Realized Price | 1.46 | 1.50 ($52,778) | NOT YET |
| NUPL | 0.3295 | 0.3332 | NOT YET |
| STH-MVRV | 1.10 | 1.11 (basis $70,967) | NOT YET |
| Drawdown | −38.9% | −37.5% | NOT YET |

**Expert 4%, equal 6%** — the same single PARTIAL as Sep 1, against 95% at the confirmed Nov 21,
2022 bottom. Puell's path this week is worth one line because it will keep doing this: 1.0045 (Aug 31)
→ 1.1183 (Sep 6) → 0.9389 (Sep 7). The denominator is a 365-day average and barely moves; the
numerator is a day's issuance value plus fees, so the ratio swings ±15% day to day around its slow
trend and now sits 4 basis points over the PARTIAL bar. When it flickers PARTIAL the `CORE` figure will
read ~9% and it will mean nothing.

Across all 15 rows: **expert 18%, equal 23%**, 1 ACTIVE (`etf`), 5 PARTIAL (`hash`, `sopr`, `lth`,
`resv`, `fed`), **0 of 4 families lit → TOO EARLY**. Families: Valuation 0 of 4; Capitulation 0 active
· 2 partial (1.0 of 5, needs > 2.5); Supply & flows 1 active · 2 partial (2.0 of 5, needs > 2.5);
Macro 0 active · 1 partial (0.5 of 1). Identical to Sep 1 in every cell. Rendered headless (Chrome,
`--dump-dom`) and read off the page, not recomputed by hand; stderr carried no console errors.

### Hash Ribbons: seven days Up, the retarget went the right way, the row stays PARTIAL

The BGeometrics `hashribbons` series since the Aug 31 whipsaw:

| | Aug 31 | Sep 1 | Sep 2 | Sep 3 | Sep 4 | **Sep 5** | Sep 6 | **Sep 7** |
|---|---|---|---|---|---|---|---|---|
| 30d (EH/s) | 908.1 | 907.5 | 904.3 | 911.0 | 912.3 | 916.4 | 918.0 | 917.4 |
| 60d (EH/s) | 909.0 | 907.2 | 903.9 | 907.5 | 909.5 | 909.6 | 911.9 | 913.1 |
| gap | −0.10% | +0.03% | +0.04% | +0.39% | +0.31% | **+0.75%** | +0.68% | **+0.47%** |
| state | Down | Up | Up | Up | Up | Up | Up | Up |

Seven consecutive Up days, the gap widening rather than hovering. The **Sep 5 retarget printed
+1.31%** — mempool.space's `previousRetarget` field reads 1.3065%, and difficulty went 125.81T →
127.45T at block 965,664 — against the +1.10% mempool.space estimated on Sep 1 and the −0.94%
CoinWarz had. That is the first projection this log has quoted to land on the right side, by 0.2 of a
point; the next retarget is due ~Sep 19 and mempool.space estimates **+3.8%** with 17% of the epoch
elapsed. A second provider agrees in sign: mempool.space's own 3-month hashrate series reads 911.0 vs
907.6 EH/s (+0.38%) on 30d/60d — a different measurement kept as a cross-check, not spliced.

**The row stays PARTIAL.** The Sep 1 entry tested persistence as a rule and rejected it because a
28-day Up in Feb–Mar 2026 still preceded the July low; seven days does not clear a test that 28
failed, and the field is still a memoryless sign(30d − 60d). The cross is proving itself; it has not
proven itself. The stage would not move at ACTIVE either (Capitulation would read 1.5 of 5).

### Macro: a hike became the modal outcome, and the composite's dollar leg is still 0.7% away

The Fed trigger card had been carrying a Kalshi/FedWatch mix from different dates. This pass replaces
it with a **same-day Polymarket snapshot** (Gamma API, Sep 7 — the same method the BTC card uses):
the Sep 15–16 meeting at **51.5% hike / 47.5% hold / 0.45% cut**, a hike by the October meeting at
62%, at least one hike in 2026 at **70.5%**, no cut in 2026 at 92.7%, an emergency cut at 6.1%. It is
the first snapshot in which a hike is the modal outcome rather than "even money in one market".

What moved it, dated. **August payrolls on Sep 4: +162K against +53K expected**, unemployment 4.1%,
participation 61.6%, June–July revised up 55K, earnings +3.1% y/y. **Waller on Sep 3**, the day before:
willing to hold if progress toward 2% continues, would consider a hike if inflation comes in hot, the
decision "heavily influenced" by the August inflation data — which makes **CPI on Sep 11** the print
that decides the meeting, and it goes into the calendar as such. **Brent above $95** after two tankers
were struck leaving the Strait of Hormuz, following the Aug 30–31 exchange of fire (the strikes are
dated "early September" by the coverage collected, not to a day). ISM manufacturing
54.6 on Sep 2 (from 55.6). The Sep 3 rally to $82,300 was attributed in coverage to Waller's remarks,
the +$731M ETF day and ~$250M of short liquidations; the Sep 4 payrolls print reversed it.

FRED, as carried in `data.json`: 10-year **4.77%** (Sep 3) against a 4.79% two-year high and a 4.36%
200-day; 2-year 4.34%; real 10-year **2.42%** against a 2.05% 200-day and a 2.47% two-year high; HY
OAS 2.65% against a 2.59% two-year low. Broad dollar 118.75 (Aug 28 — FRED's `DTWEXBGS` lags a week)
against a 119.55 200-day: **0.67% below**, the composite's fragile leg, unchanged. M2 y/y 5.41%
against 4.53% (3m) and 4.06% (6m). Composite **2 of 3, PARTIAL**, unchanged.

Net liquidity **$5,768.7B** on Sep 2, below its 4-week ($5,839.6B), 13-week ($5,833.7B) and 52-week
($5,986.6B) averages, and $11B lower than the Aug 26 reading; the TGA rose $17B to **$967.9B** ahead
of the first enlarged buyback on Sep 9; RRP $0.7B. US recession odds on Polymarket 6.5% (from 8% on
Aug 19). Every macro axis the report tracks moved against the liquidity turn again, except the dollar,
which held.

### Geopolitics row moved to headwind

The `mac` geopolitics row still read "De-escalating" with a tooltip about Hormuz calm and Brent at
$76, two passes after this log recorded the Aug 30–31 exchange of fire and one after Brent crossed
$90. It contradicted the Fed and Rates rows on the same page. Refreshed to **re-escalating** and moved
`e:` from `m` to `h` in all three languages (the `e:` field is logic, byte-identical across
languages). Found by a second opinion reading the rendered page rather than by the stale-number sweep — a row
can be stale without containing a number, which the sweep cannot catch.

### ETF flows: third Monday over the bar, and the largest day since January

`etf.d20` **+$3.44B** through Sep 4 (SoSoValue), 5-day +$0.99B, **60-day +$2.06B** (from +$0.58B
on Sep 1), YTD −$1.00B, cumulative $55.6B, AUM $101.3B. Daily, per Farside via coverage: Aug 31
+$217M, **Sep 1 −$236M** (the first outflow day since Aug 28; IBIT −$201M), Sep 2 +$101M, **Sep 3
+$731M — the largest single day since January** (IBIT +$454M), Sep 4 +$175M with only IBIT and FBTC
positive going into the holiday. Week of Aug 31–Sep 4: ~+$987M. The Farside daily figures and the
SoSoValue 20-day arbiter are different sources with different windows and are not spliced; the
arbiter is the one that adjudicates.

### The bounce outlasted both precedents in time, not in size

**+42.4%** at $82,300 on Sep 3, **64 days (week 9.1)** off the low. The 2022 bear rally topped in week
8.3 and the 2018 one in week 3.9, so this bounce has now run longer than either — a comparison the
Sep 1 entry could not make, when the peak sat exactly on the 2022 week. In amplitude it is still under
both (+43.1% and +45.7%), and the pre-registered marker is +45.7% (~$84.2K): the gap closed from 4.7
to **3.3 points**, and price has since retraced to ~$78.9K, 4.1% under the high. The duration
comparison is new evidence and goes into the ledger below. The marker is an amplitude marker and does
not move: it was written on Aug 24 so that it would not be re-derived at whatever level price reached.

### Strategy: the second week is unfiled, and a dated route back to selling appeared

No 8-K covering Aug 31–Sep 6 has been filed — Sep 7 was Labor Day, so it is due once the US session
returns. Checked on EDGAR: the filings in September so far are the Aug 31 8-K (filed Sep 1, the
purchase) and a second Sep 1 8-K that only sets the preferred dividend rates (STRC 12.00%, paid
semi-monthly; STRF/STRK/STRD/STRE quarterly). So whether the Aug 24–30 purchase was a one-off is still
open, and the `mac` row says so. A public tracker quotes mNAV ~1.12× on the EV definition.

**New and dated inside the window:** MSCI has reopened its consultation on excluding "non-operating"
digital-asset treasury companies from its investable-market indexes — comments open to the end of
September, a decision expected mid-October, effective at the November index review. Coverage estimates
~$2.8B of passive outflow from MSTR; Strategy's public response called the proposal a pretext. This is
the re-arming route the Strategy row had not named: forced index selling widens the discount, a wider
discount makes the ATM dearer, and the dividend still has to be paid. Added to the scheduled-events
row at all three dates and to the Strategy row's tooltip. It is not a catalyst yet; it is a calendar.

### The second-catalyst bar was tested for the first time since July

**The Liquid Network — a Bitcoin sidechain exchanges use to move coins — was exploited for ~$320M
(~4,000 BTC) on Sep 7** (Bloomberg, CoinDesk). The attackers claim to be white-hat and to intend
returning the funds for a fee; that is unverified and is labelled so in the row. It is the largest
crypto-native event since the Coldcard exploit (~$120–140M) and about two-thirds of the $500M bar.
Under the bar, and not a solvency event unless a custodian turns out to be uncovered; watch whether
the funds come back. No stablecoin left 12bp of par in the week. Also dated: the FTX cash
distribution starts Sep 30 (record date Aug 15); Mt. Gox holds ~34,504 BTC with the Oct 31 deadline
and moved nothing in the week.

Two calendar corrections from the research. The SEC's Regulation Crypto Assets was **published in
the Federal Register on Aug 21**, so its 60-day comment period closes **Oct 20** — the row had
deliberately left this "mid-to-late October" until the publication date was known, and it is pinned
now. And the Anthropic listing is now reported for **October** rather than late September, with a
raise above $60B; still trade-press, still not company-confirmed, and the row moves it to October and
says so.

### Polymarket: the first move in four reads, and it went toward the counter-scenario

Gamma API snapshot at the time of this pass, open contracts only, Sep 1 in parentheses: ↓$60K
**24.5%** (28.5), ↓$55K **20.5%** (23.5), ↓$50K 14% (15.5), ↓$45K 8.5% (7.5), ↓$40K 6.5% (6.5);
interpolated at the $57,800 low, ~23%, so the low-is-in read is **~77%**, from ~74% on Aug 24, Aug
26 and Sep 1. The revisit rungs eased — ↓$65K 33.5%, ↓$70K **52.5%** (59), ↓$75K 77.5% (86.5) — so
the market's median path still touches $70K, leg 1's bar, but only just. Upside repriced *up*: ↑$85K
**71.5%** (61.5), ↑$90K **49.5%** (44.5), ↑$95K 32% (31.5), ↑$100K 24.5% (22). The $90K rung —
falsifier #2's level — is now a coin flip.

### The counter-scenario is held at 40%, for a different reason than last week

For it, since Sep 1: the market moved, +3 points, after three flat reads; the rally outlasted both
precedents in duration; the highest weekly close since May; the ribbons Up seven days with a positive
retarget; the ETF leg over its bar for a third Monday with the 60-day at +$2.06B; the adjusted premium
positive on the adjudicated day. Against it: a September hike is now the modal outcome and payrolls
beat by 109K; Brent above $95; a $320M exploit; the premium negative on seven of the last eight
closes; the valuation rows did not move by a single state; price is 4% off the high; and the strongest
possible "for" item — a second week of Strategy buying — is not in hand because the 8-K is not filed.

Held at **40%**. Last week's reason was "the market has not moved", and that is no longer true, so the
reason is stated differently: the ledger is two-sided in a different way, and the marker is uncrossed
at 3.3 points. The market is at ~77% and the report at 40%; the gap is the report's stated
disagreement, and it narrows when the marker is crossed or the valuation rows move, not when a week
tilts.

### Supporting reads

- **Funding** 7-day average **+0.0047%/8h** (~+5.2% annualised), last +0.0045%; down from +0.0081%
  on Sep 1, still positive against the row's −0.005% bar. Funding z < −2 is not in sight.
- **Fear & Greed** 73 (Sep 5) → 71 → 69 (Sep 7). Greed on every print.
- **Aggressive-buy triggers**: still **1 fired · 1 partial · 2 not fired**. ETF fired and extended;
  hash PARTIAL with seven days Up; premium NOT FIRED by 0.3bp; Fed moved further away.

### Other falsifiers, cross-checked

**#1** (new ATH) — $126,296, far off. **#2** (above ~$90K for eight consecutive weeks with fewer than
three families lit) — high $82,300, not in play; the market now prices ↑$90K at 49.5%. **#3** (week
70 = Feb 2027) — not due. **#4** (low below $30K) — not in play; its named mechanism gained a dated
route (MSCI) and no event. **#5** (bottom confirmed on fewer than 8 of 15) — not in play.

### What was deliberately not changed

- **No threshold, no weight, no `BS_W`, no `CORE` membership, no ladder band, no probability.**
- **The premium convention and window.** Raw governs, Monday close adjudicates. The three-window
  table above is the input to the design review; the review is a decision for the owner of the ladder
  and was not run in the pass in which two of its candidate outcomes would fire the trigger.
- **`hash` stays PARTIAL** and no persistence rule was pinned, for the reasons measured above.
- **`sthmvrv`'s ≤0.80 threshold** stays under prospective review, unchanged.
- **`lth` and `resv`** carry their Aug 19 readings; SLOW rows, nothing dated to this week found.
- **The bottom window and ladder bands.** Nothing this week touched them.
- **`mac_h` still reads "Reading (Aug 19, 2026)".** Refreshed this pass: Fed policy, Geopolitics,
  US recession odds, 2nd catalyst, Strategy, Scheduled events. Carrying a live figure and refreshed
  only in their narrative tail or not at all: Rates, Liquidity, US dollar, Credit spreads, Spot ETF
  flows. **Not refreshed since Aug 19: Trade & tariffs, Equities divergence.** The header moves when
  those two are re-checked, not before.

### Stale-number sweep, per the Aug 26 procedure

Searched `index.html`, `README.md`, `MAINTENANCE.md` and `og-card.html` for the previous pass's
headline figures — `1.0046`, `ten days at zero`, `week 47`, `46% above Realized Price`, `+41.0%`,
`81,479`, `~74%`, `3.35B`, `−0.022%`, `next adjudication is Mon Sep 7`, `Sep 1` tags — and checked
each hit is a dated statement or a fix. Fixed: the thesis paragraph's SOPR figure, "week 47" and
"1.10" (×3); `ph_notes[2].tip`'s "46% above Realized Price" (the DOM renders 50%) and its bounce
sentence (×3) — the key MAINTENANCE names as a repeat offender, stale again; the replacement is
*dated* ("50% on Sep 7") rather than re-typed as a present-tense reading, because the page already
computes the live ratio in the thesis paragraph; README line 5. Two figures were re-typed as
present-tense and will need the weekly cadence to carry them: "week 48" in `th_p` (×3) and the
"37% rally" gloss next to it. The
`og-card.html` stat reads 4%, matching `cal_sum`'s "4% today", so the card is not regenerated. The
research tag moves to **Sep 7, 2026** in all three languages, because narrative rows were refreshed
and not only the trigger cards.

**Carry into the next pass (Sep 14 window):** Strategy's 8-K for Aug 31–Sep 6, due Sep 8 — a second
buying week makes the de-arming a pattern, a sale re-arms the gate; **August CPI on Sep 11** and what
the Sep 15–16 pricing does after it; the first enlarged buyback on Sep 9 against the TGA ($967.9B) and
net liquidity; `DTWEXBGS` against its 200-day (0.67% away; FRED's latest print is Aug 28, so the
Sep 14 pass will see the Sep 4 week at best); whether the premium prints positive on a *Sunday*
close, or the owner decides the leg-2 form from the table above; ribbon persistence (14 days would
still be under the rejected 28); the bounce against the +45.7% marker and against $82,210, the last
higher weekly close; whether the Liquid Network funds come back; the MSCI comment close at end-Sep;
an Anthropic public filing; and `mac_h`, which needs Trade & tariffs and Equities divergence
re-checked before it can move.

---

## 2026-09-04 — A dated IPO calendar entered the window row, with the one price measurement that justifies it

**Why an IPO is on a bottom-window calendar at all.** A reader asked whether BTC fell around the
SpaceX IPO. It did, and the shape of the fall is specific enough to be worth writing down before
the next one, because the next one is scheduled inside this report's own projected window.

**What was measured, from Binance daily closes rather than from press accounts.** SpaceX priced
after the close on Jun 11, 2026 and debuted Jun 12 on Nasdaq (SPCX, $135, ~$75B raised — the
largest listing on record; sources put the valuation at $1.75–1.77T and disagree at that
precision). Around it:

| | | |
|---|---|---|
| May 31 | $73,674 | the day before |
| Jun 1–6 | $73,674 → **$60,885** | **−17.4% in six sessions** |
| Jun 11 | $63,626 | priced |
| **Jun 12** | **$63,580** | **debut — −0.1% on the day** |
| Jun 15 | $66,329 | **+4.3%** three sessions later |
| Jul 10 | $64,162 | **+0.9%** four weeks later |

**The finding is a timing correction, not a confirmation.** The entire drawdown happened *before*
the listing, during book-building; the debut day itself was a non-event and BTC rose for three
sessions after it. The cycle low ($57,800, Jul 1) came 19 days later but only −5.6% below the
IPO-day price. That ordering is *more* consistent with the capital-rotation mechanism than the
naive version — allocating into an offering requires selling first — which is exactly why it is
worth recording: the naive version would have watched the wrong fortnight.

**The confound is real and is published with the claim.** The Mt. Gox trustee moved 10,422 BTC on
Jun 3 and ~$1.86B of leverage was liquidated inside the same 72 hours. Two candidate causes, one
observation, N=1. Contemporaneous press had already reached the same place from the other
direction: crypto.news ran the question on **Jun 8, four days before the debut**, and concluded
the IPO did not trigger the fall — which is itself evidence the fall preceded the listing.

**What went into the row, and what was deliberately kept out of it.** Company-confirmed and
stated as such: Anthropic's confidential S-1 on Jun 1, the Morgan Stanley / Goldman Sachs /
JPMorgan mandate on Jun 3, and the $65B round at a $965B valuation on May 28. *Not*
company-confirmed, and labelled in the row as trade-press and aggregator reporting: a public
filing targeted at end-August and a Nasdaq listing in late September or early October. There is
no date, no ticker and no price range, so the entry is explicitly undated inside the month rather
than pinned to a day — the same treatment the SEC comment-period deadline already gets in that
row.

**An attempted verification that failed, recorded so it is not repeated as fact.** An EDGAR
company search for a public Anthropic S-1 returned an empty feed. It was **not** treated as
evidence: the identical query returns an empty feed for SpaceX, which demonstrably completed an
IPO, so the query is broken rather than the answer negative. Nothing in the row rests on it.

**What this does not do.** It does not move the window, which is derived from cycle structure and
not from a catalyst calendar — the row's own tooltip already says so and that is the reason the
row exists. The value of the entry is pre-registration: if a bottom forms in the second half of
September it will be attributed to whatever was in the news that week, and this is the record that
the book-building fortnight was expected in advance, along with the honest note that one
observation cannot tell it apart from a Mt. Gox distribution.

---

## 2026-09-03 — The overlaid-cycles chart was drawn by hand, and the run-up was wrong by up to 59 points

**What prompted it.** A reader question — how does cycle 4's drawdown so far compare with the
others at the same week — ran into the fact that the report answers it twice, from two different
sources, and the answers disagree. The same-week table reads `D1`/`D2`/`D3`, three hardcoded
arrays; the click-to-compare panel calls `calcAtWeek()`, which computes from Binance history.
At week 47 the table read **C1 −67 / C2 −68 / C3 −71**. Measured closes say **−69.7 / −67.4 /
−70.8**. Not a large gap, but it **inverted the C1/C2 ordering**, and the report cites that
ordering when it argues successive bear markets are getting shallower.

**What the arrays actually were.** Not low-resolution — wrong. Sampled every 2–6 weeks, rounded
to whole percent, and read by `da()`, a step lookup that returns the last point at or before the
week asked for, so a week-47 query was answered with a week-44 value. Diffed against exchange
closes, week by week, on the weeks they had in common:

| | mean abs. error, pre-ATH | mean abs. error, post-ATH | worst point |
|---|---|---|---|
| C1 | 17.0 p.p. | 5.9 p.p. | week −4: drawn −25%, real **−82.2%** |
| C2 | 19.4 p.p. | 7.1 p.p. | week −5: drawn −12%, real **−70.6%** |
| C3 | 13.8 p.p. | 6.6 p.p. | week −16: drawn −15%, real **−53.4%** |

The pre-ATH half is where it is worst, and the failure is systematic rather than random: each
array draws the run-up as a smooth ramp easing into the top, when every cycle actually spent the
final weeks in a near-vertical leg. Cycle 1 was **70% below its own ATH three weeks before
printing it**, and 82% below four weeks before. Two specific distortions matter because the report reasons about them:

- **C3's April-2021 double top was erased.** Week −30 was drawn at −42%; the real reading is
  **−8.8%**. The chart showed a deep mid-cycle trough where there was a local high 8% from the
  eventual ATH — i.e. it drew away the single most-cited structural feature of cycle 3.
- **C2's COVID crash was drawn at the wrong week and the wrong depth.** Week 114 was drawn at
  −80%; real −49.8%. The real low, −72.9%, came three weeks later at week 117 (Mar 15, 2020).

**Why this was worth fixing rather than annotating.** The chart is the report's opening exhibit
and the run-up is half of it. `cvp_sum` argues cycle 4's amplitude was compressed "on the way up
as much as on the way down" — an argument about exactly the segment that was fabricated. The
numbers behind that claim come from the Pi Cycle, not from these arrays, so the conclusion
stands; but the picture offered as its illustration was not evidence for it.

**What replaced them.** `scripts/build_cycles.py`, in the pattern of `build_data.py`: it fetches
daily closes and rewrites the three `const` lines in place, one point per week from −82 to +140,
one decimal, using the **same definition the runtime uses** — `close / ATH_const − 1`, the close
being the last one at or before `ATH_date + 7w`, which is what `calcAtWeek()` does and what
`processKlines()` builds cycle 4 from. Three artefacts of the old arrays are gone with them: the
step-lookup error (every week is now present, so `da()` lands exactly), the whole-percent
rounding, and the disagreement between the chart and the click panel.

**Sources, and why they are mixed.** Binance BTCUSDT wherever it reaches, Bitstamp BTC/USD to
backfill what predates it — Binance's pair starts Aug 17, 2017, which is *after* cycle 2's
window opens (week −82 = May 22, 2016). That is presumably why the arrays were hand-drawn in the
first place: the report's own data source cannot draw C2's left half. So C1 is all Bitstamp, C3
all Binance, C2 carries one seam at week −17. The seam is placed in the run-up deliberately: the
feeds are not identical to the decimal — through the Oct–Nov 2018 Tether scare USDT traded at a
discount and BTCUSDT ran ~1.5% above BTC/USD, so C2's week 47 reads −67.9% on Bitstamp against
**−67.4%** on Binance. Half a point, but it is basis rather than noise, so it belongs on the side
of the chart where nothing is quantified. The post-ATH half — the part every table and claim
reads — is Binance throughout, matching the retro-calibration.

**A trap worth recording, because it nearly shipped silently.** The first run of the generator
produced C1 week 47 = −69.1% where a hand check said −69.7%. The cause was
`datetime.date.fromtimestamp()`, which reads a candle's 00:00 UTC open in **local** time; at
UTC−03 that labels every single day one early. Nothing errors, nothing looks wrong, and all three
series shift by a day. It was caught only because one value had been computed independently
beforehand. `--verify` exists for this class of failure: it refetches and exits 1 if the
committed arrays drift more than 0.15 p.p. from the sources. It was run against the old arrays
first, and failed at 58.6 p.p. — that number is the regression this change fixes.

**Two things deliberately left alone.**

- **The `PRIOR_LOWS` markers now sit 0.3–2.4 p.p. below their own lines** (C1 −85 marker vs a
  −82.6 line at week 59). This is correct and must not be reconciled: the marker is the true low
  day, the series samples one close every 7 days, and C1 bottomed on Jan 14, 2015 — three days
  before week 59's sample, after which price had already bounced. Re-sampling the series to
  weekly *minima* would close the gap and destroy comparability with cycle 4, which is built
  from point-in-time closes at runtime. Noted in the code so a future pass does not "fix" it.
- **Week 0 is pinned to y=0 in all three arrays.** No cycle closes at its own intraday ATH, so an
  honest week 0 reads −4% to −6% for cycles 1–3 (C3 closed $64,995 against a $69,000 ATH
  constant) against a hard 0 for cycle 4, whose series is seeded `{x:0,y:0}` by `processKlines()`.
  The four lines would miss each other at the one point the chart exists to align them on. The
  pin costs one week of fidelity per cycle and is documented rather than silent.

**What did not change.** No threshold, no conclusion, no table. The bear-market table's
−85/−84/−78 and the low dates are measured on the actual low day and were independently
confirmed correct in passing (C1's Jan 14, 2015 close of $171 against a $1,150 ATH is −85.1%).
The same-week comparison table will now print different numbers, but it prints them because they
are the measured ones — the direction of the report's argument is unaffected, and cycle 4 is if
anything *further* from precedent than the old arrays implied.

---

## 2026-09-02 — The window got a calendar: recurring macro prints added to the scheduled-events row

**What changed and why now.** Until today the `Scheduled events in the window` row listed only
structural, one-off items — the Treasury buybacks, the September FOMC, Mt. Gox, the midterms —
and deliberately left out the recurring macro releases on the grounds that CPI-and-payroll
noise is not cycle evidence. **That exclusion was correct while the Fed row read cut-versus-hold
and stopped being correct when it flipped to hold-versus-hike.** With a September hike at least
even money in one market (Kalshi ~59% on Aug 31 against CME ~58.6% *hold* on Aug 25), every
inflation and labour print between now and Sep 16 is a direct input to the one dated event the
report itself calls "a genuine shock to the window". The row now carries the full Sep→Dec
calendar in all three languages.

**Dates, and where each came from.** Not from memory — the BLS and BEA schedule pages were
fetched on Sep 2, 2026:

| Item | Date | Source |
|---|---|---|
| Employment Situation (Aug / Sep / Oct) | Sep 4 · Oct 2 · Nov 6 | `bls.gov/schedule/news_release/empsit.htm` |
| CPI (Aug / Sep / Oct) | **Sep 11** · Oct 14 · Nov 10 | `bls.gov/schedule/2026/09_sched.htm`, `.../news_release/cpi.htm` |
| PPI (Aug) | Sep 10 | `bls.gov/schedule/2026/09_sched.htm` |
| Personal Income & Outlays (PCE) | Sep 30 · **Oct 29** · Nov 25 | `bea.gov/news/schedule` |
| Q3 GDP advance | Oct 29 | `bea.gov/news/schedule` |

Two of those placements matter more than their being on a calendar. **August CPI lands Sep 11,
four days before the FOMC** — the last inflation print the committee sees. And **September PCE
and Q3 GDP advance both land Oct 29, the morning after the Oct 27–28 FOMC**, so the October
meeting is decided without them and repriced by them within a day.

**Derived rather than sourced, and labelled as such on the page:** the quarterly options expiry
(Sep 25 — last Friday of the quarter, stated that way in the row so the derivation is visible),
the cycle clock crossing the ~370-day C2/C3 average around **Oct 11** (ATH 2025-10-06 + 370),
and week 60 = **Nov 30**, which the report already uses as the window's close.

**One date was deliberately *not* printed.** The Aug 19 SEC Regulation Crypto Assets proposal
carries a 60-day comment period, and the obvious arithmetic gives Oct 18 — which is both a
Sunday and, more importantly, wrong in kind: the clock runs from **Federal Register publication**,
which lags a proposal by days to weeks. The row says "mid-to-late October" and states the
reason. Pinning it to a day is a Sep 7 to-verify.

**Recorded here, not on the page: $70K now does double duty.** Falsifier #6's leg 1 asks for a
weekly close above ~$70K; short-term-holder cost basis is **$70,148.64** as of Aug 31. The two
numbers arrived independently — leg 1 was set from the bear-rally structure, the STH basis is
computed — and they have converged on the same level. A weekly close below it would un-fire the
deploy trigger and put the STH cohort underwater in the same candle, which is the cleanest
single level on the chart right now. Left out of the UI on purpose: it is an observation about
two thresholds, not a new threshold, and inventing a rule out of a coincidence in the pass that
notices it is the failure mode this log exists to prevent.

**`an_asof` deliberately not bumped.** MAINTENANCE §Procedure bumps the snapshot badge for a
research pass; this was one row plus a calendar lookup. Moving it to Sep 2 would assert that
Fed policy, Strategy, tariffs and geopolitics were re-researched today, which they were not.
It stays **Sep 1, 2026**.

**Two pieces of drift found while in the file:**
- **Fixed:** `MAINTENANCE.md`'s footer read "Last research snapshot: Aug 19, 2026" against
  `an_asof`'s Sep 1 — two research passes stale, and unambiguous, so it moved to Sep 1.
  Its `an_asof` row also said "(EN + PT)" when there have been three keys since the Spanish
  translation shipped; now "(EN + PT + ES)", with the don't-bump-on-a-targeted-edit rule
  written into the same cell so the next pass does not have to re-derive it from this log.
- **Flagged for Sep 7, not fixed:** `mac_h` still reads "Reading (Aug 19, 2026)" in all three
  languages while the rows underneath it were rewritten on Aug 31 and Sep 1. Fixing it honestly
  requires knowing which rows each pass actually refreshed — a pass decision, not an edit.

**Verified by rendering**, per the standing rule: script block extracted and `node --check`ed,
then `google-chrome --headless --dump-dom` against `localhost:8931` — 426KB of DOM, no
`INFO:CONSOLE` lines, the new row present. The check was not ceremonial: the row is a
single-quoted JS string literal and every apostrophe in the new text had to be a curly `’`, or
all three languages would have gone dark at once. **Rendered in EN only** — Portuguese and
Spanish were checked by `node --check` and by the replacement being the same string-value
substitution with no key added or removed, which is weaker and is stated as such.

**And a self-correction on the same rule, caught after the commit.** The first version of this
entry said the render confirmed "the stage still reading TOO EARLY". It did not: what had been
grepped was a count of the four stage names in the DOM, which matches the ladder *legend* inside
`th_stage_tip`, not the live headline. Re-rendered against the Sep 2 06:00 UTC `data.json`
(on-chain through Sep 1: SOPR 1.0024, Puell 0.9361, STH basis $70,269.54; `etf.d20` 2.90) and
read the headline element itself: **"Too early", 0 of 4 families lit, 1/15 active, 5 partial,
expert 18% · equal 23%** — unchanged from the Sep 1 pass. The claim was true; the evidence
offered for it was not the evidence. Exactly the failure this file exists to make expensive.

## 2026-09-01 — The Aug 31 adjudication, run two days late: 2 of 3 again, and the premium had already flipped on days the window does not look at

The second scheduled adjudication of falsifier #6. The pinned window was **Monday Aug 31, 00:15 UTC**
(MAINTENANCE §2b); this pass ran on the evening of Sep 1 in Brazil (≈02:30 UTC Sep 2), about 50
hours late. It is still a clean adjudication, because every input the window uses was fixed before it
opened and none of them can be affected by looking later: the Aug 24–30 weekly candle, the Aug 30
daily closes, and the ETF figure that `data.json` carried at 00:15 UTC Monday (the Aug 30 19:08 UTC
build, through Aug 28). Nothing here was measured on the incomplete Sep 2 candles.

BTC **~$77.1K**, **−38.9%** from the ATH, day 330 of ~370 on the cycle clock (week 47 post-ATH),
week ~8.9 off the Jul 1 low of $57,800.19 and **+33.5%** above it. The Sep–Nov bottom window opened
today, which under MAINTENANCE §2 moves the research cadence to **weekly**.

**The recommendation is unchanged. Stage TOO EARLY, 0 of 4 families lit, ladder unfilled, nothing
deployed.** The probe (20%, $52–57K) and core (45%, $44–50K) tranches remain empty. Next
adjudication: **Monday Sep 7, 00:15 UTC**.

### Falsifier #6 at the Aug 31 window: 2 of 3, not fired

| Leg | Bar | Reading at the window | |
|---|---|---|---|
| 1 — weekly close | > ~$70K | **$77,682.00** (Aug 24–30 candle: $77,734 open, $81,478.87 high, $76,670.01 low) | **FIRED**, by 11% |
| 2 — Coinbase Premium | positive | **−0.0217%** raw, Aug 30 daily close (Coinbase $77,665.14 vs Binance $77,682.00); −0.0187% USDT-adjusted | **NOT FIRED** |
| 3 — ETF 4-week net | > +$1.5B | **+$3.31B** (`etf.d20` through Aug 28, the figure live at 00:15 UTC) | **FIRED** |

Same configuration as Aug 24, same leg missing, and this time the miss is not marginal: Aug 30 is
negative on both conventions and by more than three times the Aug 23 gap.

### Leg 2: the streak broke on Aug 26, and the window never saw it

Daily closes, raw convention (Coinbase `BTC-USD` ÷ Binance `BTCUSDT` − 1), USDT-adjusted alongside:

| | Aug 24 | Aug 25 | **Aug 26** | **Aug 27** | Aug 28 | **Aug 29** | Aug 30 | Aug 31 | Sep 1 |
|---|---|---|---|---|---|---|---|---|---|
| raw | −0.0141 | −0.0157 | **+0.0031** | **+0.0321** | −0.0086 | **+0.0050** | **−0.0217** | −0.0236 | −0.0521 |
| USDT-adj | +0.0109 | −0.0077 | +0.0001 | +0.0181 | −0.0076 | +0.0010 | −0.0187 | +0.0134 | +0.0019 |

**The ~99-day negative streak ended on Aug 26.** Three of the seven closes in the adjudicated week
printed positive on the governing convention — Aug 26, Aug 27 (+0.032%, the widest positive print
since May) and Aug 29 — and CoinDesk reported the flip on Aug 28 ("after nearly 100 consecutive days
underwater"). None of the three fell on the one day the window reads, the completed UTC day before
Monday. The leg therefore did not fire, and under the conventions pinned on Aug 21 that is the
correct result: the threshold text is *sustained* > 0, the window is the Monday close, and a
Wednesday–Thursday–Saturday scatter with negative prints between them is neither.

It is, however, the concrete case the deferred design review was waiting for. On Aug 21 this log
recorded that leg 1 is price, leg 3 chases price, and leg 2 is the only leg that measures a distinct
cohort; on Aug 24 and Aug 26 it deferred re-specifying the trigger because those were maximally
reactive moments. This pass is one too — re-specifying the leg to "any positive close in the week"
would fire it retroactively — so the design review **stays deferred**, and the fact that the
Monday-pinned form and a plausible weekly form now give different answers is recorded here as the
first evidence for that review rather than acted on.

Two further reads on the same table. Sep 1 printed **−0.052% raw**, the most negative close since
Aug 18 (−0.0681%), and **+0.002% adjusted**, because Coinbase `USDT-USD` closed at 0.99946 — the whole gap fits
inside the tether discount again, exactly the Aug 19 finding. And the adjusted column is positive on
six of the nine days, so on the convention that does *not* govern, the US bid has been level or
slightly ahead of the offshore one for most of a fortnight.

### The checklist moved off zero, by four ten-thousandths of SOPR

`CORE` rescored through the same `RULE` object the calibration replays, on-chain values as of
**Aug 31** (`data.json`), spot $77,142:

| Rule | Aug 26 | Today | |
|---|---|---|---|
| Puell | 0.9454 | **1.0045** | NOT YET (crossed back above 1.0) |
| MVRV-Z | 0.8757 | 0.8514 | NOT YET |
| SOPR | 1.0103 | **1.0046** | **PARTIAL** (bar < 1.005) |
| Price ÷ 200W MA | +21.8% | +19% ($64,633) | NOT YET |
| Price ÷ Realized Price | 1.49 | 1.46 ($52,672) | NOT YET |
| NUPL | 0.3302 | 0.3295 | NOT YET |
| STH-MVRV | 1.13 | 1.10 (basis $70,149) | NOT YET |
| Drawdown | −37.9% | −38.9% | NOT YET |

**Expert 4%, equal 6%** — one PARTIAL of eight after ten consecutive days at zero, against 95% at
the confirmed Nov 21, 2022 bottom. Read it for what it is: SOPR sits 0.0004 under a bar it will
recross on any up day, so this is the instrument twitching, not turning. It did break two pieces of
prose that had hard-coded the zero — the thesis paragraph's "zero, not merely low" and the README's
"0% today" — which is the drift MAINTENANCE §5 warns about; both fixed, the first by removing the
word rather than by re-typing a number the page already computes.

Across all 15 rows: **expert 18%, equal 23%**, 1 ACTIVE (`etf`), 5 PARTIAL (`hash`, `lth`, `resv`,
`fed`, `sopr`), **0 of 4 families lit → TOO EARLY**. Families: Valuation 0 of 4; Capitulation 1.0 of 5
(needs > 2.5); Supply & flows 2.0 of 5 (needs > 2.5); Macro 0.5 of 1. Rendered headless and read off
the page, not recomputed by hand.

**The expert/equal gap is now 5 points**, breaching the ~3-point note in §2b for the second pass
running. Re-derived rather than copied: the six lit rows carry weights 5, 6, 5, 3, 7 and 5 against a
mean of 6.67, so five of six sit below it and one (`fed`, 7) marginally above; their weighted mass is
18 of 100 while their count is 3.5 of 15. The sentence written on Aug 24 ("every lit row at or below
average") is no longer literally true, but the mechanism is the same: which rows happen to be lit,
not the weights. **Recorded, not acted on.**

### Hash Ribbons crossed on Aug 26 — and the row stays PARTIAL, with the reasons written down

The BGeometrics `hashribbons` series (the source the Aug 18 and Aug 24 measurements used) reads:

| | Aug 25 | **Aug 26** | Aug 27 | Aug 28 | Aug 29 | Aug 30 | **Aug 31** | **Sep 1** |
|---|---|---|---|---|---|---|---|---|
| 30d (EH/s) | 906.8 | 910.2 | 914.1 | 910.8 | 910.0 | 909.7 | 908.1 | 907.5 |
| 60d (EH/s) | 909.4 | 907.2 | 907.9 | 907.2 | 905.8 | 907.0 | 909.0 | 907.2 |
| gap | −0.29% | **+0.34%** | +0.68% | +0.40% | +0.46% | +0.29% | **−0.10%** | **+0.03%** |
| state | Down | **Up** | Up | Up | Up | Up | **Down** | **Up** |

So the 30-day average did cross above the 60-day on Aug 26, for the first time since Jun 3 — the row's
threshold text, "30d > 60d after capitulation", is literally met on seven of the last eight days. Three
things were checked on the full 1,461-day series before deciding what that is worth:

1. **The state field carries no memory.** It equals `sign(sma_30 − sma_60)` on every one of 1,461
   days, zero exceptions. "After capitulation" is the analyst's judgement, not the field's; a naive
   rule on it would have read ACTIVE for 278 straight days through 2023–24.
2. **The preceding Down stretch is the longest in the window.** Jun 3 – Aug 25 is **84 days**; the next
   longest are 52 (Jan 5 – Feb 25, 2026) and 48 (Nov 27, 2022 – Jan 13, 2023, the one that bracketed
   the last confirmed bottom). By duration this is a real capitulation. By depth it is not much of one:
   the 60-day average fell from ~925 to ~907 EH/s, about 2%.
3. **The 2022 parallel is close in timing and shape-different.** The Jan 14, 2023 cross came 54 days
   after the Nov 21 low with price +33.6% above it ($20,872 vs $15,617). The Aug 26 cross came 56 days
   after the Jul 1 low with price +36.7% above it ($79,024 vs $57,800). But 2022's Down began on Nov 27,
   *after* the low, and this one began on Jun 3, four weeks *before* it — the ribbons capitulated into
   the low in 2026 and out of it in 2022. The parallel belongs in the counter-scenario ledger below;
   it does not settle the row.

Persistence was tested as a candidate rule and **rejected**: the Feb 26 – Mar 25, 2026 Up held 28
days and still preceded the July low by three months, while the Jan 3–4 Up (two days, +0.01%) is the
known misfire. No run length in the series separates the crosses that held from the ones that did
not, so no prospective rule is pinned this pass. The row stays **PARTIAL** on a reading the tooltip
already anticipated — the state whipsawed on Aug 31 and sits +0.03% from flipping again — and the
card now says the cross printed rather than "precondition converging". Note the stage would not move
even at ACTIVE: Capitulation would read 1.5 of 5 against a strict 2.5. The decision is not
load-bearing, which is the right kind of decision to leave on the conservative side.

Difficulty: the next retarget is estimated for ~Sep 5 at **+1.10%** (mempool.space, read at the time
of this pass), against −0.94% on CoinWarz. The card's last projection (+0.45% for Aug 23) printed
−1.31%, so the figure is quoted with its source and not leaned on.

### Strategy resumed buying, which reverses the Jul 24 finding

Verified against the 8-Ks, not the coverage. **Aug 24 8-K:** no bitcoin bought or sold Aug 17–23,
holdings 840,447 BTC. **Aug 31 8-K:** **4,603 BTC bought for $369.7M at $80,318** between Aug 24 and
30, funded from the ATM (4,531,421 MSTR shares, ~$602.8M), taking holdings to **845,050 BTC** at an
aggregate cost of $63.73B, average $75,412. Coverage adds that $151.8M of the same proceeds bought
STRC back and $50.7M paid STRC dividends; a public tracker quotes mNAV ~1.02× on the EV definition
(basic mNAV, which this report last measured at ~0.66× on Aug 19, was not re-measured).

This is the first purchase since the selling began in late June, at a price above the treasury's own
average, in a week when the equity traded at a premium again. The Jul 24 entry named Strategy "a
structural seller" and armed the capitulation gate on it; the Aug 19 entry recorded the first paused
week as "the first evidence the sales are discretionary rather than forced". A $370M purchase is the
second piece of that evidence and the stronger one. Consequences:

- The `mac` catalyst row moves from *headwind / emerging* to **mixed / de-armed for now**. The
  dividend run-rate ($1.76B annualised) has not changed and the mechanism has not gone away, but a
  forced seller does not buy at $80K.
- The capitulation tranche's crypto-native gate steps back a second time: **partially armed → armed
  in name only** until a forced sale reappears. It still requires funding z < −2, which is nowhere
  near (see below).
- Falsifier #4's named mechanism, leveraged corporate-treasury liquidation, is **less live** than at
  any point since June.
- This cuts toward the counter-scenario and is entered in its ledger as such.

Also checked and rejected as catalysts: the ~$15B August contraction in stablecoin supply (USDT
~$189B → $183.2B, USDC ~$80B → $72.1B, attributed to the GENIUS Act yield ban pushing balances into
tokenised Treasuries). Both stayed within 12bp of par; that is redemption, not a depeg. No exchange
failure, no exploit above the $500M bar, no Mt. Gox movement in the week.

### Macro moved against liquidity, and the composite's dollar leg is the fragile one

The composite still reads **2 of 3, PARTIAL**, re-derived from `data.json`: M2 y/y 5.41% against
4.53% (3m) and 4.06% (6m), accelerating ✓; broad USD 118.75 vs a 119.55 200-day, below ✓; real 10-year
2.42% vs a 2.04 200-day, above ✗. Two things about that reading:

- **The dollar leg is 0.7% from flipping.** If `DTWEXBGS` closes above its 200-day the composite goes
  to 1 of 3 and `fed` goes OFF — the Macro family's only row.
- **The real 10-year is 5bp from its two-year high** (2.47%). The nominal 10-year hit 4.73% on Aug 28
  in FRED and, per Bloomberg, **topped 4.75% on Aug 31 with a 4.80% high, the highest since January
  2025**; the 2-year is 4.34% against a 3.82 200-day and a 4.40 two-year high.

What moved it, dated: **July PCE on Aug 26** — headline 3.7% y/y, core 3.3%, income and spending both
above forecast. **BLS preliminary benchmark on Aug 28: −79K** (−0.1%), private payrolls −178K — the
revision flagged in advance as large turned out small. **Brent above $90 on Aug 31** after the first
exchange of fire in the Strait of Hormuz in about a month (a US strike on an island; Iranian attacks
on the UAE and Jordan). Sep 15–16 FOMC pricing is now **source-dependent**: Kalshi on Aug 31 prices a
25bp hike at ~59% and a hold at ~38%; CME FedWatch on Aug 25 read a hold at ~58.6%. Those are
different instruments six days apart across an oil-driven yield spike and are not spliced into the
"~62% → ~38% → ~32%" series the Fed trigger card was carrying — that series is retired from the card
and the card now says a hike is at least an even-money proposition in one market. Whatever the exact
number, the direction is the opposite of the last three passes: the Fed trigger moved **further away**.

Net liquidity: $5,779.5B on Aug 26, below its 4-week ($5,824.8B), 13-week ($5,872.2B) and 52-week
($5,978.6B) averages, with the TGA at $950.7B ahead of the Sep 9 buyback enlargement. Credit: HY OAS
2.63% against a 2.59% two-year low — still no stress, still a depth signal only.

### ETF flows: the quarter turned positive

At the window `etf.d20` was +$3.31B; it is **+$3.35B** now (through Aug 31), with the 5-day at +$0.80B.
**The 60-day is +$0.58B, positive for the first time since the outflow regime began** — the "sharp
reversal inside a still-negative quarter" caveat of Aug 24 and 26 no longer holds and is removed from
the ETF trigger card. YTD −$1.77B, cumulative $54.8B, AUM $99.6B. The daily texture: Aug 25 +$314M,
a nine-session inflow run ended by **−$202M on Aug 28** (the day of the intraday reversal), +$217M on
Aug 31 with IBIT +$206M. Week of Aug 24–28: +$925M.

### The bounce peaked at +41.0% in week 8.3 — the exact week the 2022 rally topped

$81,478.87 on Aug 28, **+40.96%** off $57,800.19, 58 days (week 8.3) off the low. The 2022 bear rally
topped at +43.1% in week 8.3; 2018's at +45.7% in week 3.9. The pre-registered marker is +45.7%
(~$84.2K) and the gap to it is **4.7 points**, from 5.1 on Aug 26. Aug 28 was also an outside
reversal: $80,250 open, $81,479 high, $76,888 low, $77,846 close (−3.0%), which coverage attributed to
a short squeeze into Jackson Hole and profit-taking out of it. The Aug 24–30 week closed flat, −0.07%.

**Not called a top.** Four sessions after a spike is not enough to say the rally has ended, and the
Aug 24 entry's rule is that the marker governs in both directions: the number does not go up because
price approaches it, and it does not go down because price backs away from it.

### The counter-scenario is held at 40%, and this time the ledger is two-sided

For the counter-scenario since Aug 26: Strategy back as a buyer (the strongest item); three positive
premium closes; the ribbon cross with its 2022 timing parallel; the 3-month ETF figure turning
positive; the trigger reading 2 of 3 for a second Monday. Against it: the rally peaked at the
precedent week and reversed intraday; macro tightened on every axis the report tracks (nominal and
real yields, oil, hike odds); the premium is back to its most negative raw close since Aug 18;
Polymarket is flat at ~74% for the third read with the upside rungs repriced *down*; the checklist's
only movement was toward the base case, and that by a rounding error.

The market: Gamma API snapshot at the time of this pass, open contracts only — ↓$60K **28.5%** (29.5),
↓$55K **23.5%** (22.5), ↓$50K 15.5% (16.5), ↓$45K 7.5% (9.5), ↓$40K 6.5% (7.5); interpolated at the
$57,800 low, ~26%, so the low-is-in read is **~74%**, unchanged from Aug 24 and Aug 26. Upside: ↑$85K
**61.5%** (68.5), ↑$90K **44.5%** (48.5), ↑$95K 31.5% (37.5), ↑$100K 22%. Two rungs not quoted before
are worth having: ↓$70K **59%** and ↓$75K **86.5%** — the market's median path for the rest of 2026
revisits $70K, which is the leg-1 bar.

Held at **40%**. The arguments roughly cancel, the marker is uncrossed, and the market has not moved.
Re-deriving the number on a mixed week would be the drift the Aug 24 entry was written to prevent.

### Supporting reads

- **Funding** 7-day average **+0.0081%/8h** (~+8.8% annualised), last +0.0080%; still at or near the
  cap, still on the wrong side of the row's −0.005% bar by nearly three times its magnitude. Funding
  z < −2, the capitulation tranche's second condition, is not in sight.
- **Fear & Greed** 73 (Aug 24) → 74 → 65 → 71 → 73 (Aug 28) → 68 → 69 → 62 (Aug 31) → 69 (Sep 1).
  Greed on every print.
- **Aggressive-buy triggers**: still **1 fired · 1 partial · 2 not fired**. ETF fired and extended;
  hash PARTIAL with the cross now printed; premium NOT FIRED but no longer a streak; Fed moved away.

### Other falsifiers, cross-checked

**#1** (new ATH) — $126,296, far off. **#2** (above ~$90K for eight consecutive weeks with fewer than
three families lit) — high $81,479, not in play; Polymarket ↑$90K 44.5%. **#3** (week 70 = Feb 2027)
— not due. **#4** (low below $30K) — not in play, and its named mechanism weakened this week (above).
**#5** (bottom confirmed on fewer than 8 of 15) — not in play.

### What was deliberately not changed

- **No threshold, no weight, no `BS_W`, no `CORE` membership, no ladder band, no probability.**
- **The premium convention and window.** Raw governs, Monday close adjudicates. The streak-break is
  evidence for the deferred design review, not a reason to run it now.
- **`hash` stays PARTIAL** and no persistence rule was pinned, for the reasons measured above.
- **`sthmvrv`'s ≤0.80 threshold** stays under prospective review, unchanged.
- **`lth` and `resv`** carry their Aug 19 readings; nothing dated to this week was found for either,
  and they are SLOW rows on a 2–4 week cadence. `resv` is still blocked on the paywalled endpoint.
- **The bottom window and ladder bands.** The one vector on the window still points later, not
  earlier (Jul 25 entry); nothing this week touched it.

### Stale-number sweep, per the Aug 26 procedure

Searched the file for the previous pass's headline figures — `+40.6%`, `81,273`, `3.03B`, `−0.016%`,
`Aug 25`, `next adjudication is Monday Aug 31`, `−1.30B`, `still negative`, `~32%`, `week to Aug 16`,
`840,447`, `0% today`, `not merely low` — and checked each hit is a dated statement or a fix. The
research tag moves to **Sep 1, 2026** in all three languages, because this pass refreshed narrative
rows (Strategy, Fed pricing, rates, events) and not only the trigger cards.

**Carry into the next pass (Sep 7 window):** whether the ribbon state holds Up through the week or
whipsaws again; whether the premium prints positive on a *Sunday* close; the ~Sep 5 retarget against
the +1.10% estimate; the Sep 9 buyback start and its effect on the TGA and net liquidity; whether
`DTWEXBGS` crosses its 200-day (the composite's fragile leg); the Sep 15–16 FOMC as the first dated
event inside the window, with a hike now a live outcome; and Strategy's Sep 8 8-K — a second week of
buying makes the de-arming a pattern.

---

## 2026-08-26 — Interim check: the two live legs moved in opposite directions, and nothing changed

Not an adjudication. The pinned window for falsifier #6 is Monday 00:15 UTC (MAINTENANCE §2b);
the next one is **Aug 31**. This is the between-Mondays read the Aug 24 entry's cadence implies
now that the Sep–Nov bottom window is six days out, and it is written down mainly to record two
things that moved and one thing that deliberately did not.

BTC **~$78.4K**, **−37.9%** from the ATH, week 46 post-ATH, week ~7.9 off the Jul 1 low of
$57,800.19 and **+35.6%** above it.

**The recommendation is unchanged. Stage TOO EARLY, 0 of 4 families lit, ladder unfilled,
nothing deployed.** The probe (20%, $52–57K) and core (45%, $44–50K) tranches remain empty.

### Falsifier #6: still 2 of 3, but not the same 2-of-3

| Leg | Bar | Aug 24 | Aug 26 | |
|---|---|---|---|---|
| 1 — weekly close | > ~$70K | $77,734.00 | $77,734.00 (Aug 17–23 still the last closed week) | **FIRED** |
| 2 — Coinbase Premium | positive | −0.0060% (Aug 23) | **−0.0157%** (Aug 25 close) | **NOT FIRED** |
| 3 — ETF 4-week net | > +$1.5B | +$2.32B | **+$3.03B** | **FIRED** |

**Leg 3 extended and is no longer near its bar at all.** `etf.d20` is **+$3.03B**, twice the
+$1.5B threshold, with the 5-day at +$2.08B. The 60-day roughly halved its deficit in two days,
−$2.31B → **−$1.30B**, and YTD −$2.91B → −$2.25B. The quarter is still negative; the month is
emphatically not.

**Leg 2 moved away, which is the finding.** Daily closes on the raw convention:

| | Aug 21 | Aug 22 | Aug 23 | Aug 24 | Aug 25 | Aug 26* |
|---|---|---|---|---|---|---|
| raw | −0.0159 | −0.0266 | **−0.0060** | −0.0141 | **−0.0157** | −0.0113 |
| USDT-adj | −0.0019 | +0.0034 | +0.0070 | +0.0109 | **−0.0077** | −0.0073 |

\* Aug 26 is an incomplete candle and does not count for anything; shown so the direction is not
read off one day.

Aug 23 was the closest to a flip in ~96 days and it has not been beaten since. Note **Aug 25 is
negative on *both* conventions** — only the second such day in this streak (Aug 21 was the
first). Two days ago the interesting fact about this leg was that the two conventions disagreed
by 1.3bp and the pinning decided the call; today they agree, in the direction of not firing.

**Method validated before use, as on Aug 24.** The same measurement reproduces every figure this
log has published: raw −0.0743 (Aug 17), −0.0681 (Aug 18), −0.0502 (Aug 19), −0.0182 (Aug 20),
−0.0060 (Aug 23); adjusted +0.0198, +0.0089, +0.0108, +0.0068, +0.0070 on the same days.

### A wording error found in the process: *divide* should be *multiply*

MAINTENANCE §2b and the Aug 24 entry both describe the USDT-adjusted premium as "the Binance leg
**divided** by Coinbase `USDT-USD`". Reproducing the table above shows that only **multiplying**
gives the published numbers — which is also the economically correct conversion, since a
`BTCUSDT` price times the USD value of a tether is a BTC price in dollars:

> Aug 23: 77,734.00 × 0.99987 = 77,723.90 USD; 77,729.36 ÷ 77,723.90 − 1 = **+0.0070%** ✓
> Dividing instead gives 77,744.10, and the premium reads **−0.0189%** — wrong sign.

Nothing material turns on it: raw governs, adjusted is context, and adjusted has never
adjudicated anything. But it is the same class of error as the +48% precedent corrected on Aug 24
— *a number, or here a formula, repeated across passes is not thereby verified* — and the arithmetic
was always being done correctly while the prose described something else. §2b is corrected
prospectively; the Aug 24 entry is left unedited as the dated record of what was written then.

### The checklist has not moved

`CORE` rescored through the same `RULE` object the calibration replays, on-chain values as of
**Aug 25** (the published date in `data.json`), at spot $78,399:

| Rule | Aug 24 | Today | |
|---|---|---|---|
| Puell | 0.9562 | 0.9454 | NOT YET |
| MVRV-Z | 0.8611 | 0.8757 | NOT YET |
| SOPR | 1.0076 | 1.0103 | NOT YET |
| Price ÷ 200W MA | +20.9% | +21.8% ($64,344) | NOT YET |
| Price ÷ Realized Price | 1.48 | 1.49 ($52,548) | NOT YET |
| NUPL | 0.3188 | 0.3302 | NOT YET |
| STH-MVRV | 1.13 | 1.13 (basis $69,205) | NOT YET |
| Drawdown | −38.5% | −37.9% | NOT YET |

**Expert 0%, equal 0%** — zero ACTIVE, zero PARTIAL of eight, a fifth consecutive day, against 95%
at the confirmed Nov 21, 2022 bottom. Six of the eight drifted *further* from their thresholds;
only Puell moved toward one, and it is still above its PARTIAL bar. Across all 15 rows: **expert
16%, equal 20%**, 1 ACTIVE (`etf`), 4 PARTIAL (`hash`, `lth`, `resv`, `fed`), **0 of 4 families lit
→ TOO EARLY**. The expert/equal gap is still 4 points, still the small-numbers artefact diagnosed
Aug 24; nothing was changed.

The macro composite was re-derived rather than assumed: M2 y/y 5.41% against 4.53% (3m) and 4.06%
(6m) — accelerating ✓; broad USD 118.06 vs a 119.63 200-day — below ✓; real 10-year 2.38% vs a
2.03% 200-day — **above ✗**. Two of three, PARTIAL, unchanged.

### The counter-scenario is held at 40%, and the reason is the marker

The bounce peak rose from **+37.5%** (Aug 21 high, $79,500) to **+40.6%** ($81,272.62 on Aug 25,
week ~7.9 off the low). Against the precedent envelope — +45.7% by week ~3.9 in 2018, +43.1% by
week ~8.3 in 2022 — we are now level with the week the 2022 rally topped and **2.5 points below
its magnitude**. That is the tightest this comparison has been, and the gap to the pre-registered
marker has closed from **8.2 points to 5.1** in two days.

**It still does not move the number, and that is the point.** The Aug 24 entry wrote the marker
down "prospectively, so it is not re-derived later at whatever level price happens to be." A
probability that ratchets up every time price makes a marginal new high *is* that re-derivation,
performed two days at a time. The marker is +45.7% (~$84.2K) and it has not been cleared. When it
is, the number goes most of the way to the market's; until then it is 40%.

Three further reasons not to move it this pass, none of which is the checklist:

1. **The market did not move either.** Polymarket, same-day snapshot Aug 26, Gamma API, open
   contracts only: ↓$60K **29.5%** (was 30%) and ↓$55K **22.5%** (was 21.5%), which interpolates at
   the $57,800 cycle low to ~26.4% — so the market prices the low already being in at **~74%**,
   the same ~74% as Aug 24 after moving ~12 points in the five days before that. Price printed a
   new rally high on Aug 25 and the read did not budge.
2. **Underneath that flat headline the deep rungs moved *against* the counter-scenario.**
   P(<$50K) went 11.5% → **16.5%** and P(<$45K) 8.5% → 9.5%. This report's $44–50K core zone is
   priced slightly *more* likely than it was two days ago. Upside: ↑$80,000 settled YES on Aug 24
   (so it leaves the card, like ↑$70K and ↑$75K before it); the nearest open rung ↑$85,000 is
   68.5%, ↑$90,000 **48.5%**, ↑$95,000 37.5%.
3. **The one leg of the trigger that measures institutional demand rather than price moved the
   wrong way.** Leg 1 is price and leg 3 is a flow confirmation that chases price — the Aug 21
   entry established both, before either fired. Leg 2 is the discriminating one, and it is
   further from firing than it was on Monday.

Symmetrically, the 0% checklist is again **not** counted as evidence for the base case, for the
reason recorded Aug 24: every one of those eight rules is a function of price or of a realized-cap
ratio that price moves, so a rally that argues for the counter-scenario also darkens the
checklist. Counting both would be counting one price move twice.

### Supporting reads

- **Funding** 7-day average **+0.0090%/8h** (~+9.9% annualised), from +0.0079% on Aug 24 — still
  pinned at or near the +0.0100% cap, and still on the wrong side of the row's −0.005% bar by
  nearly three times the threshold's magnitude.
- **Fear & Greed** 73 (Aug 24) → 74 (Aug 25) → **65** (Aug 26). Greed throughout; the pullback
  from the high is the only supporting read that moved toward the base case.
- **Puell** 0.9562 → **0.9454**, still above the 0.9 PARTIAL bar.
- **Aggressive-buy triggers** unchanged at **1 fired · 1 partial · 2 not fired**; the two halves
  moved in opposite directions (ETF extended, premium retreated) without changing the tally.

### Other falsifiers, cross-checked

**#1** (new ATH) — $126,296, far off. **#2** (above ~$90K for eight consecutive weeks with fewer
than three families lit) — high $81,273, not in play, and still the one to watch if the rally
extends, since families lit is 0 and Polymarket puts ↑$90K at 48.5%. **#3** (week 70 = Feb 2027) —
not due. **#4** (low below $30K) and **#5** (bottom confirmed on fewer than 8 of 15 signals) — not
in play.

### What was deliberately not changed

- **No threshold, no weight, no `BS_W`, no `CORE` membership, no ladder band, no probability.**
- **The premium convention.** Raw governs; the two conventions now agree anyway.
- **The trigger's design review** stays deferred, per Aug 21 and Aug 24. Two days after it missed
  and then moved away is no better a moment to re-specify it than the day it missed.
- **`sthmvrv`'s ≤0.80 threshold** stays under prospective review, unchanged.
- **Not a full research refresh.** The narrative `mac` rows, `lth`, `resv` and `hash` carry their
  Aug 19/24 snapshots; they are on a 2–4 week cadence and are not due. Refreshed here: `cbp`,
  `fund`, `puell`, the ETF and premium trigger cards, `trig_n`, the Polymarket card, `th_p`, the
  bear-rally calibration note in `ph_notes[2]` and the adjudication line in `fal[5]`.
  `hash` was **not** re-measured — its Aug 24 reading (30d 910.3 EH/s vs 60d 916.1, −0.63%) stands
  and the card says so.

### A sweep the Aug 24 pass should have run, and this one did

Two keys outside the ones being edited still carried the bounce peak as **+34% / +37.5% / $79,500
intraday Aug 21** presented as the *current* reading: `ph_notes[2].tip` (the bear-rally calibration
note, which the Aug 24 pass corrected for peak-to-peak form but left at the old level) and, less
seriously, a prose "48% above Realized Price" that is now 49%. `fal[5]` told the reader the trigger
stood where it did on Aug 24 while `th_p` said otherwise two paragraphs away. All three fixed.

Generalising the Aug 21 doc-sync finding and the Aug 24 +48% correction into something runnable:
**after editing the keys a pass is about, grep the file for the previous pass's headline numbers**
— here `+34%`, `37.5%`, `79,500`, `2.32B` — and check each hit is a *dated* statement rather than a
current one. Dated references ("peaked at +37.5% on Aug 21", "P(<$55K) was 37.5% on Aug 19") are
correct and must stay; the same digits presented as today's reading are the bug. The four searches
took a minute and found two real staleness bugs, one of them in the exact note the previous pass
had touched.

---

## 2026-08-24 — The adjudication: two legs fired, the third missed by 0.6 basis points

The scheduled check the Aug 21 entry deferred to. Run at **00:15 UTC Monday Aug 24**, the
window that entry pinned, against the measurement conventions it wrote down *before* the
answer was visible (MAINTENANCE §2b). BTC ~$77.7K, **−38.5%** from the ATH, week 46
post-ATH, week ~7.7 off the Jul 1 low of $57,800 and **+34.5%** above it.

**Result: 2 of 3 legs. Falsifier #6 does not fire. Nothing is deployed.** The probe (20%,
$52–57K) and core (45%, $44–50K) tranches remain unfilled, as before.

### The three legs, measured

| Leg | Bar | Reading | |
|---|---|---|---|
| 1 — weekly close | > ~$70K | **$77,734.00** (Aug 17–23 candle, $62,900 open, $79,500 high) | **FIRED**, by 11% |
| 2 — Coinbase Premium | positive | **−0.0060%** raw, daily close Aug 23 | **NOT FIRED** |
| 3 — ETF 4-week net | > +$1.5B | **+$2.32B** (`etf.d20`, through Aug 21) | **FIRED** |

Leg 1 is not a squeaker: the candle closed 11% above the bar, and the report's own
$70,000 level was tagged, cleared and held for five sessions.

Leg 3 is no longer marginal either, which is the change from Friday. On Aug 21 it read
**+$1.77B** with ~$1.12B of that two days old, and the entry recorded that a rolling
window barely over its bar can fall back under as large days roll off. It did the
opposite: **+$2.32B**, with the 5-day at +$1.92B. The 60-day is still **−$2.31B** and YTD
**−$2.91B**, so this is a sharp reversal inside a still-negative quarter, not a trend.

### Leg 2 is the whole adjudication, and it turned on the convention pinned Friday

Coinbase `BTC-USD` daily close Aug 23 **$77,729.36** against Binance `BTCUSDT` daily close
**$77,734.00**: **−0.0060%** on the raw convention. Six thousandths of one percent — $4.64
on a $77.7K coin.

On the **USDT-adjusted** convention (Binance leg divided by Coinbase `USDT-USD` close,
0.99987) the same day reads **+0.0070%** — *positive*. Reported as context, and it does
not adjudicate.

So the pinning did exactly the work it was written to do, and it is worth stating plainly
because this is the case it was written for. The Aug 21 entry said: *"Switching now, when
adjusted is the side closer to firing, would be that same retro-edit pointed the other
way."* Two days later the adjusted convention is the one that fires and the raw one is not,
and the gap between them is 1.3bp. Had the convention not been fixed in advance, 65% of the
ladder would have been deployed on a choice made while looking at the answer.

**Method validation.** The same measurement reproduces the figures this log has quoted all
along: −0.0681% (Aug 18) against the −0.068% published, −0.0502% (Aug 19) against −0.050%,
−0.0182% (Aug 20) against −0.018%. The streak, on daily closes:

| | Aug 17 | Aug 18 | Aug 19 | Aug 20 | Aug 21 | Aug 22 | Aug 23 |
|---|---|---|---|---|---|---|---|
| raw | −0.0743 | −0.0681 | −0.0502 | −0.0182 | −0.0159 | −0.0266 | **−0.0060** |
| USDT-adj | +0.0198 | +0.0089 | +0.0108 | +0.0068 | −0.0019 | +0.0034 | **+0.0070** |

~96 days negative on the raw convention. Note Aug 21 is negative on *both* — the two
conventions do not simply sit on opposite sides of zero, they cross each other.

### The checklist went to zero

Rescoring the 8-rule `CORE` subset through the same `RULE` object the calibration replays,
on-chain values as of **Aug 22** (the published date in `data.json`) at spot:

| Rule | Aug 21 | Today | |
|---|---|---|---|
| Puell | 0.8743 | **0.9562** | PARTIAL → NOT YET |
| MVRV-Z | 0.6907 | 0.8611 | NOT YET |
| SOPR | 1.0181 | 1.0076 | NOT YET |
| Price ÷ 200W MA | +20.9% | +20.9% ($64,219) | NOT YET |
| Price ÷ Realized Price | 1.50 | 1.48 ($52,415) | NOT YET |
| NUPL | 0.3314 | 0.3188 | NOT YET |
| STH-MVRV | 1.15 | 1.13 (basis $68,327) | NOT YET |
| Drawdown | −38.0% | −38.5% | NOT YET |

**Expert 5% → 0%, equal 6% → 0%.** Zero ACTIVE, zero PARTIAL, against 95% at the confirmed
Nov 21, 2022 bottom. Puell crossing 0.9 on Aug 22 took the last PARTIAL. The full daily
trace: 44% (Aug 13–16) → 36% (17–18) → 21% (19) → 5% (20–21) → **0% (22–24)**.

**This is not the first 0% and that was checked rather than assumed.** The same eight rules
printed 0% on Oct 7–9 and Oct 26–28, 2025. The honest statement is therefore the sharper
one: *the checklist reads exactly the same today, at $77.7K and −38.5% in week 46, as it did
at $114K and −10% in week 3.* Every rule is a function of price or of a realized-cap ratio
that price moves, so a 34% rally erases the whole signal. That is a property of the
instrument, and the reason the report publishes an ordinal stage rather than this number.

Across all 15 rows: **expert 16%, equal 20%**, 1 ACTIVE (`etf`), 4 PARTIAL (`hash`, `lth`,
`resv`, `fed`), **0 of 4 families lit → TOO EARLY**.

### A finding MAINTENANCE asks to investigate: expert and equal now differ by 4 points

§2b says the two scores "currently agree to within ~3 points" and that material divergence
"is a finding to investigate, not a number to pick between." At 16 vs 20 it is 4. Checked:
it is a small-numbers artefact, not a structural break. The mean weight is 6.67; the single
ACTIVE row (`etf`) carries 5, and three of the four PARTIALs carry 5, 3 and 6. Every row
that is lit at all is at or below average weight, so equal-weighting flatters by
construction. With one active signal out of fifteen there is no arrangement of weights that
would not produce a gap of this order. **Recorded, not acted on** — no weight changed.

### Supporting reads, all moving the same way

- **Fear & Greed 31 (Aug 17) → 73 (Aug 24)**, Greed. Seven days.
- **Funding pinned at the +0.0100%/8h cap** for six consecutive intervals; 7-day average
  +0.0079%/8h, ~+8.6% annualised. The `fund` row's bar is *−0.005%*; it is on the wrong side
  of zero by nearly three times the threshold's magnitude.
- **Hash ribbons re-measured** (BGeometrics, same source and method as Aug 18, which
  reproduces at 911.8/925.6): as of Aug 22, 30-day **910.3 EH/s** against 60-day **916.1**,
  gap **−0.63%**. Still no cross; row stays PARTIAL.
- **A correction:** the trigger card projected the ~Aug 22 retarget at **+0.45%**. It printed
  **−1.31%** on Aug 23 (125.807T from 127.480T, mempool.space). Hashrate fell over the epoch.
  This is the one supporting read that moved *toward* the base case, and it is small.

### Polymarket, refreshed — and the card has been measuring the wrong level

Gamma API, same-day snapshot Aug 24 (`what-price-will-bitcoin-hit-before-2027`, open
contracts only, per the sourcing procedure in MAINTENANCE §2):

| | Aug 19 | Aug 24 |
|---|---|---|
| P(dip < $55K) | 37.5% | **21.5%** |
| P(dip < $50K) | 25% | **11.5%** |
| P(dip < $45K) | 17.5% | **8.5%** |
| P(dip < $40K) | 12.5% | **6.5%** |
| P(dip < $60K), re-listed | ~53% | **30%** |
| P(reach $80K) | 54% | **89.5%** |
| P(reach $85K) | 38% | **69.5%** |
| P(reach $90K) | 24% | **49%** |

`↑ $75,000` settled YES on Aug 21, so it leaves the card the way `↑ $70,000` did on Aug 19;
the nearest still-open upside rung is now `↑ $80,000`.

**Methodology fix.** The card and `th_p` have been quoting the market's no-new-low read as
`1 − P(<$55K)`, which today would be 78.5%. That measures the wrong level: the cycle low is
**$57,800**, so a new low needs the price below $57.8K, not below $55K. The two rungs that
bracket it are ↓$60K at 30% and ↓$55K at 21.5%; interpolating to $57.8K gives **~26%**, so
the market prices "the low is already in" at **~74%**, not 78.5%. The old figure overstated
the market by ~4 points in the direction of the counter-scenario. Corrected on the card.

### The counter-scenario moves 30% → 40%

The legs govern capital and they did not complete. The probability tracks evidence and it
has to move, on the Aug 19 precedent — that pass moved 25% → 30% with *zero* legs fired.

What is new since:

1. **Two of the three pre-registered legs are fired**, and neither marginally. The weekly
   close cleared its bar by 11%; the flow leg went from $1.77B (barely over, two days of it)
   to $2.32B (no longer one roll-off from failing). This report wrote those legs down as its
   own definition of what would confirm the counter-scenario. Two thirds of that definition
   is now satisfied.
2. **The market moved ~12 points** on the same evidence, from ~62% to ~74% on the corrected
   measure above.
3. **The `resv`/`lth` supply story has not recovered** to argue against it, and the Fed is
   still not the source of the liquidity impulse — both noted Aug 19, both unchanged.

What holds it at 40% rather than at the market's 74% is one thing, and it is measured
rather than argued, and it is measured **peak-to-peak**, which is the only apples-to-apples
form: **this bounce peaked at +37.5% on Aug 21 (week ~7.3), against +45.7% by week ~3.9
($5,827 on Jun 28 → $8,492 on Jul 25, 2018) and +43.1% by week ~8.3 ($17,622 on Jun 18 →
$25,211 on Aug 15, 2022)** — the two bear rallies that preceded lower lows. We are inside
that envelope and at almost exactly the point on the clock where the 2022 rally topped. The
envelope has not broken — but note the peak-to-peak comparison is *tighter* than the
spot-to-peak form used on Aug 21: +37.5% against +43.1% is much closer than +34% against
+43% made it look.

Two things deliberately **not** counted in the derivation:

- **The 0% checklist is not evidence for the base case here.** It is a mechanical
  consequence of the same rally, as the section above shows. Reading it as independent
  confirmation would be counting one price move twice, in opposite directions.
- **The trigger's own weakness is not counted against the counter-scenario either.** The
  Aug 21 entry established that leg 1 is price (a bear rally is a price move) and leg 3 is a
  lagging confirmation untestable against 2018/2022 because spot ETFs did not exist. That
  argument was recorded *before* the legs fired and it still stands — but it is a reason not
  to treat 2-of-3 as decisive, which is why the number is 40% and not 60%, rather than a
  reason to ignore the legs.

**The gap between 40% and the market's ~74% is now the thing to watch.** Its entire content
is the precedent envelope. If this bounce clears **+45.7%** — roughly **$84.2K** — without a
lower low, that argument is spent and the probability should go most of the way to the
market's.
Written down now, prospectively, so it is not re-derived later at whatever level price
happens to be.

### What was deliberately not changed

- **The trigger's design.** The Aug 21 entry recorded that falsifier #6 is a weak
  discriminator and that a later pass should revisit its *design* prospectively. The pass in
  which it missed by 0.6bp is the maximally reactive moment to do that, in either direction.
  Deferring again is the discipline, not an oversight.
- **The premium convention.** Raw governs. Adjusted is context. See above.
- **No threshold, no weight, no `BS_W`, no `CORE` membership, no ladder band.**
- **`sthmvrv`'s ≤0.80 threshold** stays under prospective review, unchanged, per §2b.
- **Not a full research refresh.** The narrative `mac` rows and the `lth`/`resv` readings
  carry their Aug 19 snapshot; they are on a 2–4 week cadence and are not due. Refreshed here
  only: the four trigger cards, `cbp`, `hash`, the Polymarket card and `th_p`.

### A rendering bug found while verifying this entry

`th_p` needed to state the drawdown twice — once in the opening sentence and again in the
sentence about the checklist reading the same now as it did at $114K. The second one
rendered as a literal **`{1}`** on the live page. Cause: `tf()` substituted placeholders
with `String.replace` and a *string* pattern, which replaces only the first match, so any
key reusing a placeholder silently printed the raw token. No existing key had ever reused
one, so the bug had never fired.

Fixed at the helper rather than by rewording, because rewording would have left the trap
for the next pass. `tf()` now uses `split`/`join`, which also removes a second latent
problem: `replace()` gives `$&`, `` $` `` and `$'` special meaning **in the replacement
value**, and several of the values passed here are prices like `$77,448`. Verified by
rendering the page headless and confirming zero `{n}` tokens survive anywhere outside the
inline script source.

### Correction, same day: the +48% precedent figure is not reproducible

The derivation above was first written against **+48% at week ~4½** for the 2018 bear rally,
the figure this log and `index.html` have carried since before this pass. It was checked
against the sources rather than inherited, because it had just been promoted from background
colour into a **pre-registered prospective marker** ("if the bounce clears +48% (~$85.5K)…"),
and a marker measured wrong is worse than no marker.

Measured interim-low to rally-high, on one consistent index at a time:

| | Binance `BTCUSDT` | Coinbase `BTC-USD` |
|---|---|---|
| 2018 | $5,827 (Jun 28) → $8,492 (Jul 25) = **+45.7%**, 3.9 wk | $5,777 (Jun 24) → $8,488 (Jul 24) = **+46.9%**, 4.3 wk |
| 2022 | $17,622 (Jun 18) → $25,211 (Aug 15) = **+43.1%**, 8.3 wk | $17,567 (Jun 18) → $25,215 (Aug 15) = **+43.5%**, 8.3 wk |

**No single index produces +48%.** The origin is visible in the report's own wording: the
"precedent is exact" passage read *"the Jun 2018 flush to $5,750 rallied 48% to $8,492"*.
$8,492 is Binance's high, but $5,750 is neither venue's low. A low from one source divided
into a high from another gives +47.7%, rounded to 48%. 2022 was never wrong — all four of its
figures reproduce on both venues.

Two things changed as a result, and both cut **against** the report's own base case, which is
the test of whether a correction is motivated:

1. **The marker drops to +45.7% (~$84.2K)** from +48% (~$85.5K). The level at which the base
   case's last argument is declared spent is now **$1.3K closer**, not further away.
2. **The comparison is now peak-to-peak.** Setting cycle 4's *current* price against the
   precedents' *peaks* flattered the base case: +34% against +43% reads like room left, while
   +37.5% (the Aug 21 high) against +43.1% is most of the way there. Corrected in `th_p` and
   in the bear-rally calibration note, both of which carried the spot-to-peak form.

Older entries keep +48% on the record, unedited — they are the dated statement of what was
concluded then. `index.html`, `MAINTENANCE.md` and this entry carry the measured figures.
Process note, generalising the Aug 21 doc-sync finding: **a number repeated across passes is
not thereby verified.** This one survived several passes as prose and was only checked when it
was asked to carry weight.

### Other falsifiers, cross-checked

Checked so this pass does not adjudicate one condition while another quietly fires.
**#1** (new ATH) — $126,296, far off. **#2** (above ~$90K for eight consecutive weeks with
fewer than three families lit) — price $77.7K, high $79,500; not in play, and it is the one
to watch if the rally extends, since families lit is 0. **#3** (week 70 = Feb 2027) — not
due. **#4** (low below $30K) and **#5** (bottom confirmed with fewer than 8 of 15 signals)
— not in play. Aggressive-buy triggers: **ETF flows moved NOT FIRED → FIRED** at +$2.32B,
so that tally goes from 0 fired · 1 partial · 3 not fired to **1 fired · 1 partial · 2 not
fired** — the first of the four ever to fire.

---

## 2026-08-21 — The first leg of the deploy trigger fired, and the checklist went almost fully dark

Unscheduled pass, prompted by the size of the move. BTC ran to **$79,500** intraday and
sits ~$77.5K, **−38.6%** from the ATH and **+34%** above the Jul 1 low of $57,800. Week
~46 post-ATH; week ~7.3 off the flush. Two days ago this file recorded +21% and −45%.

Almost all of this entry is about keeping two questions apart: *is the bottom thesis in
trouble* (the checklist answers that, and it says less than ever) and *has the
pre-registered escape hatch fired* (falsifier #6 answers that, and one leg has).

### The checklist did not just fail to improve — it collapsed

Rescoring the 8-rule `CORE` subset with the Aug 20 on-chain values at spot, using the
same `RULE` object the calibration replays:

| Rule | Aug 19–20 | Today | |
|---|---|---|---|
| MVRV-Z | 0.4146 | **0.5638** | PARTIAL → NOT YET |
| SOPR | 1.0012 | **1.0125** | PARTIAL → NOT YET |
| Price vs 200W MA | +8.1% | **+20.9%** | PARTIAL → NOT YET |
| Price ÷ Realized Price | 1.33 | 1.48 | NOT YET |
| NUPL | 0.245 | 0.285 | NOT YET |
| STH-MVRV (spot ÷ cost basis) | 1.03 | 1.15 | NOT YET |
| Drawdown | −45% | −38.6% | NOT YET |
| Puell | 0.676 | 0.754 | PARTIAL (the only one left) |

**Expert readiness 21% → 5%, equal 25% → 6%**, against 95% at the confirmed Nov 21, 2022
bottom. One PARTIAL out of eight. Supporting reads move the same way: Fear & Greed
**29 → 72 (Greed)** in eight days, weekly RSI 38.8 → 56.5, Mayer 1.124 (200D MA
$69,009), perp funding back positive at +0.006%/8h (~+6.5% annualised).

This is not a contradiction with the section below and it is worth saying why plainly:
the checklist measures *proximity to a capitulation bottom*, falsifier #6 measures *the
counter-scenario*. In a world where the Jul 1 low was the bottom, these two are supposed
to move in opposite directions. They just did, hard. `BS_SPEED` exists because that is
normally a fast-vs-slow artefact; this time it is not — the slow valuation rows moved
too, and they moved *away*.

### The three legs: one fired, one pending, one not

| Leg | Bar | Reading |
|---|---|---|
| 1 — weekly close | > ~$70K | **pending.** The Aug 17–23 candle is at ~$77.5K against a $62,900 open; it needs ~−10% in two days to fail. Closes 00:00 UTC Mon Aug 24 |
| 2 — Coinbase Premium | positive | **not fired.** Daily closes: −0.068% (Aug 18), −0.050% (Aug 19), **−0.018% (Aug 20)**. Intraday Aug 21 raw −0.038%…−0.048%, USDT-adjusted −0.011%…−0.022% — **negative on both conventions** |
| 3 — ETF 4-week net | > +$1.5B | **fired: +$1.77B.** +$517M Aug 19 and **+$606M Aug 20**, the two largest days in ~3.5 months; 5d alone +$1.55B. 60d still −$3.35B |

Leg 3 is the one that matters and it deserves separating from the price. The Aug 20
entry set up the 2018/2022 bear-rally analogy as the reason not to react to +21%. Those
rallies are the reason the trigger requires *institutional* confirmation and not just
price — and this is the first time the flow leg has actually cleared its bar. That is a
genuine divergence from the analogy, not another restatement of it.

**Nothing is deployed.** Leg 2 is negative on both conventions and leg 1 cannot resolve
before Monday, so the question of which premium convention governs is not even
load-bearing today. +34% at week ~7.3 remains inside the precedent envelope (+48% at
week ~4½ in 2018, +43% at week ~8 in 2022, both followed by lower lows 5–6 months on).

### Recorded before the adjudication: the trigger is a weak discriminator

This is the part that has to be written now rather than after Monday, following the
Aug 19 precedent of recording the Fed-trigger gap instead of patching it mid-move.
Falsifier #6 was designed to tell "the bottom is already in" apart from "this is a bear
rally". Examined leg by leg, it is not well built for that:

- **Leg 1 is price.** A bear rally is a price move. It cannot discriminate by construction.
- **Leg 3 is a lagging confirmation.** The report's own ETF tooltip calls the row a
  confirmation rather than a leading signal, one that mostly chases price — and it is
  **untested against the precedent**, because spot ETFs did not exist in 2018 or 2022.
  There is no way to check what this leg would have printed at the +48%/+43% rally highs.
  It is also *rolling*, not latched: +$1.77B is barely over the bar and ~$1.12B of it
  arrived in two days, so it can fall back under as those roll off.
- **Leg 2 is the only genuinely independent one**, and the Aug 19 pass established that
  it is measured within noise of a documented stablecoin artifact.

So two of three legs are things a bear rally does, and the third is the one sitting in
the noise. **The trigger is not being changed** — it was tightened once already, on
Aug 6, and re-specifying it in the pass where it is about to adjudicate is exactly what
the no-retro-edit rule forbids, in either direction. What is recorded is that if it
fires, it fires on evidence weaker than its own framing implies, and a later pass should
revisit its *design* prospectively rather than its thresholds reactively.

### Leg-2 measurement pinned prospectively, while the outcome is unknown

The scheduled Monday check compared instantaneous tickers. The gap oscillates ±5bp
intraday and 00:15 UTC Monday is the thinnest liquidity of the week, so an instantaneous
reading adjudicates 65% of the ladder on a coin flip. Fixed by writing the procedure
down **before** anyone can see the answer (MAINTENANCE §2b): **daily-close figure, raw
convention**, USDT-adjusted reported as context only.

This is adjudication procedure, not a spec change: daily closes reproduce the figures the
log has always quoted (−0.108% on Aug 12, and −0.018% for Aug 20 against the −0.016%
published that day). Keeping the raw convention is likewise not merely discipline — the
Aug 19 pass adjudicated **this exact configuration**, adjusted positive and raw negative,
and left the row NOT YET on the standard convention. Switching now, when adjusted is the
side closer to firing, would be that same retro-edit pointed the other way.

### A doc-sync bug: the repo held two live specs for falsifier #6

`MAINTENANCE.md` §3 still carried the **pre-Aug-6 draft** of the trigger — "price
reclaims Realized Price and the 200-week MA, holds 30 days, 4-week ETF flows positive" —
15 days after the Aug 6 entry retired that draft as near-vacuous and `index.html`
replaced it. The file that instructs "falsifiers must be honoured, not reinterpreted"
was the one holding the retired wording. Restated to the current spec, with a note; this
is a restatement, not a re-derivation, and the direction is fixed and dated.

**The retired wording does not read fired today**, which was checked rather than assumed:
it requires a 30-day hold above the 200-week MA, and price closed **below** the 200W MA
on six consecutive days, Aug 11–16 (low close $62,900 on Aug 16 against a $63,955 line),
five days ago. The bug is real; the alarm is not. Process note for next time: when a
falsifier is re-specified, grep the whole repo for the old wording in the same pass.

### The probability moves Monday either way

Deferring `th_p` to the scheduled check is right; treating "trigger not fired" as
"evidence unchanged" would not be. Two of three pre-registered legs at or near their
bars, price 10%+ above the $70K level, and Polymarket's no-new-low side around 65% is
this report's own definition of counter-scenario evidence, and the Aug 19 pass moved the
number 25% → 30% with *no* leg fired at all. The legs govern capital; the probability
tracks evidence. **Nothing is moved today** — no threshold, no weight, and not the 30% —
because the point of deferring to a scheduled adjudication is not to pre-empt it.

Also noted: the trigger has no expiry. Leg 1 re-resolves every Monday. Monday is when
this configuration is adjudicated, not the trigger's last chance.

### Data-source notes

- **The ETF row lags the leg it adjudicates.** The committed `data.json` read
  `etf.d20 = +0.94` (through Aug 19) while the live SoSoValue series was already at
  **+$1.77B** (through Aug 20) — i.e. the published arbiter showed leg 3 *under* its bar
  after it had cleared it. The 06:00 UTC Action runs before SoSoValue publishes the prior
  US session. Not a failure and not flagged stale, because the fetch succeeds; it is a
  one-day phase offset that happens to land on the one row a pre-registered trigger reads.
  Refreshed by hand this pass. Check `etf.d` before reading a sub-bar `d20` as real.
- **`stale: ["onchain"]` was self-inflicted.** Five of eight bitcoin-data.com series
  returned HTTP 429 on the manual re-run: this pass had already spent the anonymous
  10-req/hour budget pulling the same endpoints directly to verify them. The merge kept
  the correct Aug 20 values, so the flag was conservative rather than wrong; a retry once
  the rolling window reset cleared it, and that second run also extended all eight series
  in `history.json` (1461d → 1462–1463d) rather than the three the throttled run reached.
  Setting `BGEOMETRICS_TOKEN` locally is the fix if a pass needs both hand-verification and
  a run in the same hour.

### Second opinion

The pass was reviewed by a second model given the same data and the opposite brief
(disagree where warranted). It confirmed the `CORE` rescore to 5%/6% by hand, measured
the premium independently (raw −0.048%, adjusted −0.022% via a different USDT venue —
negative both ways), and produced three of the corrections above: that leg 3 is rolling
rather than latched, that leg-2 measurement needed pinning before the outcome was
visible, and that the probability must move on evidence regardless of what the trigger
does. It found the `MAINTENANCE.md` doc-sync bug. Its one claim that did not survive
checking was that the retired wording would read fired today — the 30-day hold fails, as
above. Recorded because a review that changed four things in the entry is part of how the
entry got its numbers.

---

## 2026-08-19 — The week the counter-scenario got its best evidence, and the checklist did not move

Scheduled refresh (the cadence said late Aug). It landed on the most eventful day of
the drawdown so far, so most of this entry is about telling a large price move apart
from a change in the evidence. Live state read from the rendered page: BTC $69.3K,
**−45%**, week 45, stage **Too early — 0 of 4 families lit**, 0 of 15 active, 9 partial,
expert 27% · equal 30%. On Aug 12 the same page read −50%, 1 of 15 active,
expert 41% · equal 40%.

**What happened on Aug 19.** The US Treasury announced it will at least **double its
long-end liquidity-support buybacks, from $2B to ≥$4B per operation** in the 10–20y and
20–30y sectors, effective Sep 9 and running through Nov 4. The 30-year fell 9bp to
5.196%, the dollar weakened, and BTC ran from an intraday $64,112 to **$70,022** — a
+9.2% day, ~$1.44B of short liquidations, and the **first daily close above the 200-day
MA since Dec 4, 2025** — 258 days below it, Mayer 1.004, measured from Binance closes. Two smaller tailwinds landed the same day: the SEC proposed
*Regulation Crypto Assets* (offering exemptions plus a token safe harbour), and the 50%
Section 338 tariff on Canadian goods was **paused three days at its deadline** pending a
USMCA deal.

Worth being precise about the causal chain, because the report had this scenario
half-written already. The Aug 12 pass noted that reverse repo is drained so refunding
lands directly on reserves, and recorded that the 3y and 10y legs cleared without
stress. The **30y leg did not**: on Aug 13 it cleared at 5.216%, the highest yield the
US has paid on 30-year debt since 2001, with a 2.39 bid-to-cover against a 2.43 average,
a 0.4bp tail, and dealers taking 11.6% versus a 10.6% norm. A long-end selloff followed.
The buyback expansion is the policy response to that. So the liquidity turn this report
has been waiting for did begin — from **debt management rather than monetary policy**,
which is why the `netliq` macro row moves from headwind to *mixed* while the Fed row
stays a headwind. It is a duration swap, not reserve creation; it is also a deliberate
intervention landing inside the projected bottom window.

**The counter-scenario is raised 25% → 30%, and the derivation matters more than the
number.** Three arguments for a larger increase, and one against that caps it:

1. *The market's own counter-read resolved in its favour.* The Aug 12 pass quoted
   Polymarket pricing a $70K retag at 68%. That contract **settled YES on Aug 19** when
   BTC tagged exactly $70,000. This is the first time this report has recorded a
   prediction-market disagreement and then watched it resolve, and it resolved against
   the report.
2. *The market moved hard.* Same-day Gamma snapshot, Aug 19, $54.5M event volume:
   P(<$55K) **57% → 37.5%**, P(<$50K) 36% → 25%, P(<$45K) 22.5% → 17.5%, P(<$40K)
   15% → 12.5%. The no-new-low side is now ~62.5% against this report's 30%. The
   re-listed sub-$60K contract prices a *return* below $60K at ~53% — the cleanest
   statement of the disagreement: the market thinks a revisit is a coin flip and a new
   low is not.
3. *The supply-floor damage stopped — but only stopped.* Pulling the LTH series
   directly (see below) shows the Coldcard-migration drawdown ended on Aug 11 and supply
   has risen every week since. It also shows the recovery is small: +40,279 BTC (+0.24%)
   against a −249,798 BTC (−1.48%) fall, still **1.24% below the Jul 24 record**. This
   argument was drafted as "fully reversed" on the strength of one data point matching a
   figure the Aug 12 pass had quoted from news reports; the series says otherwise, and
   the leg is weaker than it first looked.
4. *Against all three — the measured size of the bounce.* This is +21% off the $57,800
   low. The two precedent bear rallies inside a capitulation phase ran **+48%**
   (Jun→Jul 2018, $5,750 → $8,492) and **+43%** (Jun→Aug 2022, $17,622 → $25,211), and
   both were followed by lower lows 5–6 months later. At +21% both prior cycles were not
   even halfway through their relief rally. A price move of this size is inside the
   distribution of what a bear rally does; it is not evidence about the bottom.

Net: +5 points, not +20. The number moved because the *evidence* moved (a resolved
contract, a reversed supply series, a liquidity intervention), and was held down by the
one measurement that directly addresses the question being asked.

**The checklist did not move, and that is the finding.** A +9% day, a $70,000 tag, a
Treasury liquidity intervention, a tariff pause and a regulatory-clarity proposal
produced: zero triggers fired (third consecutive pass at 0 fired · 1 partial · 3 not
fired), zero families lit, and a readiness reading that went *down*. Valuation is why —
price at 33% above Realized Price, NUPL 0.19, MVRV-Z 0.41, against −0.28 and −0.32 at
the confirmed 2022 bottom. Everything that improved was fast; nothing slow moved.

**Short-term-holder MVRV crossed above 1.00 — PARTIAL → NOT YET.** 0.84 (Jun 30) → 0.96
(Aug 18) → 1.03 (Aug 19), against an STH cost basis of $67,244. The cohort that
actually capitulates is back in profit. This is the single clearest statement available
that no flush is underway, and it is worth separating from the shallow-bottom argument:
it says the bottom is not happening *now*, not that it already happened.

### Data-source work: four manual rows examined, one converted

The user asked whether indicators should be added or removed. The answer is neither: no
row was added or removed, and the useful finding was that **rows already in the
checklist could stop being hand-quoted**. The BGeometrics OpenAPI spec
(`https://api.bitcoin-data.com/v3/api-docs`, 688 paths) was read for the first time.

| Row | Endpoint | Verdict |
|---|---|---|
| `sthmvrv` | `sth-mvrv` + `realized-price-sth` | **Adopted — now LIVE**, and added to `CORE` |
| `hash` | `hashribbons` (free; `{sma_30, sma_60, state}`) | Deferred — numbers quoted, not scored. See below |
| `lth` | `long-term-hodler-supply-btc` | Used to settle this pass's reading and correct two published figures; left manual |
| `resv` | `exchange-reserve-btc` | **Impossible — HTTP 403, subscription only** |

- **`sthmvrv` went live and joined the calibration.** The series carries the full
  1,461-day free window, which reaches back past the Nov 2022 bottom, so it satisfies
  both `CORE` membership tests: clean daily history in *both* eras, and a threshold
  fixed **before** the series was in hand (≤0.80 ACTIVE / <1.00 PARTIAL, specified
  Jul 24, 2026 when the row was added). The order of operations was deliberate:
  membership was decided on those grounds and the historical reading was looked at
  afterwards, because conditioning inclusion on what a signal does to the 2022 figure is
  precisely how a calibration turns into a fit. The calibration subset is therefore
  **8 rules, not 7**, and the published pair is now 95% at the Nov 2022 bottom
  against 21% today — *not* 100%, for the reason below. The live row is built as spot ÷ published cohort cost basis,
  the same construction as the Realized Price row, so it reads against spot rather than
  lagging a day on the published ratio.
- **`hashribbons` deliberately not scored yet.** It is free and it works, and it
  independently confirms the hand-computed figures (BGeometrics Aug 18: sma30 911.8 EH/s,
  sma60 925.6 EH/s, state "Down"; blockchain.info over the same window: 912.2 / 918.5).
  But the classic signal is *stateful* — a cross **after** a capitulation — and a naive
  `sma_30 > sma_60` rule reads ACTIVE through any ordinary bull market. Before wiring it
  into `RULE`, its state field has to be checked against Jan 2026 (the known misfire,
  followed by a further 20%+ decline) and Nov 2022. Recorded in MAINTENANCE §2b.
- **`resv` stays manual on missing data, not on a reading.** The reserve endpoint is now
  paywalled. `exchange-supply-ratio` is free (14.04% of circulating supply, Aug 18) but
  measures something adjacent, and substituting it would be a spec change dressed as a
  data upgrade. The row says the data is missing instead.
- **Rejected, again:** adding any new row. Nothing in this pass's evidence is
  un-represented. The Treasury buyback is the closest call — it is a genuine liquidity
  mechanism the macro composite does not test — but macro is deliberately one composite
  row, and a second macro row would re-inflate exactly the collinear factor the families
  exist to collapse. It is recorded in the `netliq` narrative and in the Fed-trigger card
  instead.

### The calibration's first act was to fail one of the checklist's own thresholds

This is the most consequential thing in this pass, and it is a correction to a claim the
report has been making since Jul 24, 2026.

The `sthmvrv` row said prior cycle bottoms printed "well below 0.80". That was asserted
without the series, because the series was not available. With it in hand:

| Date | STH-MVRV | What it was |
|---|---|---|
| 2022-11-14 | **0.833** | trough of the window around the bottom |
| **2022-11-21** | **0.84** | the confirmed cycle-3 bottom |
| 2022-08-25 | **0.831** | the *bear-rally high*, $21,559 — **lower than the bottom** |
| 2026-02-05 | **0.70** | mid-decline, five months before the Jul 1 low |
| 2026-08-19 | 1.03 | today |

Three things follow. **First, the stated premise is false:** 0.80 was never reached at
the one confirmed bottom inside the free window, so the rule reads PARTIAL there and the
8-rule calibration publishes **95%**, not 100%. **Second, the threshold has already
misfired this cycle** — the series sat at or below 0.80 for **32 consecutive days** in
Feb–Mar 2026 (low 0.70 on Feb 5), plus shorter dips in Nov 2025 and Mar 2026, none of
which marked anything; the real low came in July. **Third, and most damning for a
level-based reading:** the summer-2022 bear-rally high printed *lower* than the bottom
itself. Sub-0.80 evidently marks "recent buyers are deeply underwater", which is a
mid-decline condition, not a bottom.

**The threshold is left at ≤0.80 anyway.** Re-specifying it in the same pass that found
it inconvenient is exactly what the no-retro-edit rule exists to prevent, and the
direction of the convenience is not the point — loosening it to ≤0.85 would restore the
100% headline, which is precisely why it is not being done now. A revision goes in
prospectively, with its derivation, in a later pass. What is fixed immediately is the
false *justification*, in the row's tooltip and in `cal_sum`.

Note this is *not* the same situation as the Aug 6 MVRV-Z fix. There, a threshold had
never once been evaluated against the series it was written for, so specifying it was
the only way to make the row mean anything. Here the threshold has been evaluated
against the right series all along — it was only the historical *precedent cited for it*
that was unverified. That is a claim to correct, not a threshold to re-derive.

The wider reading is that this strengthens falsifier #5 rather than weakening the
report: a checklist whose thresholds were calibrated on −78%-and-deeper capitulations now
has one measured instance of a threshold that the last confirmed bottom did not satisfy.

### Two measurement findings

**The Coinbase Premium streak is mostly a stablecoin artifact.** Measured directly from
public APIs rather than taken from news: the raw gap (Coinbase BTC-USD minus Binance
BTC-USDT, the standard convention) has run −0.08% to −0.11% for weeks and is now
**−0.016%** (Aug 20), from −0.108% on Aug 12. But USDT itself trades at 0.9990–0.9994,
and **normalising for that discount puts the premium at ~0.00%**, printing slightly
positive on Aug 19–20. So the "record 93-day negative streak" is largely the USDT basis,
not an absent US bid. The row's status is left at NOT YET on the standard convention —
the threshold is not retro-edited because a better measurement flatters it — but the
caveat is now in the row text, and it materially weakens how much the streak should be
read as evidence about US demand.

**The thesis paragraph's calibration figures were stale within a week.** The Aug 12 text
hardcoded "read 100% at the 2022 bottom … 43% today" while the live section rendered
**24%** by Aug 19 — the drawdown and 200W-MA rules flipped off as price rallied. That is
a bug class, not a typo: any figure typed into prose that is also computed on the same
page will drift. Both figures are now interpolated into `th_p` via `calibNums()`, as is
the premium over Realized Price (which read a hardcoded "21%" against a live 33%).

### A dated failure found while checking the interpolation fix

Fixing the stale-figure bug surfaced a worse one it would have masked. The free
bitcoin-data.com window is a **rolling** 1,461 days: every daily run returns a series
whose first date is one day later than yesterday's, and `build_data.py` replaced each
stored series wholesale. So `history.json` was losing its left edge every day, silently.

That has a date on it. The Nov 21, 2022 bottom — the calibration's only anchor, and the
source of the "95% at the confirmed bottom" figure now quoted in the thesis paragraph,
`cal_sum`, the README and the share card — **leaves the free window on Nov 20, 2026**,
92 days from this pass and *inside* the projected Sep–Nov bottom window. On that day
`coreOnDate('2022-11-21')` would have returned null, `calibNums()` with it, and the
thesis paragraph would have rendered em-dashes where its centrepiece numbers go, while
the cycle-3 trace eroded from the left. Interpolating those figures had converted them
from stale-but-present into computed-but-vanishing.

Fixed at the source rather than noted: `extend_series()` unions the stored series with
the fresh one and keeps the older head permanently. Fresh values win on overlap (the
provider does restate), the output is forced contiguous because `coreAt()` indexes by
day offset, and genuinely disjoint ranges keep the fresh series alone rather than
emitting a plausible-looking but misaligned array. Six merge cases were tested directly,
including idempotency and the disjoint refusal.

The consequence worth writing down: **`history.json` is now a data asset, not a
derivable artefact.** Its pre-Aug-2022 head cannot be re-fetched at any price once the
window slides past it, so it must never be regenerated from scratch or "cleaned".

### Also on the record

- **The Fed trigger does not test what actually moved.** "Fed pivot + dollar rolling
  over" was written for monetary policy; the Aug 19 liquidity impulse came from the
  Treasury. The trigger is **left exactly as specified** and the gap is recorded here
  rather than patched mid-move. If a future pass wants to broaden it, that is a
  prospective spec change with an entry in the changelog.
- **Strategy paused.** The Aug 17 8-K reports *no* BTC bought or sold Aug 10–16 — the
  first such week since the selling began — holdings flat at 840,447 BTC (avg $75,385),
  USD reserve up to $4.80B, and $333.7M of Class A stock sold in the week of which
  **$132.2M went to buying STRC back**. Flow pressure eased; the equity signal worsened
  (basic mNAV ~0.66× from ~0.68×). One paused week is not a policy change — the dividend
  run-rate does not pause — but it is the first evidence the sales are discretionary
  rather than forced, which weakens the leading second-catalyst candidate.
- **Fed pricing kept deflating:** Sep hike odds ~38% → ~32%, hold ~68%. Still
  hold-not-cut with no easing priced. Recession odds 9% → 8% (Polymarket, Aug 19).
- **Follow-up 2 (Aug 20, midday) — the confirmation trigger began converging for
  real.** Price extended to $72,490 intraday (first $72K since early June, −43% from
  ATH, the bounce now +24% off $57.8K) and the three pre-registered legs moved from
  "not close" to "converging": **(1)** the in-progress weekly candle sits at ~$71.8K —
  it would take a −2.5% drop by Sunday for the weekly close *not* to print above $70K;
  **(2)** the Coinbase premium oscillates at −0.02%…−0.07% raw, positive USDT-adjusted —
  the laggard leg; **(3)** spot ETFs took in **+$517M on Aug 19, the largest daily
  inflow in ~3.5 months**, with Aug 20 running stronger (~$700M reported intraday) — the
  4-week net goes from $0.49B toward ~$1.0–1.7B, so the $1.5B bar can be met within
  days. Polymarket followed: P(tags $75K) 70% → 83.5%, P($80K) → 60.5%, P(<$55K)
  37.5% → 35.5% (no-new-low ~64.5%). The market narrative for the move is "stealth QE".
  **One calendar observation recorded before Sunday resolves it:** this is week ~7 off
  the Jul 1 flush low at +24%; the 2018 bear rally topped at +48% in week ~4½ and the
  2022 one at +43% in week ~8 — so the current move sits, by both price and calendar,
  *inside* the envelope where both precedent rallies peaked and reversed. That is
  precisely why nothing is deployed on price action alone: the three-leg trigger exists
  to separate this from 2018/2022, where institutional premium and flows did **not**
  confirm the rally tops. Decision: no threshold, weight or probability touched today —
  the Sunday 00:15 UTC check (scheduled, with e-mail) adjudicates; only the two ETF
  narrative tails in the UI were refreshed, since the "$0.49B, barely a third of the
  bar" framing was overtaken by the $517M print.
- **Follow-up (Aug 20), on what else the rally day held.** Three more same-day items
  were checked for whether they change the read. The **Jul 28–29 FOMC minutes** (2pm ET
  Aug 19) were *hawkish* — participants beyond the three dissenters said tightening
  "would likely be necessary" if inflation does not decline — and the market rallied
  through them, which supports the positioning/Treasury reading of the day over any
  monetary one. **Trump hosted crypto leaders at the White House** and pushed the
  Clarity Act — same regulatory-clarity cluster as the SEC proposal, added to that row.
  **Whale accumulation (~$2.9B / ~43K BTC over 60 days)** made headlines but is not
  new — it is the same 1K+ BTC cohort the report has tracked at ~3.06M BTC since July.
  Nothing in the three constitutes bottom *confirmation* under the pre-registered
  criteria; the F&G flip 46 → 62 in a day and an 82 hourly RSI are bear-rally
  signatures, not capitulation ones. Also added to the events row: **Jackson Hole
  Aug 27–29, Warsh's first keynote as chair Aug 28**, same day as the BLS revision.
- **Hash ribbons are converging fast:** the 30d/60d gap closed from −2.0% (Aug 6) to
  −1.5% (Aug 11) to −0.7% (Aug 16). Still no cross. The ~Aug 22 retarget projects +0.45%,
  a second consecutive positive print after +0.99% on Aug 8. Row stays PARTIAL, now on a
  measured basis rather than an asserted one.
- **Puell drifted the wrong way**, 0.67 → 0.80, as the hashrate stabilised. Still
  PARTIAL.

---

## 2026-08-12 — Research refresh: the supply-floor story takes its first hit; Polymarket finally sourced clean

Scheduled-ahead-of-schedule pass (the cadence said late Aug; the Aug 12 CPI, the
Aug 7 payrolls and the Aug 11–13 refunding all landed this week, so the snapshot was
taken while they were fresh). Live state at the time of the pass, read from the
rendered page: BTC $63.4K, −50%, week 44, stage **Too early — 1 of 4 families lit**.

**Two checklist downgrades, both in Supply & flows (`lth`, `resv`: ACTIVE → PARTIAL).**
The Coldcard hardware-wallet firmware exploit (from Jul 30, ~$120–140M / ~1,816 BTC
stolen) triggered a mass wallet migration: ~210K BTC left old wallets in early August
(Coindesk, Aug 7 — the largest LTH outflow since Dec 2024) and ~20K BTC landed on
exchanges in a week, lifting aggregate reserves to a one-month high and Binance
reserves to a six-month high (multiple sources, Aug 11–12). Neither is economic
distribution — moving coins to a new wallet mechanically resets their age, and moving
them to an exchange for custody is not selling — but the rows are scored on what the
series *say*, and both thresholds ("LTH supply rising", "multi-month reserve decline")
read broken this week. Applied the hash-row convention: **event-contaminated +
provider-divergent ⇒ PARTIAL, not read either way.** Effect: 3/15 → 1/15 active,
expert 45% → 41%, equal 47% → 40% (still within the ~3-point agreement band). Stage
unchanged. To be reversed (either way) once the migration washes out of the series.

**Polymarket re-sourced — the stale label comes off.** The Aug 6 failure mode
(figures spread across months) was solved by hitting the Gamma API directly for the
"What price will Bitcoin hit in 2026?" event ($52M volume): one same-day snapshot,
Aug 12. P(<$55K) 57% · P(<$50K) 35.5% · P(<$45K) 22.5% · P(<$40K) 14.5% ·
P(tags $70K) 67.5%. Against the July figures the market moved hard toward the shallow
scenario (P(<$50K) was 45–59%, P(<$40K) was ~38%). Two readings worth writing down:
the market puts ~1-in-3 on price ever reaching the $44–50K core zone, and ~43% on
no new low below $55K — vs this report's ~25% counter-scenario. **The 25% was kept**:
it was set on the Jul 24 evidence and nothing in this pass's on-chain data (STH-MVRV
still rising, no catalyst, CBP streak intact) argues the flush is off the table — but
the gap to the market's 43% is now stated in the UI instead of hidden. The sourcing
procedure went into MAINTENANCE so the next pass doesn't rediscover it.

**Macro: the hike scare deflated without turning into easing.** Sep hike odds
~62% (Aug 4) → ~42% (after payrolls −23K, unemployment 4.1%, −103K revisions) →
~38% (after in-line CPI: 3.4% headline / 2.5% core). That un-fires the "Fed moved
backwards" texture from Aug 6 but is hold-not-cut; the real 10y (2.43% vs 1.99% 200d
MA) keeps the liquidity composite at 2 of 3. Refunding cleared its 3y/10y legs with
above-average bid-to-cover (2.57/2.53) — the drained-RRP stress scenario did not
materialise this week. Note logged for the tariff row: the earlier "re-imposed via
Section 301" wording was corrected to the fuller legal picture (Section 122 struck by
CIT in May, stayed by the Federal Circuit Jun 11 pending appeal; Section 338 Canada
tariffs land Aug 19) per law-firm client alerts — better sources than the news pieces
the July pass had.

**Strategy: reclassified from "Escalating" to "Escalating on flow, cushioned on
solvency."** Fifth 2026 sale tranche (1,690 BTC / ~$109M, Aug 3–9; YTD ~6,948 BTC /
~$432M), no purchases since late June — but the USD reserve nearly doubled to $4.65B
(a $653M equity raise routed straight to it), STRC was held at 12% rather than cut,
and Q2's $8.6B loss was ~96% non-cash. The dilution machine is currently refilling
the cash buffer faster than the BTC sales drain the treasury, so the second-catalyst
gate stays **partially armed** — the stress signal to watch is the ~0.68× basic mNAV,
not the sale pace.

**Indicator add/remove review — no change, three candidates rejected on record:**
- *Binance-reserve row*: provider- and venue-specific; duplicates `resv` with a noisier series.
- *Recession-odds row*: the macro composite already carries the regime read; a
  prediction-market level needs a regime baseline (the exact objection that kept
  levels out of the `fed` row), and N=3 bottoms give nothing to calibrate it on.
- *BTC/S&P ratio row*: the equities divergence is context (it lives in `mac`), not a
  bottom signal — it has no threshold that ever fired at a prior bottom.

**One code fix found by the render check:** `applyI18n()` set every `[data-t]`
element via `textContent`, so the `s2n` chart note — the only `data-t` string with
markup — rendered its `<b>` tags literally. Pre-existing (visible in the morning
render, before this pass touched anything); now routed through `innerHTML` only when
the string contains `<b>`/`<i>`. Exactly the bug class MAINTENANCE §2 warns about,
caught exactly the way §5 says to catch it.

**Number drift fixed while passing through:** the head meta descriptions said the
checklist "reads 34% today" (frozen Aug 6 figure); the same seven rules read **43%**
at this pass's price/week and the metas plus `th_p` now say so. The `rp` tooltip's
strip-the-institutions arithmetic was re-based to the current $52.3K Realized Price
(spot +21%, ex-premium +27%).

---

## 2026-08-06 (external review triage) — Two adoptions from a reader review, six rejections with reasons

A reader sent a written review of the dashboard. The source file lived outside the
repo and is not durable, so its substance is preserved here rather than referenced.
Most of it was already built or had already been considered and rejected on record;
two items were genuinely new and are now in the page. Logging the **rejections**
matters more than the adoptions — a suggestion that keeps arriving from different
readers and keeps getting declined needs its reason written once, in a place that can
be pointed at.

| # | The reviewer's suggestion | Disposition |
|---|---|---|
| 1 | Classify indicators by speed (fast / medium / slow) | **Adopted** — `BS_SPEED`, display only |
| 2 | Split into categories with explicit weights (Macro 30% …) | **Half adopted** — family weight *shares* now shown; top-down re-weighting rejected |
| 3 | Add Global M2 / macro liquidity | **Already built, more honestly** — a computed composite over **US** series; "global" is deliberately not claimed |
| 4 | Add ETF flows | **Already built** — `etf` row, live from SoSoValue since Aug 6 |
| 5 | Add more independent signals | **Already built** — four families exist precisely because the signals are *not* independent |
| 6 | Display "Bottom Probability: 15%" instead of a score | **Rejected** — reverses this month's deliberate demotion of the percentage headline |
| 7 | Rename to "Probability Dashboard" / "Probability Model" | **Rejected** — same calibration claim, in the title |
| 8 | Reduce the weight on weeks-since-ATH | **Already true** — time is not in `BS_W` at all |
| 9 | Frame it as Bayesian / "estimate probability of attractive returns" | **Already embodied, rejected in letter** — no priors exist to update |
| 10 | Add government accumulation, dormant supply / CDD | **Blocked on sourcing** — no free daily series; also a thesis-level change |
| 11 | Rating table (macro awareness 3 → 8.5, etc.) | **Not a finding** — unsourced scores, no methodology stated |

**Adopted 1 — response-latency tags on every checklist row.** The reviewer's framing
was "classify indicators by speed; this helps explain why indicators can disagree
without necessarily conflicting." That is a real gap: nothing on the page told a reader
that the rows operate on different clocks. Added `BS_SPEED` (display-only, touches no
score) tagging each of the 15 rows FAST (days) / MEDIUM (weeks) / SLOW (months):

| Speed | Rows | Why |
|---|---|---|
| fast (5) | funding, ETF flows, Coinbase premium, drawdown, 200W-MA cross | price- and flow-derived; can flip in days |
| medium (3) | SOPR, STH-MVRV, macro composite | weeks — the 155-day cohort, monthly M2, 200d averages |
| slow (7) | Realized Price, NUPL, MVRV-Z, Puell, Hash Ribbons, LTH supply, exchange reserves | realized cap, a 365-day miner-revenue average and holder/reserve stocks cannot move quickly |

The count is the finding, not the labels: **7 of 15 rows are slow by construction and
only 5 are fast.** That is the mechanical reason the checklist confirms a bottom rather
than calls one, and it means the current split — funding/flows/premium moving while
every valuation row stays dark — is the expected behaviour of a mostly-slow instrument
mid-turn, not a contradiction between signals. Written into the `bs_n` note in all
three languages. It also sharpens the existing "structurally cannot exceed ~70% at the
real low" caveat: the rows that cap out are disproportionately the slow ones.

**Adopted 2 — each family card now states its share of the expert-weighted score**
(Valuation 31% · Capitulation 39% · Supply & flows 23% · Macro liquidity 7%). This is
the honest half of the reviewer's "assign category weights" proposal. The shares were
always implied by `BS_W` but never shown, so a reader could not see that macro carries
7% until they summed the weights by hand. Computed from `BS_W` at render time rather
than written into the text, so it cannot drift if a weight changes.

**Rejected 1 — top-down category weights (the reviewer proposed Macro 30% / on-chain 30%
/ market structure 20% / sentiment 10% / time cycle 10%).** Three separate problems.
(a) The taxonomy does not map: there is **no sentiment row** in the checklist (Fear &
Greed lives in the scorecard, deliberately out of the score) and **time is not scored at
all**, so two of the five categories have nothing to weight. (b) Macro at 30% would
undo the collinearity fix on purpose. M2, the dollar, real rates and the Fed balance
sheet correlate 0.7–0.9 pairwise, which is why they were collapsed into **one**
composite row in the first place; a category budget re-inflates a single factor to
nearly a third of the checklist by fiat. (c) N=3 bear markets cannot fit 15 parameters,
let alone a second layer of category weights on top — the page already publishes the
equal-weighted score beside the expert-weighted one precisely to show how little the
weighting choice moves the answer (they agreed within 1pt at the Nov 2022 bottom).
Re-weighting to taste, without new evidence, is the retro-edit this project's
conventions exist to prevent.

**Rejected 2 — display "Bottom Probability: 15%" instead of a score.** This reverses a
documented decision taken **this month** and for the opposite reason. In Aug 2026 the
single readiness percentage was demoted from the headline in favour of the ordinal
family stage, because with three completed bear markets a number like "33%" implies a
calibration nobody has. A percentage labelled *probability* is strictly worse than one
labelled *readiness*: it asserts a frequency claim over N=3. The percentages are still
shown, one level down, and the retro-calibration is the only honest probability-adjacent
statement available — and it says N=1, marks a zone not a date, and says so.

**Rejected 2b — rename the page to "Bitcoin Market Probability Dashboard" or "Bitcoin
Cycle Probability Model".** Same objection as above, moved into the title where it is
harder to qualify. The premise — "don't call it a prediction tool" — is already
satisfied: the page is titled *Bitcoin Halving Cycles Dashboard*, describes itself as a
report, and pre-registers six falsifiers. Putting *Probability* in the name would assert
in three words the calibration the body of the page spends several tooltips declining to
claim.

**Rejected 3 — reduce the weight on "weeks since ATH".** Already true, and the
reviewer assumed otherwise: **there is no time signal in `BS_W`.** Time appears only in
the banner's cycle clock and in the timing-convergence section, both outside the score.
No change.

**Rejected 4 — add Global M2 / global liquidity.** Also assumed rather than checked: the
reviewer credited the dashboard with a Global M2 metric and called it the single most
important addition. The page deliberately does **not** claim one — Japan and China have
no free, current, programmatic series, so it publishes **US** net liquidity and labels
it as such. Adding a "global" label to a US-only series to satisfy the suggestion would
be the exact dishonesty the current wording avoids.

**Rejected 5 — new rows for government accumulation and dormant supply / CDD.** Wanted,
but blocked on sourcing: no free programmatic daily series (the same constraint already
caveated on the SSR row). And a new checklist row is not a cosmetic addition — it
perturbs `BS_W`'s sum to 100, shifts a family's majority threshold, and changes which
signals the retro-calibration can replay in both eras. That is a thesis-level change and
needs its own pass with data in hand, not a reviewer's wish list. Corporate-treasury
accumulation, the third item in that group, is already covered as a narrative macro row
and as the Strategy leg of the capitulation-tranche trigger.

**Already embodied, rejected in letter — the "biggest recommendation": treat this as a
Bayesian model and shift from "predict the bottom" to "estimate the probability that
expected long-term returns are unusually attractive."** The philosophy is what the page
already does: the headline is an ordinal that updates as families light, the falsifiers
pre-register what would make the thesis wrong, both weighting schemes are published
rather than one being chosen, and the retro-calibration replays today's rules over 2022
to test whether the score means anything. What cannot be adopted is the *literal* form —
the reviewer's worked example (50% → 65% → 72% → 61% → 55%) requires a prior and a
likelihood ratio per signal, and neither exists: N=3 bear markets, with signals that are
correlated by construction, cannot produce calibrated update factors. Writing them down
anyway would dress up judgement as arithmetic. The retro-calibration is the closest
honest statement available, and it already carries its own N=1 and zone-not-date
caveats.

**Not treated as a finding — the reviewer's rating table** (macro awareness 3 → 8.5,
etc.). Unsourced scores from a reader with no stated methodology are not evidence about
the page and did not drive any decision here.

Verified by headless render: all 15 rows carry a latency tag, the four family cards
report 31/39/23/7 (sums to 100), and EN/PT-BR/ES are at full key parity with the three
new keys present in each.

---

## 2026-08-06 (coherence pass) — Falsifier #6 was nearly vacuous, and two smaller drifts

A same-day review of the whole analysis for internal consistency. Three findings.

**1. Falsifier #6's deploy trigger was almost satisfied on the day it was written.**
As registered, it deployed the remaining probe + core tranches (65% of the plan) when
"price reclaims both Realized Price and the 200-week MA and holds 30 days on positive
4-week ETF flows". But price **never traded below Realized Price this cycle** — the
"reclaim" is vacuous — it sits ~1% above the 200-week MA, and 4-week flows are positive.
Only the 30-day hold was missing (price closed below the 200W MA Aug 1–3). A quiet
month would have fired it at ~$64K, against a page reading 0 of 7 core signals and
calling the current move a bear-market rally — while the thesis paragraph's own
confirmation for the same counter-scenario demands a weekly close above ~$70K with the
Coinbase Premium positive and 4-week flows above $1.5B. Two confirmations for the same
event, one weak and one strong, is incoherent; the weak one governs 65% of the capital.

**Fixed by unifying them:** #6 now uses exactly the thesis paragraph's confirmation.
This is a change to a pre-registered condition, which is why it is logged loudly: it
was **tightened before ever firing**, the old wording is preserved inside the falsifier
itself, and the direction of the change is against the report's own convenience (it
makes the "deploy anyway" escape harder, not easier).

**2. The cycle clock said "~368 days" from an average that computes to 369.5.**
`(363 + 376) / 2 = 369.5 ≈ 370`, not 368. Plain arithmetic slip, present since the
stat was added; fixed to ~370 in the code and all three languages (banner now reads
day *n* of ~370). Sub-1% effect on the progress bar, but a stated derivation should
compute to its own number.

**3. The ETF trigger card froze research figures that a live row contradicts.**
The card quoted "+$0.34B" (Aug 6 research pass) while the checklist's LIVE row showed
+$0.67B on the same page — the feed updated within a day of the snapshot. The card now
carries `{ETF4W}`/`{ETF3M}` placeholders filled from the live feed, with the snapshot
as offline fallback. Checked the other trigger cards for the same disease: Coinbase
Premium quotes a dated streak ("78 days as of Aug 4"), which is honest because dated;
the drift problem was specific to undated figures duplicating a live computation.

**Verified consistent, no change needed:** window weeks 50–60 ⇔ Sep 21–Nov 30 ⇔ the
capitulation-phase arithmetic (Jun 22 + 140–150d = Nov 9–19, inside); banner counts
(2/15, 9 partial) ⇔ family cards (0+0+2+0 active, 2+5+1+1 partial); drawdown steps
−85/−84/−78 consistent across cvp, tables and log; on-chain floor card 0.75–0.85×
against the measured 0.78×/0.76× precedent, with the band's lower edge correctly
flagged as the realistic end; ladder bands ⇔ chart lines ⇔ dd55/probe thresholds; all
directional cross-references between sections. The C3 low appears as both $15,476
(intraday-derived) and $15,479 (close-derived) in different tables — pre-existing,
sub-rounding, left alone.

**Found while testing whether `bitcoin-data.com` could be reached without the API
token.** It can, and its `/v1/mvrv-zscore` endpoint returned **0.3918** for the same
day `data.json` recorded `mvrv_zscore: 1.2254`. Those are different series:

    price / realized price = 64,524 / 52,328 = 1.233   ← the plain MVRV RATIO
    MVRV Z-Score                              = 0.392   ← standard deviations

The daily Action was calling BGeometrics' `/v1/mvrv` — the ratio — and writing it under
the key `mvrv_zscore`. The page then applied Z-score logic to it: the scorecard card
scaled the bar as `(v+1)/9` and coloured on `v<0` / `v>7`, and the checklist row scored
`< 0.5 = ACTIVE`. **The row has been fed the wrong series since it was created**, which
means it has never once been evaluated against the number its threshold was written for.

**Verified against the last confirmed bottom** (free 4-year window, 2022-08-06 onward):

| 2022-11-21 (C3 bottom) | value |
|---|---|
| MVRV Z-Score | **−0.316** (troughed −0.360 on Nov 9) |
| MVRV ratio | 0.780 |

So the tooltip's claim that bottoms print at "Z ≈ 0 or below" is right, and its quoted
2022 figure (−0.2) was slightly off — it is −0.32 at the low close.

**Threshold: specified, not retro-edited.** The standing rule is never to move a
threshold because of the reading it just produced. That rule does not apply here,
because `< 0.5` had never been evaluated against a Z-score at all — there was no reading
to dislike. It was specified from the measured precedent instead: **ACTIVE at Z < 0**
(where 2018 ≈ −0.3 and 2022 = −0.32 printed), **PARTIAL below 0.5**. Note the direction
this cuts: the loose reading of the old text (`< 0.5` on a Z-score) would have scored
today's 0.39 as ACTIVE. The specified threshold scores it PARTIAL. The correction still
*raised* the row, from a false OFF, but by less than the sloppy reading would have.

**Both series are now published** (`mvrv_zscore` and `mvrv`) and the row displays both,
so this class of confusion cannot recur silently.

## 2026-08-06 — What the checklist actually read at the last confirmed bottom

The largest addition of this pass, and the answer to the fair objection that a
"33% weighted readiness" reads like a calibrated probability when nothing calibrated it.

**Method.** Seven of the fifteen signals have clean daily history in both eras —
Realized Price, NUPL, MVRV Z-Score, SOPR, Puell, 200-week MA, drawdown depth. The other
eight (miner, supply, flow, macro) have no comparable free daily series back to 2022, so
they are excluded from **both** sides rather than estimated on one. The rules are not
re-implemented for the historical run: `RULE` is a single object in `index.html` that
both the live checklist and the retro trace call, so the two cannot drift apart.

**Result** (expert weights, renormalised over the seven; equal weights in brackets):

| | reading |
|---|---|
| 2022-08-11 · bear-rally high $23,934 | **53%** [50%] |
| 2022-09-18 | 96% |
| **2022-11-21 · confirmed C3 bottom** | **100%** [100%] — 7 of 7 active |
| 2023-01-01 | 90% |
| 2023-04-16 · +92% off the low | 25% [21%] |
| **2026-08-05 · cycle 4 today** | **34%** [36%] — 0 of 7 active |

The discrimination is real: 80–100% through the bottom zone, ~50% at the bear-market
rally high that preceded it, under 30% once the recovery was underway.

**Two caveats stated in the UI rather than buried here.** First, cycle 3 held above 80%
for roughly four months around its low — this identifies a **zone, not a date**, which
is the strongest argument yet for the price ladder over the calendar. Second, **N=1**:
only one confirmed bottom falls inside the free on-chain window. The keyless
`bitcoin-data.com` history is exactly 1,461 days, so December 2018 cannot be scored from
the report's own data and is not claimed.

**Consequence for the thesis.** This is now the single strongest piece of evidence for
the base case, and it is measured rather than argued: the same rules that printed 100%
at a confirmed bottom print 34% today.

## 2026-08-06 — Testing the "don't use fixed weights" objection, and largely dismissing it

**Objection raised externally:** avoid fixed weights unless validated out of sample,
because hand-weighting overfits.

**The prescription is unimplementable and the diagnosis is half right.** Out-of-sample
validation of 15 weights against 2 historical bottoms is arithmetically vacuous — you
cannot validate 15 parameters on 2 observations. The relevant small-sample result is the
opposite one (Dawes 1979, improper linear models): with few observations and correlated
predictors, **equal weights tend to beat estimated weights**, because estimation adds
variance without removing bias.

**So the honest test is whether the weighting choice changes the answer. It does not:**

| | expert | equal |
|---|---|---|
| C3 bottom, 2022-11-21 | 100% | 100% |
| C3 bear-rally high | 53% | 50% |
| C4 today | 34% | 36% |
| full 15-signal live checklist today | 40% | 43% |

Maximum divergence across the whole trace is about 7 points. **Both numbers are now
published side by side**, permanently, and the standing instruction is that a material
divergence between them is itself the finding.

**What was changed instead, because the diagnosis was half right.** The single
percentage was demoted from headline to footnote and replaced by an ordinal. The 15
signals group into four families — Valuation, Capitulation, Supply & flows, Macro — and
the headline is how many are lit. The grouping exists because the signals are not
independent: four are functions of realized cap, five read the same capitulation event.

**A bug this immediately exposed.** The first implementation lit a family on
`value >= n/2` with PARTIAL counting a half. A family whose signals are *all* PARTIAL
sums to exactly `n/2`, so it lit with nothing active — and the banner rendered
**"BOTTOM ZONE, 3 of 4 families lit" on 2 of 15 active signals**. Caught by rendering
the page, not by reading the code. Fixed to a strict majority (`> n/2`), which reads
"Too early, 0 of 4 lit" today. *Lesson repeated: read the rendered value.*

## 2026-08-06 — Macro: one composite row, not seven

**Objection raised externally:** add Global M2, Fed balance sheet, real rates, credit
spreads, DXY, a liquidity index, and ETF flows.

**Accepted in substance, rejected in form.** DXY, real rates, the Fed balance sheet and
global M2 are one collinear liquidity factor. Adding seven rows would have taken macro
from 7/100 to roughly 40/100 of the checklist without anyone deciding to — the same
overfitting the objection was warning against, arriving through the front door.

**What was built.** One computable `fed` row, three *directions* rather than levels
(levels need a regime-specific baseline; directions do not): M2 y/y accelerating vs three
months ago, dollar below its 200-day average, real 10-year yield below its 200-day
average. 3 of 3 = ACTIVE, 2 = PARTIAL. Plus one `etf` row, weighted below its narrative
prominence because it overlaps the Coinbase Premium row (both read US institutional
demand) and because flows chase price. Checklist grew 14 → **15**; `BS_W` rebalanced to
keep the sum at 100 by taking 5 points from the rows the new ones partly duplicate
(`sopr` 6→5, `hash` 7→6, `lth` 6→5, `cbp` 5→3).

**Credit spreads were deliberately kept OUT of the score** and put in the macro table as
a **depth** modifier. They are the one variable on the list that is not collinear with
liquidity, but they do not time bottoms — they discriminate an idiosyncratic drawdown
from a systemic one. At HY OAS **273bp** (below its 200-day average of 289bp, against a
long-run median near 450bp and a 600bp+ stress threshold) this drawdown is
crypto-idiosyncratic, which historically bottoms **shallower and faster**. That is
independent support for the damped −65% target over the historical −78%.

**Data-sourcing results** (all tested with live requests, 2026-08-06):

| Series | Source | Verdict |
|---|---|---|
| M2, Fed assets, TGA, RRP, DGS10, DFII10, DGS2, HY/IG OAS, broad USD | `fred.stlouisfed.org/graph/fredgraph.csv?id=` | keyless, works — **but sends no CORS header**, so it must go through the Action, not the browser |
| US spot ETF net flows | SoSoValue `api.sosovalue.xyz/openapi/v2/etf/historicalInflowChart` (POST) | keyless, daily, works; **undocumented** internal endpoint — routed through the Action so a breakage degrades gracefully |
| ICE DXY | licensed | substituted `DTWEXBGS`, the broad trade-weighted index, and labelled as such |
| **Global M2** | — | **not obtainable free.** US (FRED) and euro area (ECB SDMX, CORS-open) are live; Japan's FRED series are stale since 2017–2023 and no free current China series exists. The report therefore does **not** claim a global M2 or a "global liquidity index"; it publishes USD net liquidity and says so. |
| Farside / CoinGlass ETF flows | Cloudflare 403 / API key required | ruled out |

**Rejected outright:** bootstraps, confidence intervals or p-values on three
observations, and any additional on-chain indicators. Each would lower honesty while
appearing to raise rigour.

## 2026-08-06 — The contradiction the report was hiding from itself

Surfaced by an outside methodological review and **not resolved, only stated**, because
resolving it would mean guessing.

The headline thesis is that institutionalisation damps amplitude, so cycle 4 bottoms
near **−65%** rather than the historical −78% and deeper. But the checklist thresholds
are the *undamped* ones: MVRV-Z < 0, NUPL < 0, price below Realized Price were all
features of −77%-and-deeper capitulations. **If the damping thesis is right, MVRV-Z may
trough near 0.3, price may never close below Realized Price, and the checklist
structurally cannot exceed roughly 70% at the actual low — it would read "not yet" at
the bottom it predicted.**

Both cannot be right. Rather than retro-fit a "cycle-4 adjusted" threshold column —
which would be inventing damped thresholds with no observation to calibrate them
against — this was written into `bs_n` in the UI and registered as **falsifier #5**:
a confirmed bottom forming with fewer than 8 of 15 signals ever firing means the
thresholds belong to a regime that ended, and the response is to rebuild them, not to
trust them.

**Related and also now stated in the UI:** the −65% target is an *assumption*, not an
extrapolation. From −85% → −84% → −78%, repeating cycle 3 gives −78% (~$28K) and the
linear trend gives −75% (~$31K). **Both land below the report's own $35K black-swan
tranche** — the buy ladder is priced entirely for the damping thesis being right. Said
plainly in `cvp_sum` rather than left for a reader to derive.

**Falsifiers.** A new section lists six pre-registered kill conditions, because every
signal here moves toward ACTIVE as price falls: the framework can say "not yet" or
"buy", but had no way to say "I am broken". The sixth is not a falsifier but the
symmetric-error remedy — if price reclaims Realized Price and the 200-week MA and holds
30 days on positive 4-week ETF flows, the probe and core tranches deploy regardless of
the readiness reading, because unfilled lower rungs are otherwise a way of never buying.

**Also relabelled:** the four timing methods are described as *internal consistency*,
not corroboration. They are re-parameterisations of the same three observed cycle
lengths, so they cannot fail independently.

## 2026-08-06 — Research pass: the Fed moved away, Strategy escalated, valuation moved backwards

Twelve days since the last snapshot. Price is unchanged in substance — $64.5K, −48.9%,
ranging $62.8–66.6K since Jul 21 — but three inputs moved materially, and two of the
three run **against** the thesis timing.

**1. The Fed moved further from easing, not closer.** The Jul 28–29 FOMC held at
3.50–3.75% for a fifth time, but **9–3 with all three dissents wanting a hike**
(Hammack, Kashkari, Logan). Kevin Warsh has chaired since May 22, 2026 — the report
still described a Powell-era Fed. Core PCE 3.3% y/y, headline 3.7%. QT ended Dec 2025.
The real 10-year yield is **2.40%**, near a two-year high of 2.47% and far above its
200-day average of 1.98%; the 10-year nominal is at fresh 2026 highs. The committee
debate is now hold-versus-hike, not cut-versus-hold. **This pushes the liquidity turn
later**, and it is why the macro composite reads 2 of 3 rather than 3.

**2. Strategy's selling hardened from an event into a programme.** Holdings
843,775 → **842,138 BTC**, another ~1,638 BTC sold for ~$105M, and **five consecutive
weeks with zero purchases**. USD reserve built to $4B. Separately, and worth recording:
Strategy **redefined its own mNAV methodology on Jul 23**; its metric reads ~1.04× while
third-party basic mNAV computes ~0.68×. Those numbers are not comparable and the report
should never quote them as if they were. The `mac` row moves from "began selling" to
**escalating**; the capitulation gate stays *partially armed* — this is still a drip
against the treasury, not a cascade.

**3. Valuation moved the wrong way.** STH-MVRV **0.82 (Jun) → 0.92 (mid-Jul) → 0.95
(Aug 4)**. The cohort that actually capitulates is being *relieved*, not forced out.
This is the clearest single confirmation of the Jul 25 "bear-market rally, not a
completed bottom" reading — a flush in progress does not walk STH-MVRV up three
consecutive readings.

**4. Coinbase Premium set a record and kept it.** 78 consecutive negative days as of
Aug 4 (from May 19), against a prior record of 40. It survived both the July ETF-inflow
run and the August stabilisation. US spot demand has not returned.

**5. ETF flows stabilised without returning.** 4-week net **+$0.34B** against a 3-month
net of **−$7.78B** and 2026 year-to-date **−$4.91B** (cumulative since launch $51.7B,
AUM $78.3B). Under the v2 trigger spec adopted on Jul 24 — which requires ≥$1.5–2B —
this is **not fired**, where the old three-consecutive-weeks wording had it *fired,
low conviction*. The v2 spec is now doing the work it was written for.

**6. Geopolitics flipped sign.** The July pass recorded Hormuz blockaded and Brent above
$76. Brent is now **~$70.8**, about 38% off its post-invasion peak on ceasefire
expectations, and that energy unwind is most of why headline PCE fell 4.1% → 3.7%. The
oil shock is currently a tailwind to disinflation, not a threat to it — the reverse of
what the `fed` trigger tooltip assumed twelve days ago.

**Funding: measured, not assumed.** Research sources described long negative funding
streaks earlier in 2026. Binance Futures gives the 7-day average as **+0.0058%/8h with
zero negative periods in the last 21** — the row is OFF. The live computation governs;
the narrative did not.

**Not changed, deliberately:** the window (Sep–Nov 2026, weeks 50–60) and the ladder.
Nothing this pass touched the four timing methods or the price bands. Two forces act on
the window and they point opposite ways — the hawkish Fed argues later, tight credit
spreads argue shallower and faster — so moving it on either alone would be noise.

**Could not source, and said so in the UI:** a consistent same-day Polymarket snapshot.
Quoted figures ranged across months and disagreed by more than 10 points on P(<$50K),
so the card now shows a range, is labelled stale, and no reading is taken from it. Also
not found: a numeric Stablecoin Supply Ratio, current Deribit skew/max-pain, and an
exchange-reserve figure in BTC — the `resv` row rests on the trend alone, which is
recorded in its tooltip.

## 2026-07-25 — "Recovery" ≠ "bottom is in": the flush → rally → bottom precedent

**Question raised:** if July is already a recovery, haven't we passed the bottom?

Fair confusion, caused by loose wording in the phase note written earlier the same day
("that is a recovery, not a flush in progress"). There are **three** states, not two:

| | |
|---|---|
| **A** capitulation underway | the bottom is being carved now |
| **B** bear-market rally | the flush is still ahead ← base case |
| **C** bottom already in | new cycle has begun ← counter-scenario (~25%) |

July's data (STH-MVRV 0.82 → 0.92, price $58.6K → ~$64K, 200W MA reclaimed, three
positive ETF weeks, whales accumulating) **rules out A. It does not distinguish B from C.**
The original wording ruled out A but read as C.

**What separates B from C is valuation, and it is unambiguous:** price 22% *above*
Realized Price where every prior bottom printed below; NUPL 0.195 (bottoms < 0); MVRV-Z
1.24 (bottoms ≈ 0 or negative); STH-MVRV 0.92 (bottom zone ≤ 0.80); 2/14 signals active
at 33% weighted against 8+ and ≳75% at prior bottoms. A bottom formed with none of these
would be unprecedented.

**The shape has an exact precedent in both modern cycles** — verified from Binance daily
candles, not from memory:

| Cycle | Flush low | Relief rally | Real bottom |
|---|---|---|---|
| C2 | 2018-06-24 · $5,750 | 2018-07-25 · $8,492 (**+48%**) | **2018-12-15 · $3,156** — 45% below the flush, 174d later |
| C3 | 2022-06-18 · $17,622 | 2022-08-15 · $25,211 (**+43%**) | **2022-11-21 · $15,476** — 12% below the flush, 156d later |
| C4 | 2026-07-01 · $57,800 | 2026-07-21 · $66,956 (**+16%**) | ? |

In both cases the June flush was bought, rallied 43–48%, and the real bottom arrived 5–6
months later *below* the flush low — in C3 after a second catalyst (FTX in November). The
current bounce is +16%, smaller than either. So this recovery is not evidence against the
base case; in both precedents it is what **preceded** the bottom.

**Changed:** the phase note now states explicitly that this reads as a bear-market rally
and not a completed bottom, carries the C2/C3 precedent inline, and points at the
valuation rows as the thing that settles it.

**Secondary finding — the window's right edge is the tight constraint.** Measured from the
Jun 22 breakdown with the *raw* historical capitulation durations: C3's 161 days lands on
**2026-11-30, exactly week 60** — the closing edge of the window — and C2's 176 days lands
**2026-12-15, two weeks past it**. The window only has margin because C4 is assumed to run
~15% faster (140–150 days → Nov 9–19). If that assumption is wrong the window closes too
early, not too late. Added to `th_win_tip`, and `th_win_tip`'s "center of mass" aligned to
"late October" to match `cvt_sum`.

## 2026-07-25 — Audit: why the bottom window did *not* move

**Question raised:** after the STH-MVRV addition, the Strategy reversal and the Pi Cycle
finding, does the shaded window on the post-ATH drawdown chart still hold?

**Answer: yes — weeks 50–60 × $57K–$38K stands.** Recorded here because "we looked and
decided not to change it" is a decision, and without a record the next pass cannot tell
it apart from "we never looked".

First, an implementation fact that settles half the question: the box is **not an
independent constant**. It is drawn from the ladder's own price levels —
`y0=yd(57000), y1=yd(38000)` — so −54.9% and −69.9% are the probe top and capitulation
floor, and the box cannot drift from the ladder. "Did the window move?" reduces to "did
the ladder move?"

**Depth — the two new findings cancel:**

| Finding | Direction |
|---|---|
| Pi Cycle Top never fired (0.74× peak) | compressed amplitude → argues **shallower** |
| Strategy turned structural seller | supply pressure → argues the deep end is **more reachable** |

And the Pi Cycle result is *corroborating* evidence for a thesis already adopted — it is
why the target is −65% rather than −80%. It carries no new quantitative estimate of
depth, so moving the band on it would double-count one insight.

**Timing — nothing touched the four methods, but one needed recomputing.** See the entry
below: correcting the capitulation phase anchor moved that method from Sep–Oct to
Oct–Nov, which *tightened* the convergence rather than shifting the window. Three of four
methods now read Oct–Nov, midpoints clustering near Oct 27, all inside weeks 50–60
(Sep 21 – Nov 30). `cvt_sum` updated from "centered on October" to "centered on late
October"; the window itself is unchanged.

**The one live risk to the window, and it points later:** the capitulation-phase method
assumes the phase has begun. July's data argues it has not — see below.

## 2026-07-25 — Capitulation phase was anchored on the wrong date

**Found while checking the above.** `PHASES.c4` had the capitulation phase starting
**2026-07-12**, while the thesis text said it "began around the Jul 1 low". Two problems,
and the second is the real one:

1. Under the file's own C2/C3 convention the phase starts at the **flush** and *ends* at
   the low — C2: 2018-06-22 → 2018-12-15; C3: 2022-06-13 → 2022-11-21. So dating C4's
   start "at the low" inverts the convention.
2. Jul 12 is not a breakdown at all. It closed at **$63,780** — *above* the Jun 30 low
   close of $58,625 and after the Jul 1 intraday low of $57,800. It was a recovery date.

**Corrected to 2026-06-22**, the start of the week that broke down to $58,115 and closed
at **$59,577** — the first weekly close below the 200W MA since 2022. That is the true
analogue of the C2/C3 anchors. `ed` becomes 2026-01-06 → 2026-06-22 = **167 days** (was
187). Phase list stays contiguous; verified every coded `d` against its date span.

**This fixed an inconsistency the old anchor was hiding.** The tooltip claims ~140–150
days of capitulation at C4's ~15%-faster pace. From the old Jul 12 anchor that lands
**Nov 29 – Dec 9 — outside** the stated Oct–Nov window. From Jun 22 it lands **Nov 9–19**,
inside it. The projected phase end moved 2026-10-15 → **2026-11-09** to match; Oct 15
implied only 115 days, contradicting the same tooltip.

**Also corrected — my own earlier figures:**
- The 200W MA latch was recorded as "week of Jun 29 closed $59,486 vs $62,443". Per
  Binance, the page's own source, it is the week of **Jun 22–28 closing $59,577** against
  a **$62,414** 200W MA (−4.5%). The earlier numbers came from a news article on a
  different index; the report should quote what it can compute. Fixed in the tooltip and
  in `MAINTENANCE.md`.
- "The Jul 1 low ($58.6K)" conflated two things: **$58,625 was the lowest daily close, on
  Jun 30**; **$57,800 was the intraday low, on Jul 1**. `ph_foot` now states both.

**Left alone deliberately:** `ed`'s return stays `r:-31` — the anchor shift moves it from
−32.0% to −31.7%, inside the existing rounding, and the sibling rows use a price source I
cannot fully reconcile (`dist` codes −25 where closes give −25.8). Not worth churn.
Separately, `acc` codes 405 days where its span is 406; pre-existing, cosmetic, and the
"717 → 656 → 405 days" note depends on it, so left as-is.

## 2026-07-25 — July argues the capitulation phase has not begun

The phase timeline asserts "Capitulation (projected)" from Jun 22. The evidence gathered
during this pass runs against it:

| | late Jun | Jul 25 |
|---|---|---|
| STH-MVRV | 0.82 | **0.92** (less underwater) |
| Price | $58.6K close | **~$64K** |
| 200W MA | first weekly close below since 2022 | **reclaimed** |
| ETF flows | record 8-week outflow streak | **3 positive weeks** |
| Whales | — | **accumulating (+66.7K BTC / 60d)** |

That is a recovery, not a flush in progress. The phase label was already hedged
generically ("only confirmable in hindsight"); it now states the contradicting evidence
explicitly and tells the reader to read the label sceptically.

**Consequence for the window:** if the start date slips forward, the projected bottom
slips with it. This is the only vector currently acting on the window, and it pushes
**later**, not earlier — worth remembering when the temptation is to pull the window
forward because price is holding up.

## 2026-07-24 — Pi Cycle Top never fired in cycle 4

**Question raised:** does a *top* detector belong on a bottom-focused report?

**Finding:** the objection was right, but the real problem was larger. Computed the
ratio `MA(111d) / (2 × MA(350d))` — 1.00× is the firing threshold — across the full
Binance daily series (3,265 closes, 2017-08-17 → 2026-07-25):

| Cycle | Peak ratio | Result |
|---|---|---|
| 2021 top | **1.003** on 2021-04-17 (fired 2021-04-12 → 04-22, 11 days) | fired |
| Cycle 4 | **0.736** on 2024-06-01 | never reached the trigger — 74% of it |
| today | 0.407 | — |

Cycle 4's peak came in **June 2024, sixteen months before the Oct 2025 ATH**, and the
ATH itself did not come close: the top was built slowly enough that the 111D MA never
ran far ahead of the 350D. So the indicator did not merely fail to be *relevant* to the
bottom — **it failed at its own job this cycle.**

That miss is evidence, not noise. A fixed 2× multiple is calibrated to 2013/2017
volatility; an institutional market no longer produces that amplitude. It is the same
mechanism that makes the drawdown target −65% instead of the historical −80%, observed
on the way *up*.

**Two defects found alongside it:**
- The card computed `piCrossed` as a *state* (`ma111 >= ma350*2` today), so it read a
  permanent "not fired" for the whole bear market, and the alternate branch printed
  `"111D MA crossed 2×350D MA near ATH"` — unreachable **and false**, since it never
  crossed. Same state-vs-latch confusion as the 200W MA row.
- The tooltip directed readers to "the Pi Cycle Bottom status in the convergence
  section". No such indicator existed anywhere in the file. Dangling promise.

**Changed:** card now shows the live ratio with a computed description
("Never fired in cycle 4 · peaked at 0.74× the trigger (Jun 2024)"), derived live from
`allDailyCloses` via `calcPiCycle()` rather than hardcoded. Dead branch deleted,
dangling reference removed, and the non-firing added to `cvp_sum` as independent
corroboration for rejecting the naive −78/−84% projection. `renderScorecard` is now
re-invoked after `fetchAllHistory()` resolves, because the card needs 350+ days of
history that are not loaded on first paint.

**Data limitation to keep stating:** Binance BTCUSDT closes start 2017-08-17, so the
first valid 350-day MA is ~mid-2018. The report **cannot** verify the 2013 and 2017
Pi Cycle calls from its own data — those rest on the indicator's published record.

## 2026-07-24 — Does institutional buying invalidate the Realized Price comparison?

**Question raised:** Strategy and the ETFs bought at high prices. Does that make
"the average holder is still in profit" not comparable to prior cycles?

**Finding: no — and the arithmetic runs opposite to the intuition.** A coin's cost
basis is re-marked when it moves on-chain, so high-price accumulation pushes Realized
Price *up*, which *narrows* the gap to spot.

    realized cap ≈ 20.0M × $52,457            ≈ $1,049B
    Strategy      843,775 × ($75,476−$52,457) ≈ $19.4B  (1.9%)
    US spot ETFs  ~1.25M × ($78,000−$52,457)  ≈ $31.9B  (3.0%, ETF basis estimated)
    combined                                  ≈ $51.3B  (~4.9% of realized cap)

Strip that premium and Realized Price would be ~$49.9K rather than $52.5K — spot would
sit **29% above it instead of 22%**. Robust across the conflicting source figures for
Strategy (712K BTC @ $66K → 0.95%; 843K @ $75K → 1.9%): the conclusion does not move.

**Where the objection *is* right:** the mechanism is behavioural, not arithmetic. These
signals work because underwater holders eventually capitulate, and that forced selling
*is* the bottom. With ~10% of supply in hands that structurally don't capitulate, the
signals can fire later or weaker. That effect was already priced in — it is why the
target is −65%, not the naive −80%.

**Changed:** the arithmetic went into the `rp` tooltip so the objection is answered in
place, and `sthmvrv` was added as the 14th signal — short-term-holder MVRV excludes
permanently-held supply, so it reads the cohort that actually capitulates (0.92 now,
0.82 in June; ≤0.80 is the bottom zone).

## 2026-07-24 — Strategy has flipped from buyer to seller

Not a change we reasoned our way to — a development the Jul 21 research pass missed
entirely, surfaced while checking the question above.

mNAV hit 0.99 in late June; the treasury is ~$8.7B underwater (843,775 BTC at $75,476).
Preferred dividends annualise **$1.76B** with STRC raised to 12% from Jul 1. Strategy
sold **3,588 BTC for ~$216M** (1,363 @ $59,256 on Jun 29–30; 2,225 @ $60,773 on
Jul 1–5) to fund those distributions, is authorised to monetise up to **20,800 BTC**,
and has run two straight weeks of equity raises with **zero BTC bought**.

**Assessment:** genuine non-discretionary selling, so the 2nd-catalyst row moved from
*mixed / not fired* to *headwind / emerging, not fired*. But $216M against a $1.25B
programme is a drip, not a cascade — the capitulation tranche is marked **partially
armed** and still requires funding z < −2. Not a solvency event either: the USD reserve
is $2.55B.

**Explicitly rejected as catalysts:** the July depegs. Balance Coin's oracle exploit
lost ~$0.9M and StablR's May depeg $13.5M — orders of magnitude below anything that
moves a cycle. They stay out of the catalyst ledger.

**Consequence:** counter-scenario ("the low is already in at $58.6K") revised 30% → 25%.
One of the hands holding up the supply floor has turned into a seller.

## 2026-07-24 — Corrections to figures stated during this pass

- **Weighted readiness is 33%, not 26%.** The first estimate scored the 200W MA row as
  OFF; price is only ~1% above the line, which the live logic scores PARTIAL. Caught by
  rendering the page in headless Chrome instead of trusting a hand simulation. Active
  count (2) was unaffected. *Lesson: read the rendered value, don't recompute the
  scoring rules by hand.*
- **Pi Cycle C4 peak is 0.736, not 0.650.** The first figure was the maximum inside a
  Jan 2025–Mar 2026 window; measured from the start of the cycle-4 advance
  (`PHASES.c4[0].s`, the 2022-11-21 C3 bottom) the true peak is 0.736 on 2024-06-01.
- **Peak month renders as Jun 2024 only in UTC.** `toLocaleDateString` used the
  viewer's local timezone, turning the 2024-06-01 UTC candle into "May 2024" west of
  Greenwich. Pinned to `timeZone:'UTC'`, since the underlying candles are UTC daily.
