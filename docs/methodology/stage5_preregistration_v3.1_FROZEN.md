# Stage 5 pre-registration: unexpected tone and market outcomes (FROZEN v3.1)

> **Wording edited on 31 December 2026, after the analysis.** The names of tools used in drafting, checking and review were removed from this public copy. No hypothesis, rule, number, date or result was changed. SHA-256 of the original: `0ba7fc2831ada2701ba2081c392bf21f166533a585c1764dd1f30af042187a00`. See the [note on these documents](README.md), which also covers the Addendum A1 hash quoted in section 11.

*Version 3.1, **FROZEN 8 December 2026, 21:27 UTC**, on Imdaad's approval. No price, return, estimate or earnings data had been downloaded at the freeze. Any later change goes in section 11 (deviations log) and is never edited in place.*

## 0. What has already been seen (anti-HARKing record)

- **Seen:** every ΔNeg value in the 325-row primary sample, including the 20 extremes and their transcript context (Stage 4).
- **Also known:** general public knowledge of major market episodes for these firms.
- **Not seen:** no returns, volatility, consensus estimates or earnings outcomes have been linked to any call.

The note can therefore protect only the **outcome** analysis on the pilot. It cannot protect ΔNeg.

## 1. Research question, claim type and status

> Does an unexpected deterioration in management tone in earnings-call Q&A (ΔNeg) contain information about subsequent stock returns, volatility and future earnings beyond what is already known at the time of the call?

- **Claim type:** predictive association, not causal.
- **Pilot status (Decision 23, approved by Imdaad on 8 Dec 2026):**
  - The five-company pilot is **exploratory**. It reports estimates and 95% confidence intervals and makes no confirmatory claims.
  - The confirmatory test is run on an expanded sample under this same frozen specification (section 10).

## 2. Input, unit counts and data sources

### 2.1 Frozen input and unit counts

- **Frozen input:** `outputs_03_unexpected_tone/unexpected_tone.csv`, SHA-256 `60e70ea39530251104a94eda1cbc875b7fe4981b4294d26b15b0add2482eb1c3` (Decision 21).
  - Any copy at another path (for example, Drive) is valid only if its hash matches.
  - Notebook 04 must assert this hash on load.

| Step | Count | Note |
|---|---|---|
| Primary sample | **325 calls** (firm-quarters) | `unit == "qa"`, `adj_dneg` not missing. AAPL 73, MSFT 73, AMZN 68, NVDA 66, META 45. Tesla has no Q&A Δ (Decision 7). |
| Earnings-surprise data needed | **332 unique firm-quarters** | 325 current quarters plus 7 more for the H4 "next quarter": 2 that are in the dataset but outside the primary sample, and 5 that fall after the dataset ends (May 2025). *(v1 said "~400"; that was a loose overestimate.)* |
| Secondary units (exploratory only) | Prepared and whole-call rows from the same CSV | No new rows are created. |

### 2.2 Sources (Decision 22), conditional on the access checks

| Input | Source | Status |
|---|---|---|
| Daily adjusted prices, stocks and SPY | Yahoo Finance via `yfinance` | **Check A** |
| Volatility | Computed from the same daily returns | Follows from Check A |
| Factor returns (sensitivity) | Kenneth French Data Library | Free; no check needed |
| Earnings-release time | SEC EDGAR: acceptance time of the 8-K Item 2.02 filing, plus the company's press-release timestamp | **Check C** |
| Call start time and time zone | Transcript header in the dataset if present; otherwise the company IR event page or press release announcing the call | **Check C** |
| Point-in-time consensus EPS and same-basis actual EPS | Capital IQ Pro | **Check B, the critical one** |
| GAAP EPS cross-check | SEC EDGAR XBRL company facts (from ~2009) | Free; cross-check only |

**Check A (Yahoo): review only before the freeze, no downloads.**
- Confirm the terms allow private, non-redistributed research use.
- After the freeze, the first price download is saved once with a hash. Ten dates are then spot-checked against Capital IQ Pro prices.
- If the terms or the data quality are unacceptable, use Capital IQ Pro prices instead. Nothing else in this specification changes.
- **Any price, return or estimate download counts as outcome-data collection and happens only after the freeze.**

**Check B (Capital IQ Pro, critical). Two parts.**

**B1, before the freeze: capability only, no values retrieved.** Confirm in the plug-in's formula builder or documentation that it supports, for a stated fiscal quarter and an as-of date in the past:
- (i) mean consensus EPS;
- (ii) the number of estimates;
- (iii) actual EPS on the same basis as the consensus;
- (iv) mean consensus revenue;
- (v) actual revenue on the same basis;
- (vi) the consensus date or as-of parameter.

Also confirm the route can run at scale: 332 firm-quarters for the pilot, ~3,000–3,700 for the confirmatory sample.

**B2, after the freeze: first data step.** Pull the fields for MSFT FY24 Q1, NVDA FY23 Q2 and AAPL FY13 Q1, and check that they behave as specified before the full pull.

**Status, 8 Dec 2026:**
- **Confirmed by Imdaad:** the Capital IQ Excel plug-in works for this data. The screener can't supply it: the Meta screen export showed only today's annual consensus and GAAP basic EPS.
- **To confirm in B1:** the revenue fields, (iv) and (v).

**Pre-specified fallbacks if B1 or B2 fails:**

| Fails | Consequence (fixed now) |
|---|---|
| Point-in-time EPS consensus or same-basis actual EPS | H4 and the EPS surprise control are redefined around the seasonal random-walk surprise described below, and logged as a deviation before any outcome analysis. |
| Point-in-time revenue consensus or comparable actual revenue | The revenue-surprise control is **dropped** from all models. H1 narrows to an association conditional on the **EPS surprise** and the other controls only. Revenue news (and guidance) are listed as omitted confounders. No substitute revenue measure is introduced. |

**Check C (timing):** record release time and call start time for every call, with the fallback rules in section 3.4. Timing data is not outcome data, so a feasibility check on a few calls may happen before the freeze.

## 3. Event timing

### 3.1 Release and call recorded separately

For each call, record:
- **T_release:** the earnings press release (8-K acceptance or press-release timestamp, whichever is earlier).
- **T_call:** the scheduled call start, converted to US Eastern time.

### 3.2 Day 0

- **Day 0** = the first regular trading session that opens **after T_call**:
  - T_call after 16:00 ET → the next trading day;
  - T_call before 09:30 ET → the same day;
  - T_call during market hours → the same day, flagged as an intraday call.

### 3.3 What daily data can and cannot separate

All five firms normally release results shortly after the 16:00 close and hold the call 30–60 minutes later, the same evening. In that case **release and call fall in the same overnight gap and share day 0**.

With daily prices, the reaction to the Q&A therefore **cannot be separated from the reaction to the released numbers**. The design deals with this in two ways:
- **For H1, the earnings-surprise control is what isolates the incremental content of tone.** H1 asks whether ΔNeg explains the day-0/+1 reaction *beyond* the surprise. It does not ask about the Q&A in isolation.
- **Any call where release and call fall in different sessions is flagged** and excluded in a sensitivity analysis. An example would be a release before the open with the call after it, so the market has traded on the numbers before Q&A begins.

Separating the two cleanly would need intraday data. That is **out of scope**. A "release-to-call" return is not feasible either: with both events in the same overnight gap, no daily price falls between them.

**What H1 claims, narrowed accordingly:**
- H1 tests an **incremental association**. Does ΔNeg relate to the day-0/+1 return, conditional on the specified EPS surprise, revenue surprise and controls?
- It does **not** claim that the Q&A, rather than other content in the release, moved the price. Guidance and other release content remain possible confounders, and the write-up says so.

### 3.4 Missing or uncertain times (Check C fallback)

| Situation | Rule |
|---|---|
| T_call verified | Day 0 from T_call (3.2) |
| T_call unknown, T_release verified **after 16:00 ET** | The call cannot precede the release, so it was also after the close. Day 0 = next trading day. Flag `timing_inferred`. |
| T_call unknown, T_release before 16:00 ET or unknown | Day 0 is ambiguous. **Excluded from H1 and H2**; kept in H3 and H4, whose windows start at +2 or do not use day 0. Flag `timing_ambiguous`. |
| Time zone not stated | Assume US Eastern only if the company is headquartered in the Eastern zone; otherwise treat as unknown. |

- Every flag is logged.
- Sensitivity: exclude all `timing_inferred` calls.

## 4. Consensus timing

### 4.1 Current-quarter surprise (control)

- **SUE_t** = (actual EPS_t − consensus_t) ÷ share price at day −2.
- **consensus_t** = the mean estimate as of the **last trading day before T_release**, never after it.
- Record: consensus date, number of estimates, EPS basis.

### 4.2 Next-quarter surprise (H4 outcome)

- **SUE_t+1** is defined the same way for the following quarter. Its consensus is taken as of the last trading day before **T_release of quarter t+1**.
- **What H4 tests:** that consensus already incorporates whatever analysts learned from the quarter-t call. So H4 tests whether ΔNeg predicts the part of next-quarter earnings that analysts **failed** to price after hearing the call. This is intended.

## 5. Hypotheses, outcomes and predictions (primary family: H1–H4)

**Return definitions:**
- r = daily simple return from adjusted close.
- AR = r_stock − r_SPY.
- **CAR[a,b]** = the sum of daily ARs over trading days a to b relative to day 0. BHAR is a sensitivity.

**Realised volatility:** RV[a,b] = standard deviation of daily log returns over days a to b.

**Regressor:** ΔNeg is standardised by its full-sample SD (0.177 pp). Each coefficient is "per 1 SD of ΔNeg".

| # | Outcome | Prediction | Rival explanation and how it would show |
|---|---|---|---|
| H1 | CAR[0,+1] | b < 0 | ΔNeg only repackages the numbers: b ≈ 0 once SUE_t is controlled for |
| H2 | CAR[+2,+60], **conditional on CAR[0,+1]** (drift given the initial reaction) | b < 0 | Tone is fully priced at the announcement: b ≈ 0 |
| H3 | log(RV[+2,+61] ÷ RV[−61,−2]) | b > 0 | Market-wide volatility shifts: b ≈ 0 once the SPY ratio is controlled for |
| H4 | SUE_t+1 | b < 0 | Analysts already absorb the tone: b ≈ 0 |

- **H2** asks about drift *after* the initial reaction. The **unconditional** CAR[+2,+60] is reported alongside it as a secondary result.
- **Contradicting results:** a significantly positive b in H1, H2 or H4, or a negative b in H3.
- **Indeterminate results:** a non-significant estimate whose 95% CI includes economically meaningful effects. It is **not** evidence of no effect.
- **Out of scope for Stage 5:** revenue growth and profitability. They are candidate exploratory outcomes for after the pilot. They are left out now to limit multiplicity and data work.

## 6. Model and controls

`y = b · ΔNeg_std + controls + company fixed effects + error`

| Control | Used in | Why it belongs |
|---|---|---|
| SUE_t | H1–H4 | The "already known" news. Without it, b may just reflect the earnings result. |
| Revenue surprise: (actual − consensus revenue) ÷ consensus revenue, same timing rule as SUE | H1–H4 | Release content other than EPS (narrowed H1 claim). Included only if Check B confirms point-in-time revenue consensus; otherwise dropped under the fallback in 2.2. |
| CAR[−60,−2] | H1–H4 | Pre-call momentum and news that may affect both tone and outcomes |
| `adj_neg_pct_base` (baseline level) | H1–H4 | ΔNeg mechanically mean-reverts against its baseline (correlation −0.29, L4). The level of past negativity may itself predict outcomes, so without it b could pick up the baseline level rather than the change. |
| log adjusted Q&A words | H1–H4 | Short Q&As give noisier ΔNeg (L2). This control prevents call length from acting as a confounder. |
| CAR[0,+1] | H2 only | Defines the conditional-drift question |
| log(RV_SPY[+2,+61] ÷ RV_SPY[−61,−2]) | H3 only | Market-wide volatility change |

- **Sensitivity:** each model is re-estimated **without** `adj_neg_pct_base` and word count, to show their influence.
- **Company fixed effects** compare each firm with itself.

## 7. Inference

With 5 companies and ~70 quarters, **no single method is fully reliable**. The methods below are reported side by side, and conclusions are drawn only where they broadly agree.

| Method | Handles | Limitation |
|---|---|---|
| **Primary: Driscoll-Kraay, 4 lags** (statsmodels `hac-groupsum`, time = calendar quarter) | Common shocks across firms; serial dependence up to 4 quarters | Relies on many time periods (~70, acceptable). With only 5 firms per quarter, cross-sectional averaging is thin. Can be biased downward in small samples. |
| Clustered by calendar quarter | Common shocks within a quarter | Ignores within-firm serial dependence |
| Newey-West by firm, then pooled; or firm-by-firm estimates shown as a forest plot | Within-firm dependence; shows heterogeneity | Low power per firm. Descriptive only. |
| Wild cluster bootstrap by company | Within-company correlation | **Only 5 clusters: a limited check, not a fix.** |

### 7.1 Where overlap arises

- **Same company, consecutive quarters, returns:** CAR[+2,+60] (59 trading days) fits inside the roughly 63-day gap between calls, so these windows **barely or do not overlap**. Notebook 04 counts actual overlaps and reports them.
- **Same company, consecutive quarters, H3:** volatility windows **do** overlap. The pre-window [−61,−2] of one call largely coincides with the post-window [+2,+61] of the previous call. This is covered by the 4-lag dependence in Driscoll-Kraay. A sensitivity uses non-overlapping windows: [+2,+30] versus [−31,−2].
- **Different companies:** windows overlap in calendar time, because the firms report in the same weeks. This is handled by market adjustment and time-based dependence (Driscoll-Kraay, quarter clusters).
- **ΔNeg itself:** consecutive values share baseline calls (L4). This matters for standard errors only if the outcome residuals are also correlated across quarters. That is likely for H3 and H4 and unlikely for returns.

**Multiplicity:** Holm correction across H1–H4 for the **confirmatory** run. On the exploratory pilot, unadjusted and Holm-adjusted p-values are both reported.

## 8. Power (illustrative, not a justification)

### 8.1 Basis

- Closed-form test of one slope: α = 0.05 two-sided, 80% power.
- MDE in partial-correlation units ≈ 2.80 ÷ √n_eff.

### 8.2 Assumptions (not estimated from these firms' data)

- **Return standard deviations:** ~5% for CAR[0,+1] and ~11% for CAR[+2,+60]. These are my assumptions for mega-cap stocks. Estimating them from the pilot prices would mean looking at outcome data before freezing.
- **n_eff:**
  - For returns, residual autocorrelation is close to zero, so dependence costs little. n_eff ≈ 325 − ~10 degrees of freedom (5 firm effects + controls) ≈ **315**.
  - For H3 and H4, residuals are persistent, so n_eff is lower. It is **not derived**: 250 and 200 are illustrations only.

| n_eff | MDE (SD units) | CAR[0,+1] | CAR[+2,+60] |
|---|---|---|---|
| 315 | 0.158 | 0.79% | 1.74% |
| 250 | 0.177 | 0.89% | 1.95% |
| 200 | 0.198 | 0.99% | 2.18% |

**Multiplicity effect, corrected from v1:**
- Holm's first step uses α = 0.0125, which raises the MDE by **about 19%**: (2.50 + 0.84) ÷ (1.96 + 0.84) = 1.19.
- Later steps use 0.0167, then 0.025, then 0.05, so the inflation shrinks to 15%, 10% and 0%.
- The actual impact also depends on how the four test statistics correlate. These are upper bounds per step.

**How to use these numbers:**
- They show the pilot can detect only large effects.
- They do **not** show what the true effect is.
- They do **not** justify reading a non-significant pilot result as "no effect".

A simulation using the real ΔNeg values, with outcome SDs taken from an external period or the literature, replaces this table before the confirmatory run.

## 9. Pre-specified sensitivities

1. `adjnq_dneg` (L8).
2. `within_400d == True` (317 calls).
3. ΔNeg standardised within each company (L7).
4. Excluding 2008–10 (L7).
5. Excluding units with ≤ 5 negative words or < 2,000 words (L2).
6. Fama-French 3-factor abnormal returns.
7. BHAR in place of CAR.
8. Without the baseline-level and word-count controls.
9. Excluding calls flagged in section 3.3.
10. Non-overlapping volatility windows (H3).
11. Unconditional H2.
12. Excluding `timing_inferred` calls (3.4).
13. Excluding financials (confirmatory sample, 10.6).

**Exploratory, labelled as such:** ΔTone; prepared-remarks and whole-call units; firm-by-firm estimates; excess negative words as the regressor.

## 10. Confirmatory sample (Decision 24, chosen by Imdaad on 8 Dec 2026)

### 10.1 Selection rule

The rule below is fully specified at the freeze, so the company list is fully determined. **Exporting the screen is the first step after the freeze.** The export is hashed and logged before any expanded transcript or outcome data is processed:

1. **Screen:** S&P 500 constituents with market capitalisation **≥ US$200bn**, the FINRA mega-cap definition. Screened in Capital IQ Pro **as of the close on 30 November 2026**, the most recent month-end close (subject to your confirmation). Exported to Excel. Expected result: about 55 companies.
2. **One row per company:** share classes are merged (e.g. GOOGL/GOOG).
3. **Pilot firms excluded:** all six (AAPL, MSFT, NVDA, AMZN, META, TSLA). This leaves about 49 companies.
4. **Period:** quarterly calls 2007–2025 in the pinned transcript source (`4d654ea`).
   - Companies with no quarterly earnings calls (e.g. Berkshire Hathaway) drop out.
   - Each drop-out is logged with its reason.
   - Firms listed later (e.g. Visa 2008, AbbVie 2013) contribute only the quarters they have.
5. **Firm-held-out, not fully independent:** excluding all six pilot firms makes the confirmatory sample independent of the pilot **at the company level**. Both samples still share calendar periods, market conditions and common shocks, such as 2008–09 and 2020, so it is a firm-held-out sample, not a fully independent one.
6. **Scope of the confirmatory claim:** results apply to **the historical earnings calls of the selected firms**, i.e. US companies that are mega-caps today. They make no claim about the S&P 500 or the wider market (see 10.5).

### 10.2 Frozen Stage 3–4 rules applied mechanically

- **Fixed and unchanged:**
  - dictionary file and hash;
  - adjustments;
  - "question" exclusion;
  - 200-word minimum;
  - four-call baseline;
  - 500-day and 400-day rules.
- **No company-specific judgement exclusions.** The pilot's Amazon and Tesla decisions were made after reading their transcripts. In the confirmatory sample, a call gets a Q&A Δ only if the dataset's section labels identify a Q&A section with ≥ 200 adjusted management words. Anything else is logged, not hand-fixed.
- Format problems found later go in the deviations log and are reported. They are not silently corrected.

### 10.3 Expected size and power (illustrative)

- **Size:** about 49 firms × up to ~74 quarters, minus warm-up and gaps, gives roughly **2,500–3,300 Q&A Δs**.
- **Power:** at n ≈ 3,000, MDE ≈ 0.051 SD. That is about 0.26% for CAR[0,+1] and 0.56% for CAR[+2,+60] (same assumptions as section 8).

### 10.4 Workload

- **Consensus data:** about 49 firms × ~60–75 quarters ≈ **3,000–3,700 firm-quarters**, plus one following quarter per firm for H4. Each firm-quarter needs consensus as of a date before the release, number of estimates and same-basis actual EPS.
  - A one-date screen export will not supply quarter-by-quarter point-in-time consensus.
  - Check B must confirm a route, e.g. the Excel plug-in with a date argument, or a time-series export per firm.
- **Timing:** release time and call time (Check C) for every call. Automating this from EDGAR is essential at this scale.
- **Transcripts:** re-running Stage 3–4 on the new firms is a pipeline task, with no new methodology.

### 10.5 Bias from selecting on today's size (limitation L6, extended)

**The problem:**
- Choosing firms that are mega-caps *today* selects companies that grew. Firms that shrank, were acquired or left the index between 2007 and today are excluded.
- So the sample is conditioned on later success. Average returns are biased upward. If tone is related to the path that made a firm large, the tone–return slope can also be distorted.

**Mitigations:**
1. Screen date and criteria are fixed and recorded before any outcome data.
2. Pilot firms are excluded.
3. Results are interpreted as applying to "today's largest firms over their recent history", not to the market.
4. The bias is reported as a limitation.
5. *Optional, cheap:* re-run the same screen as of 31 Dec 2007 (if Capital IQ allows past screen dates), and report how many firms differ between the two lists. Firms in the 2007 list but not today's show how large the bias could be. This does not change the sample.

### 10.6 Unchanged from the pilot

- Outcomes, windows, controls, model, inference set, sensitivities and the Holm family (sections 3–9).
- **One sensitivity added before freezing:** excluding financials, because words such as "loss" and "credit" are often routine vocabulary in bank calls.
- **Allowed to change:** only data-plumbing fixes, each logged in section 11.

## 11. Deviations log

| Date | Change | Reason | Decided by | Expected impact |
|---|---|---|---|---|
| 12 Dec 2026 | **Count only, no change of definition (section 2.1):** 334 firm-quarters need consensus, not 332. 325 quarter-t plus 9 quarter-t+1-only. The 9 t+1-only quarters: 5 fall after the dataset ends (AAPL FQ3 2025, AMZN FQ2 2025, META FQ2 2025, MSFT FQ4 2025, NVDA FQ1 2026) and 4 are quarters with no transcript in the dataset (AAPL FQ2 2007, AMZN FQ3 2013, NVDA FQ1 2008, NVDA FQ2 2011). Confirmed by the notebook 04 run of 12 Dec 2026 (`firm_quarters_04.csv`, 334 rows). | The v3.1 estimate (325 + 7) assumed t+1 was the next call in the dataset. H4 defines t+1 as the following fiscal quarter, which notebook 04 identifies mechanically from the Capital IQ export. | Imdaad (12 Dec 2026) | None on the design. H4 keeps its intended definition and gains SUE_t+1 for 4 calls that a next-call rule would have mismatched or missed. |
| 12 Dec 2026 | **Clarifications for notebook 05, no change to any primary definition:** (1) the Capital IQ export has no consensus date, so `Final Est.` is taken as the last pre-release consensus (4.1); a 10-quarter pop-up check found every date on or before the release; (2) SUE price at day −2 = split-adjusted, not dividend-adjusted, close, matching Capital IQ's split-adjusted EPS (4.1); (3) for the 9 t+1-only quarters, day 0 for the day −2 price follows the 3.2 clock rule applied to T_release (4.2); (4) FF3 sensitivity (9.6): loadings estimated on days −250 to −61 with at least 120 days; abnormal return = excess return − β′F, no intercept; (5) BHAR = Π(1+r_stock) − Π(1+r_SPY) over the same windows; RV uses the sample SD (ddof 1) and only complete windows (5); (6) sensitivity 1 standardises `adjnq_dneg` by its own full-sample SD; sensitivity 3 divides `adj_dneg` by each company's SD; the section 7 time index is the calendar quarter of day 0. | The plan names these items without specifying them. Fixed before any tone–outcome statistic is computed. | Imdaad (12 Dec 2026) | None on H1–H4 primary estimates except through the SUE price (2), which only rescales a control. Sensitivity results depend on (4)–(6). |
| 12 Dec 2026 | **SUE price anchored before the release (4.1); consensus-date limitation (4.1).** (a) Day −2 for the SUE price is counted from the **earlier** of the call's day 0 and the release's day 0 (the 3.2 clock rule applied to T_release). This differs from counting from the call's day 0 only for release/call splits: NVDA FQ1 2015 (results filed 6 May 2014 09:29 ET, call 8 May; price date moves from 7 May, after the release, to 2 May) and MSFT FQ2 2011 (8-K accepted 27 Jan 2011 15:57:59 ET; price date moves one day earlier, both before the release). Notebook 05 checks that every price date falls before the release date. The CAR[−60,−2] control keeps its frozen definition, so for NVDA FQ1 2015 it includes the 6–7 May reaction to the early release; that call is excluded in sensitivity 9. (b) `Final Est.` cannot be shown to be the last pre-release consensus for all 334 quarters, because the export carries no consensus date. Evidence: 10 of 10 randomly chosen quarters had a pop-up date on or before the release (95% upper bound on the failure rate ≈ 26%). Recorded as a limitation in the write-up. | (a) Section 4.1 intends a pre-release price; counting from the call day broke that for one quarter. (b) The data source does not supply the date. | Imdaad (12 Dec 2026, review of notebook 05) | (a) Changes SUE_t for at most 2 of 325 calls. (b) If some Final Est. values include post-release revisions, those surprises would be biased toward zero. |
| 12 Dec 2026 | **Consensus-date limitation accepted (4.1).** The limitation recorded in the previous entry, part (b), is accepted for the pilot: `Final Est.` is used as the pre-release consensus. The write-up describes the series as "checked for 10 randomly chosen quarters", not as confirmed point-in-time data. Future work, before the confirmatory run: pull consensus as of the trading day before each T_release with the Capital IQ Excel plug-in, which Check B1 found supports an as-of date. | The export has no consensus dates; a full as-of pull is a large manual job for a pilot that is exploratory (Decision 23). | Delegated by Imdaad (12 Dec 2026) | None on the definitions. Surprises for any quarter whose Final Est. includes post-release revisions would be biased toward zero. |
| 12 Dec 2026 | **Notebook 06 analysis details, no change to any hypothesis, outcome, control, sample or window (sections 7 and 9).** (1) Pilot H1–H4 labelled "primary (pre-registered) specification; pilot exploratory per Decision 23", not confirmatory; unadjusted and Holm p-values both reported. (2) Driscoll-Kraay: statsmodels `hac-groupsum`, Bartlett, 4 lags, time = consecutive integer calendar quarter of day 0; small-sample factor T/(T−1)·(n−1)/(n−k); p-values and CIs from t with T−1 df (statsmodels' default df depends on row order and can be 0). (3) Quarter-clustered SEs: same t(T−1) and CR1 factor. (4) Wild cluster bootstrap by company: restricted (b = 0), Webb six-point weights, all 6⁵ = 7,776 combinations, CR1 t, p-value only. (5) Firm-by-firm: per-firm OLS, Newey-West 4 lags, forest plot, plus inverse-variance pooled slope (SE assumes independent firms); descriptive. (6) Holm over the four primary DK p-values; "methods agree" = DK, quarter-cluster and bootstrap on the same side of 5%. (7) Sensitivity scope: 1–5, 8, 9, 12 on H1–H4; 6–7 on H1–H2; 10 on H3; 11 = unconditional H2; DK SEs, no Holm. (8) Sensitivities 6–7 switch the outcome and the return controls (CAR[−60,−2]; CAR[0,+1] in H2) to the same basis. (9) Sensitivity 1 changes only the regressor; baseline control stays `adj_neg_pct_base`. (10) Sensitivity 12 equals the primary (no `timing_inferred` calls); 13 not applicable (no financials). (11) Section 9 exploratory items (ΔTone, prepared/whole-call units, excess negative words) deferred to a separate exploratory notebook. (12) Run-once guard: rerun only with a typed reason, saved in `run_info_06.csv`. Disclosure: the notebook was tested with ΔNeg replaced by random noise; no real ΔNeg–outcome statistic was seen, but real control coefficients (incl. `adj_neg_pct_base` in H1) were. Full text: `docs/stage5_notebook06_proposed_deviations.md`. | The plan names these methods without specifying them; fixed before the single tone–outcome run. | Imdaad (12 Dec 2026, decision card) | None on definitions. Item 2's df choice makes p-values slightly more conservative than a normal approximation. |
| 12 Dec 2026 | **Notebook 06 run once; code-only fixes afterwards (section 7).** Single run 20:55 UTC (Colab), 16 of 16 checks; all six output hashes in `run_info_06.csv` re-verified, and every value was reproduced from the frozen inputs with the same code. Fixes, no rerun by Imdaad: (a) `checks_06.csv` (SHA-256 `3ba8bbe61a1cbd7f11e56bdb6d437606d22ba09111c8ebd433bc667c404eb127`) is now fingerprinted in `run_info_06.csv`; (b) wild cluster bootstrap: the six draws with equal weights in all clusters reproduce |t| exactly, and floating-point noise decided whether they counted (p differed by 2–6 of 7,776 draws across library versions); they are now always counted. Tie-corrected p_wcb: H1 0.852, H2 0.999, H3 0.647, H4 0.589, H2 unconditional 0.949 (as run: 0.851, 0.998, 0.646, 0.588, 0.948). | (a) Reproducibility gap noted by Imdaad; (b) found while verifying the run. | Imdaad (12 Dec 2026) | None on any primary estimate, DK or quarter-cluster result, or conclusion; bootstrap p-values move in the third decimal. |
| 12 Dec 2026 | **Addendum A1: pilot-motivated secondary questions for the mega-cap sample.** S1: H2 tone slope × 2008–10 interaction (one planned test; period slopes as context only). S2: omnibus test of company heterogeneity in H1 slopes (no company-specific test; company estimates secondary). Inference: S1 Driscoll-Kraay t-test plus a required wild cluster bootstrap by quarter; S2 Wald statistic with a restricted wild cluster bootstrap by quarter. Feasibility: S1 only if 2008–10 gives ≥ 200 Δ calls from ≥ 20 firms. Multiplicity: separate Holm family of two, H1–H4 family untouched. Power plan updated with pilot-firm outcome SDs (the 10.3 MDEs were too optimistic). Full text: `docs/stage5_megacap_addendum_A1.md`, SHA-256 `7f0dbc2054261e06242f9b77c3f822bdd3c991691e19fbab0d4e550943a34bfe`. | Registered after the pilot outcomes (Decision 38) and before any mega-cap tone or outcome data, as recommended in a review. Always presented as pilot-motivated, never as original hypotheses. | Imdaad (12 Dec 2026, decision card: S2 on H1 only) | None on H1–H4. S1 and S2 are powered only for large effects and are likely to be indeterminate. |
| 13 Dec 2026 | **Berkshire Hathaway drops out under section 10.1 rule 4 (no change of rule).** Berkshire (BRK.A/BRK.B, screen rank 10) holds no quarterly earnings calls; it communicates through its annual shareholder meeting and letters. Imdaad checked this against several sources, including Berkshire's own website, on 13 Dec 2026, and the pinned dataset has no Berkshire calls under either ticker (`expansion_53_companies/reports/megacap_coverage_check_2026-12-12.md`). The confirmatory universe is therefore 46 companies (53 screened, minus 6 pilot firms, minus Berkshire). Notebook 01 of the expansion also searches the whole dataset by Berkshire's CIK to confirm no calls are filed under another ticker. | Section 10.1 rule 4 already names Berkshire as the expected drop-out; this records that it applied and why, before any tone or outcome data. | Imdaad (13 Dec 2026) | None on the design. One fewer firm (Berkshire would have contributed no calls in any case). |
| 13 Dec 2026 | **Transcript gaps filled from a second source (deviation from section 10.1 rule 4 and from the coverage note's “not filled” reading of 10.2).** For UnitedHealth (UNH), Lam Research (LRCX), Netflix (NFLX) and Morgan Stanley (MS), quarters missing from the pinned dataset (`4d654ea`) will be taken from a single second source, **S&P Capital IQ Pro transcripts** (named by Imdaad, 13 Dec 2026; replaces an earlier same-day list of free websites before any pull); every missing call that Capital IQ has is used, never chosen by content; each call records the Capital IQ transcript identifier, retrieval date and the SHA-256 of the saved text instead of dropping or thinning these firms. Safeguards fixed now: (a) every call carries a `transcript_source` tag; (b) filled calls are converted into the pinned dataset's structure (one record per speaker turn, with role management/analyst/operator and section prepared/Q&A) by a written, rule-based conversion fixed before any filled call is scored; the conversion changes layout and labels only, never the spoken words (Imdaad, 13 Dec 2026); then a format check confirms the second source separates prepared remarks from Q&A and labels management speakers in a way the frozen Stage 3 rules can use, and any call where it does not is logged and gets no Q&A Δ (10.2); (c) **filled and pinned-source calls form baselines together** (the frozen four-call rule applied to each firm's combined call sequence, ordered by date), so a Δ can mix sources; every Δ records how many of its baseline calls are filled (Imdaad's choice, 13 Dec 2026, over the recommended same-source-only option); (d) pre-specified sensitivity: H1–H4 re-estimated **excluding all filled calls**, with Δs rebuilt from pinned-source calls only (so it also shows any effect of mixed-source baselines); (e) licensed transcript text from the second source stays in Google Drive and never enters GitHub. Gaps in other firms (e.g. WMT before 2008, the 2010 dips) are **not** filled. | Dropping four of the 46 firms, or most of their early years, because one dataset lacks their calls would shrink the sample for a reason unrelated to the research question. Mixed baselines keep more Δs; the known risk is that a format difference between sources shows up as a tone change near the switch, which the format check (b) and the sensitivity (d) are there to catch. | Imdaad (13 Dec 2026) | More calls and Δs for four firms. Pinned-source Δs of these four firms change where filled calls enter their baselines, so their tone is final only once the filled calls are scored. If the filled calls drive any result, the exclusion sensitivity (d) shows it. |
| 13 Dec 2026 | **Point-in-time consensus for the confirmatory run (section 4.1 applied as written).** The confirmatory sample uses consensus EPS and revenue as of the last trading day before each T_release (sections 4.1 and 4.2), with the consensus date and number of estimates recorded per firm-quarter. The pilot's `Final Est.` stand-in (log entries of 12 Dec 2026) is **not** carried forward. The export route (Capital IQ Excel plug-in with an as-of date, or a consensus-history export per firm) is left open and will be tested on a few firm-quarters before the full pull, after tone is frozen and before any outcome is linked. The pilot stays as run, with its consensus-date limitation documented. | This is the frozen definition; the pilot's limitation (10 of 10 spot checks passed, but not verifiable for every quarter) is too weak for the confirmatory test. Imdaad is willing to export the extra firms. | Imdaad (13 Dec 2026) | None on any definition. Removes the pilot's consensus-date limitation from the confirmatory results. |
| 13 Dec 2026 | **Entity, duplicate and coverage rules for the confirmatory sample (clarification of 10.1–10.2, fixed before any mega-cap transcript text is read).** A call counts for a screened company only if its dataset `cik` is (i) the company's current SEC CIK (renames keep the CIK, e.g. United Technologies → RTX), or (ii) a CIK in a short predecessor list fixed now: share-for-share holding-company reorganisations or redomiciles of the same listed equity (GOOGL: Google Inc.; AVGO: Avago Technologies Ltd. and Broadcom Ltd.; DIS: the pre-2019 Walt Disney Co.; MRK: the pre-2009 Merck & Co.). CIKs named now as different entities are excluded with reason `different_entity` (DELL: the old Dell Inc., taken private in 2013; RTX: Raytheon Co., acquired in 2020). Any other CIK, any repeated symbol × fiscal quarter, and any repeated CIK × call day stops notebook 01 until a logged decision is made. Calls of a screened company's CIK filed under another ticker are reported and not used unless a further log entry says so. The frozen pilot exclusions (`not_this_company`, `tiny_content`/`no_speaker_labels`, `no_qa_detected`, `same_company_future` turns) apply unchanged. Rules and code: `expansion_53_companies/notebooks/01_universe_entity_check.ipynb`. | 10.2 requires a mechanical CIK-based identity check but does not say which CIKs count as the same company. Fixing that now keeps the choice independent of tone and outcomes. | Proposed 13 Dec 2026; approved by Imdaad when merged | Removes calls of a different legal entity (expected: early DELL; any Raytheon Co. calls under RTX). |
| 13 Dec 2026 | **Entity rule applied to the CIKs found on notebook 01's first run (no change of rule).** Two earlier registrants of the same listed shares are added as predecessors: Exxon Mobil Corp. (CIK 34088, before the July 2026 holding-company reorganisation into ExxonMobil Holdings) and Oracle Corp. (CIK 777676, before the January 2006 holding-company reorganisation). Ten acquired companies whose own calls are filed under the acquirer's ticker are `different_entity` and excluded: Xilinx (AMD), ChemoCentryx (AMGN), Broadcom Corp. (AVGO), Kenexa (IBM), Altera (INTC), Acceleron (MRK), Eaton Vance (MS), Cerner (ORCL), Life Technologies and PPD (TMO). Run stopped before writing any output; no transcript text or tone was read. | Applies the 13 Dec entity rule (same listed equity counts; another company's management does not) to cases it did not list. | Imdaad (13 Dec 2026, decision card) | 79 calls kept as predecessors; 137 acquired-company calls excluded. |
| 13 Dec 2026 | **Gap filling extended to all 46 firms with one rule (widens the 13 Dec entry on UNH, LRCX, NFLX, MS).** Notebook 01's first run (metadata only) showed far larger gaps than the coverage note: other companies' calls sit in some firms' slots (Xilinx under AMD 2010–21, Raytheon Co. under RTX 2009–19, Eaton Vance under MS 2014–20, Broadcom Corp. under AVGO), Walmart has 37 calls flagged `no_qa_detected` (2008–17), and Palo Alto starts only in 2019; about 400 firm-quarters in 2007–24 lack a usable pinned-source call. Rule: for every confirmatory firm, each Capital IQ earnings-call transcript dated 2006–2025 whose call day is not within 3 days of a call kept by notebook 01 (`use_for_tone`) is added as a filled call. All other safeguards of the earlier entry apply unchanged (reformatting to the pinned turn/role/section structure, format check, mixed baselines with `base_n_filled`, sensitivity excluding all filled calls, licensed text kept in Drive). | One uniform rule avoids choosing firms after seeing coverage; coverage is metadata and was seen before any tone or outcome. | Imdaad (13 Dec 2026, decision card) | Roughly 400 more calls; tone for every firm with filled calls is final only after they are scored. |
| 13 Dec 2026 | **Pre-specified sensitivity for calls with a doubtful prepared/Q&A boundary (no change to the primary sample or measure).** Rule, fixed from notebook 02's management-speech counts before any mega-cap outcome data or Δ–outcome statistic exists: a call is `boundary_suspect` if it has 20 or more management turns labelled `prepared`, or 5 or fewer management turns labelled `qa`, or more than 85% of its management words in `prepared`. On the pinned-source calls this flags 8 calls (NFLX 2011-10-24, 2012-10-23, 2013-01-23; GOOGL 2017-07-25; JNJ 2013-01-22; PLTR 2021-11-09; BAC 2009-01-19; PG 2017-10-20), 2 of which already fail the 200-word rule. The same rule applies to filled calls once they are scored. Primary analysis: calls stay as the dataset labels them (10.2, no hand fixes). **Sensitivity:** H1–H4 re-estimated with the Q&A units of `boundary_suspect` calls treated as ineligible, and Δs rebuilt with the frozen four-call rule (so these calls also leave other calls' baselines). DK SEs, no Holm, as for the other sensitivities. Notebook 02b reads the dataset's own role/section labels for these calls and for all Netflix calls (counts only, no text); it is diagnostic and changes no label or score. | Some calls appear to have part of the Q&A labelled as prepared, so their Q&A unit holds only part of the real Q&A. Fixing labels by hand would be a judgement call that 10.2 rules out; a mechanical sensitivity shows whether these calls matter. | Imdaad (13 Dec 2026, decision card) | None on the primary. Adds one sensitivity. |
| 14 Dec 2026 | **Fiscal-label check on kept calls; Capital IQ speakers identified by name when the participant list is out of order (clarification of 10.1–10.2 and of the Capital IQ conversion safeguard).** (a) Notebook 01: for each firm, (calendar quarter of the call) − (fiscal-quarter label) is nearly constant; a kept call 2 or more quarters away from its firm's usual value is excluded (`fiscal_label_inconsistent`). Applied to all 2,701 kept calls it flags exactly one: the dataset's AMD row dated 23 Apr 2009 (labelled FQ4 2009). Its neighbouring rows under the AMD ticker are Xilinx calls, Xilinx's fiscal year ends in March (so April is its FQ4), and AMD's own FQ1 2009 call was on 21 Apr 2009 (Capital IQ), whose management word counts differ from this row by 25–38%. Pilot firms are unaffected. (b) Notebook 04: some older Capital IQ Word files come from two-column PDF pages, so the participant list's lines are out of order (e.g. AMD 21 Apr 2006: `ANALYSTS Mark Edelstone` on one line, an analyst listed under EXECUTIVES), and analysts were read as management. For files whose list is out of order or whose body has name-like lines missing from the list, speakers are identified by name: a body line that looks like a name and whose words all appear in the list is a speaker, and its role is the role the same person has in that company's in-order files (last name + first initial, common nicknames), otherwise the list block, with a name under EXECUTIVES followed by a firm line read as an analyst. A speaker whose role cannot be set fails format check 3. Only named block headings start a block (firm names in capitals such as UBS no longer do). The overlap test is unchanged and counts every overlap call. | Found by notebook 04's overlap test on its first full run (13 Dec 2026, 23:44 UTC), before any filled call was scored and before any mega-cap outcome data. Both rules are uniform; neither names a firm. Development check on the Drive files: AMD 21 Apr 2006 then matches the main dataset exactly (management words 2,210 prepared and 3,722 Q&A in both); 16 of 16 AMD and 2 of 3 RTX list failures convert; the 33 in-order AMD and 8 RTX files checked are unchanged. | (a) Approved by Imdaad (14 Dec 2026). (b) Requested by Imdaad (14 Dec 2026): identify speakers by name rather than drop the files | One fewer AMD call in the pinned-source sample; AMD's FQ1 2009 then comes from Capital IQ as a fill. About 18 more Capital IQ files usable. Notebooks 01, 02, 03 and 04 are rerun. |
| 14 Dec 2026 | **Timing rules corrected before the timing freeze, and the consensus as-of date made explicit (no change to any hypothesis, outcome or model; no price, return, earnings or consensus value seen).** (a) Section 3.2's 16:00 cut-off is applied as each NYSE session's actual close (13:00 on early-close days), for day 0, `timing_inferred` and the section 3.3 split flag; the market open is likewise each session's own. (b) Call-time reading (3.1, 3.4): replay times are not call starts; "9.00 a.m." is a time; when a release mentions several events, the call dated on the release day or the next business day is used; a time from another candidate 8-K is used only if it falls on or after the chosen release's day. (c) Calls whose call time is more than 2 days from the transcript date are classified by rule (`date_check_class`) and kept; 40 calls with several Item 2.02 candidates and 26 with no release found stay flagged, and either group can be dropped in a sensitivity. (d) Section 4.1's "last trading day before T_release" is taken as the last NYSE trading day strictly before the calendar day of the release, where the release moment is the earlier of the 8-K acceptance and the call start. Details: tracker Decisions 55 and 56. |
| 14 Dec 2026 | **Two PLTR calls added to tone, and the consensus source for 4.1–4.2 (no change to any hypothesis, outcome or model; no price, return, earnings or consensus value seen).** (a) Palantir's 4 Aug 2025 and 3 Nov 2025 Capital IQ transcripts, supplied after the tone freeze, are added under the existing fill rule; earlier tone rows must be unchanged (checked in notebook 06). (b) Consensus_t and consensus_t+1 come from Capital IQ's per-quarter `Final Est.`, which is the last pre-release consensus but carries no date. Before import, 30 random firm-quarters are checked against the history-page consensus as of the last trading day before the release: with 3 or more EPS mismatches, as-of pulls replace `Final Est.` for all quarters before any surprise is computed. Details: tracker Decisions 58 and 59. |
| 14 Dec 2026 | **All-52 analysis added; the confirmatory test is unchanged (logged before any mega-cap outcome data is seen).** The six pilot firms are added back for a pooled all-52 analysis that the write-up presents first. **The confirmatory test of H1–H4 remains the 46-firm sample of section 10**, with the section 7 inference and Holm correction. The all-52 results use the same rules and are labelled as including six firms whose outcomes were analysed in the pilot; they are not an independent test, and the 46-firm result governs any confirmatory claim. Details: tracker Decision 60. |
| 14 Dec 2026 | **Timing rule (11), multi-release 8-Ks (Decision 55, second addendum; before the timing freeze, no price, return, earnings or consensus value seen).** Section 3.3's "today" for a call time is the dateline of the exhibit that states the call time; an exhibit without its own valid dateline uses the first exhibit's. Found on PANW 4 Jun 2018, whose 8-K carries a 1 Jun pre-announcement and the 4 Jun results release; the 1 Jun date had been applied to the 4 Jun call. Single-exhibit filings are unaffected. |
| 14 Dec 2026 | **Tone and timing frozen (Decisions 58 and 61; no price, return, earnings or consensus value seen).** Tone: `unexpected_tone.csv` `5b2cf697b990b26b36995325359906520edc4edf4bd210f9e6a7d86bfc38432e` (2,882 primary Q&A Δs). Timing: `call_timing_06.csv` `a6da1594b1052b9933f7b26ae71af4e21c00ff09651938d9352cde5b0d34a717` (2,665 primary calls with day 0). Every later notebook checks both hashes. |
| 14 Dec 2026 | **Duplicate transcripts (Decision 62; before any tone–outcome statistic).** Two calls of a firm with identical prepared and Q&A word and LM counts are one transcript: the Capital IQ copy is kept, the dataset copy is removed before Δs are computed. Applies to one call (TMO, dataset 9 Sep 2008 = Capital IQ 24 Jul 2008). Primary Δs 2,882 → 2,880. Tone and timing hashes are re-recorded after the rerun. |
| 14 Dec 2026 | **Calls that are not earnings calls (Decision 63; before any tone–outcome statistic).** A dataset call with no 8-K Item 2.02 earnings release that comes fewer than 60 days after the firm's previous call is a mid-quarter update, not an earnings call, and is removed before Δs are computed (notebook 03 lists them; notebook 06 checks every call against the rule). Applies to one call (TXN 8 Dec 2011, Texas Instruments' Q4 2011 mid-quarter update). Primary Δs 2,880 → 2,879. Tone and timing hashes are re-recorded after the rerun. |
| 15 Dec 2026 | **DELL calls before Dell's listing (Decision 64; before any tone–outcome statistic).** Dell Technologies Class C shares listed on 28 Dec 2018; before that the listed Dell equity was the DVMT tracking stock, which tracked VMware. DELL calls dated before 2018-12-28 stay in tone and timing (baselines) but get no return or volatility outcome and are excluded from the confirmatory and all-52 outcome tests. | A tracking stock's return does not measure the reaction to the company's own results. | Imdaad on the decision card, 15 Dec 2026 | Five primary DELL calls (Dec 2017–Nov 2018) leave the outcome tests. |
| 15 Dec 2026 | **Consensus audit, per-metric stamp dates (Decision 59, second addendum, Decision 65; before any tone–outcome statistic).** EPS and revenue history-page entries are each judged by their own stamp date. A value replaces `Final Est.` only if its stamp is present and no later than the release day. An EPS value with no stamp counts as a mismatch; an unreadable date stops. A stamp more than 365 days before the release day is classed as an entry error: the value is not used and not counted as a mismatch (applies to CSCO 2018 Q3, stamped 2008-05-09; recorded date left unchanged). | A history-page value must be shown to predate the release metric by metric; a stale but readable date cannot be a valid pre-release stamp for that quarter, but it does not show that the consensus differs. | Imdaad's review, 15 Dec 2026 | Audit: 1 mismatch (TXN); history-page values used for 28 of 30 audited quarters. |
| 15 Dec 2026 | **Misdated calls corrected (Decision 66; before any tone–outcome statistic).** Three dataset calls with wrong dates (CAT 10 Feb 2011, MS 1 Aug 2014, UNH 15 Jan 2022) are timed from their real Item 2.02 8-Ks (27 Jan 2011, 17 Jul 2014, 19 Jan 2022), listed by accession number in notebook 06; all other rules (3.1–3.4) apply unchanged. | A verifiable date error would otherwise misplace day 0 and every window. | Imdaad on the decision card, 15 Dec 2026 | Three calls move from `timing_ambiguous` to normal timing. |
| 15 Dec 2026 | **Winsorised sensitivity (Decision 67; before any tone–outcome statistic).** Sensitivity 14 is added to the list in section 9 (recorded here; section 9 itself is not edited): outcomes winsorised at the 1st/99th percentiles of each estimation sample. The 30 one-day moves above 25% are kept as they are in the primary models. | Shows whether a few extreme days drive a result without changing real data. | Imdaad on the decision card, 15 Dec 2026 | One added sensitivity. |
| 15 Dec 2026 | **Analysis-variable rules (Decision 68; before any tone–outcome statistic).** (1) Section 5's "full-sample SD" is the confirmatory sample's own: ΔNeg is divided by its SD over the 2,880 primary Q&A Δs (the 0.177 pp figure was the pilot's). (2) Section 4.2 for quarters t+1 with no call in the sample (79): T_release is the first Item 2.02 8-K accepted 45–135 days after quarter t's release, a rule validated against the known releases before use. (3) Sensitivity 13's financials: AXP, BAC, GS, JPM, MA, MS, V. (4) Section 3.4 keeps `timing_ambiguous` calls in H3 and H4; their windows start from the later possible day 0 (first trading day after the call's date) and their SUE price from the earlier one. (5) Spin-offs recorded by Yahoo as splits (RTX, 3 Apr 2020) are undone for the SUE price only. Details: tracker Decision 68. | Fixes items the plan names but does not specify, before any outcome is linked to tone. | Imdaad on the decision card (1–3), 15 Dec 2026; (4)–(5) proposed with notebook 09 | (1) Rescales the coefficient only. (2) Gives SUE_t+1 for 79 calls. (4) Keeps about 214 calls in H3–H4 as the plan intends. |
| 15 Dec 2026 | **Split review and t+1 release rule revised (Decision 69; before any tone–outcome statistic).** (a) Every non-plain Yahoo split ratio is classified from a source before use: spin-offs are undone for the SUE price, real splits are kept (GOOGL's April 2014 Class C dividend is a two-for-one split); an unreviewed ratio stops notebook 09. (b) Decision 68 rule 2 revised: among Item 2.02 8-Ks 45–135 days after quarter t's release, quarter t+1's release is the one closest to its period end plus the firm's median reporting lag for that fiscal quarter, because the first-in-window rule picked mid-quarter updates (95.4% agreement with known releases). Validated leave-one-out against the known releases (stop below 95%); a sensitivity drops the 79 rule-dated SUE_t+1. Details: tracker Decision 69. | Found in Imdaad's review of notebook 09's first run. | Imdaad's review, 15 Dec 2026 | (a) Corrects SUE_t for GOOGL calls before April 2014. (b) Changes T_release, and so SUE_t+1, only where the rules differ among the 79 quarters. |
| 15 Dec 2026 | **Confirmatory-test settings (Decision 70; before any tone–outcome statistic).** (1) The wild cluster bootstrap by company (section 7) keeps the pilot's design (restricted, one Webb weight per company per draw, CR1 t, two-sided) with 9,999 random draws, seed 20261212, p = (1 + exceedances) ÷ 10,000, since 6⁴⁶ draws cannot be enumerated. (2) Locked: Driscoll-Kraay t with t(T − 1) df, two-sided, 95% CIs from t(T − 1), Holm over the four DK p-values; S1/S2 a separate Holm family of two, S1 entering with the larger of its DK and bootstrap p. (3) Sensitivities 15 (no filled calls) and 16 (doubtful-boundary Q&A ineligible) use rebuilt Δs in new columns, each standardised by its own SD with its own rebuilt baseline control; the main regressor is unchanged; the Decision 47 rule is applied to all calls (8 dataset calls plus 1 Capital IQ fill). (4) Run-once guard: a rerun after results were shown needs a typed reason, saved in run_info and logged here; a rerun after a crash before any result is shown is recorded as a technical failure. (5) A power table (section 8) is produced before the test from sample sizes and stated SDs only. Firm-by-firm slopes use companies with ≥ 20 calls. | Fixes, before the run, every choice the pilot settled by enumeration or left implicit. | Imdaad (conditions on the notebook 10 plan), 15 Dec 2026 | None on the frozen hypotheses, models or samples. |
| 15 Dec 2026 | **All-52 analysis settings (Decision 71; before any Stage 7 outcome value for the six pilot firms is computed).** (D1) Primary ΔNeg in all-52 is divided by its SD over the all-52 primary Q&A Δs; each rebuilt or alternative regressor (no-fill, boundary, sensitivities 1 and 3) by its own SD over its own eligible all-52 sample, as notebook 10 does; no 46-firm SD is reused. (D2) The six get the Stage 7 tone rules with no company-specific exclusions (the pilot's Tesla and Amazon rules are not applied); the Decision 47 boundary rule applies mechanically. (D3) The Decision 44a Capital IQ fill rule applies to the six (about 67 calls; Tesla is in the pinned dataset only from 2020). (D4) Consensus: one export per firm with the Decision 59 settings; audit of one seeded random quarter per firm, 0–1 EPS mismatches at 4 dp → `Final Est.`, 2 or more → stop. (D5) Notebook 11 combines the matching 46-firm and six-firm files for analysis variables, tone and call-section scores (each hash-checked), rebuilds the no-fill and boundary Δs across all 52, and runs notebook 10's code unchanged (same inference, Holm, sensitivities, S1/S2, firm-by-firm), once; every table is labelled as including six firms analysed in the pilot, not an independent test, with a 46 vs 52 side-by-side table. (D6) Non-plain split ratios for the six go through the Decision 69 reviewed list. The six are run through notebooks 01–09 in a separate six-firm mode that writes no 46-firm file. | Keeps all-52 a mechanical restatement under the frozen rules, with no new analysis choice made after the 46-firm results were seen. | Imdaad on the decision card and in the thread, 15 Dec 2026 | No change to the confirmatory test or any 46-firm file. |
| 16 Dec 2026 | **Capital IQ legal-notice error found after the confirmatory run; the corrected rerun governs (Decision 72).** Notebook 04 removed only the old Capital IQ notice ("The information in the transcripts (Content)"). Files downloaded in 2026 carry S&P Global's current notice ("These materials have been prepared solely for information purposes…", about 529 words), which was not recognised and stayed inside the last speaker turn of 286 converted files. In the 46-firm data it entered scored text in **31 Capital IQ fill calls** whose last speaker is management (management Q&A unit, 22 firms); about 200 other cases sat in operator or analyst turns, which are never scored. Each affected call's Q&A ΔNeg is changed, and so are the baselines of up to four following calls (at most about 155 of 2,880 primary Δs). Notebook 04 now cuts the notice and stops if notice text remains in any turn. The 46 firms are rerun from notebook 04 to notebook 10 with no other change; notebook 06 allows tone rows to change only for the 22 affected firms (and TXN, Decision 63). | Found when the six firms' overlap test (format check 4) failed for Tesla; traced with notebook 04d (counts only). The 46-firm overlap calls had passed because their last speaker was the operator. A mechanical conversion error unrelated to any outcome. | Imdaad on the decision card, 16 Dec 2026 | **The corrected notebook 10 rerun is the confirmatory result.** The 15 Dec 2026 run is kept unchanged in `outputs_10_confirmatory_test_asrun_2026-12-15/` and both are reported, with this entry. Size and direction known only after the rerun. |
| 16 Dec 2026 | **Corrected confirmatory result (Decision 72a).** Notebook 10 rerun with the reason recorded; 27/27 checks pass. H1 supported (−0.34 pp CAR[0,+1] per 1 SD of ΔNeg; DK p 0.0055, Holm p 0.022; company bootstrap p 0.028). H2, H3 and H4 indeterminate (Holm p 0.49, 0.52, 0.81). The 15 Dec as-run result (H1 −0.37 pp, Holm p 0.019; H2–H4 indeterminate) is kept in `expansion_53_companies/outputs_10_confirmatory_test_asrun_2026-12-15/`. The readings of all four hypotheses are unchanged. |
| 19 Dec 2026 | **Sampling-frame omission found after the confirmatory run (no change to the sample or any result).** A second Capital IQ export, made for Table 1 (notebook 14), lists Wells Fargo & Company (WFC) at US$244.3bn as of 30 Nov 2026, above the US$200bn threshold. WFC is not in the frozen screen (`megacap_screen_2026-11-30.xlsx`, SHA-256 `b2523b8eca02ef98de342e32f5330d50010e9d13bf710901326f7cba4dbcbce1`, 53 firms; criteria "Index Constituents In S&P 500 And Market Capitalization [11/30/2026] ($M) >= 200"). The second export holds exactly the frozen 53 plus WFC, so WFC is the only firm missed. We have not established why. Under Decision 24 the confirmatory sample is the frozen screen, so the sample is not changed and nothing is rerun. WFC is left out of Table 1 so that the table describes the sample analysed. This was found after the notebook 10 results were known, so any later analysis that adds WFC is exploratory. A planned exploratory check will add WFC after the write-up; the confirmatory sample and results are unchanged. | Records an omission in the frozen sampling frame without changing a sample chosen before outcomes were seen | Imdaad, 19 Dec 2026 | None on the confirmatory or all-52 results; one eligible firm (a large bank) is missing from the frame, stated as a limitation in the write-up |

## 12. Changes from v1 (response to a review, 8 Dec 2026)

| Point | Response |
|---|---|
| 1. Call vs release timing | **Accepted.** T_release and T_call are recorded separately; day 0 is set from T_call; the limitation of daily data is stated (3.3). |
| 2. Consensus timing | **Accepted.** Consensus is dated before T_release; the SRW measure is relabelled a time-series surprise that requires redefining H4 (2.2, 4). |
| 3. Conditional sources; unit counts | **Accepted.** Checks A–C gate the freeze; unit counts corrected from ~400 to 332 (2.1). |
| 4. Decision status | **Partly rejected.** Imdaad approved the exploratory pilot directly (Decision 23), so it stands. **Accepted:** the confirmatory sample is now defined, pending approval (10). |
| 5. Inference | **Accepted, with a qualification.** Methods are compared and limitations stated (7). Driscoll-Kraay depends on many periods (~70 here), not many firms, so it stays primary. Overlap is mostly a volatility-window and cross-firm issue rather than a same-firm return issue (7.1). |
| 6. Power | **Accepted.** Labelled illustrative; n_eff reasoning shown; Holm inflation derived (8). |
| 7. Definitions | **Accepted.** CAR, BHAR and RV defined; each control justified; H2 stated as conditional; revenue and profitability marked out of scope (5, 6). |
| Section 10 | **Superseded by Decision 24 (made by Imdaad):** S&P 500 mega-caps (≥ $200bn) from one dated Capital IQ screen, excluding the pilot firms. |
| Path traceability | **Accepted.** The hash, not the path, identifies the input; notebook 04 asserts it (2.1). |

## 13. Changes from v2 (response to a second review, 8 Dec 2026)

| Point | Response |
|---|---|
| 1. Check A conflicts with the freeze | **Accepted.** Check A is now a terms review only; every price download comes after the freeze (2.2). |
| 2. The release still confounds H1 | **Accepted, as a narrower claim.** H1 is now an incremental association conditional on the EPS surprise, revenue surprise and controls; release content stays a stated confounder (3.3). A release-to-call return is **rejected**: both events fall in the same overnight gap, so daily prices cannot measure it. |
| 3. Fallback for missing times | **Accepted.** Rules added (3.4). |
| 4. Confirmatory sample not independent or broad | **Partly accepted.** The claim scope is narrowed to the selected firms' historical calls (10.1, item 6). The sample is held out at the firm level, because all six pilot firms are excluded. Survivorship was already recorded (10.5). |
| Approvals are only draft claims | **Resolved.** Imdaad made Decision 23 (pilot exploratory) and Decision 24 (mega-cap sample) personally in this project on 8 Dec 2026. |
| Screen date | 31 Dec 2026 is in the future. **30 Nov 2026** (the last close before today) is proposed instead. |

## 14. Changes in v3.1 (Imdaad's review, 8 Dec 2026)

| Point | Change |
|---|---|
| Check B pulled data before the freeze | **Accepted.** B1 (before the freeze) checks capability only and retrieves no values. B2 (the three test calls) is the first step after the freeze (2.2). |
| Revenue not covered by Check B | **Accepted.** Revenue fields added to B1, with a fixed fallback: if they fail, the revenue control is dropped and H1 narrows to the EPS surprise only (2.2). |
| "Independent" overstates the separation | **Accepted.** The sample is described as firm-held-out; calendar overlap and common shocks are stated (10.1, item 5). |
