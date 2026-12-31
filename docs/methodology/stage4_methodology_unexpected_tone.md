# Stage 4 methodology: measuring unexpected changes in management tone

> **Wording edited on 31 December 2026, after the analysis.** The names of tools used in drafting, checking and review were removed from this public copy. No hypothesis, rule, number, date or result was changed. SHA-256 of the original: `011e073bcfb8dd28e90fa183cd52e5566e62e1cf2d09f08e95d475699844e2ad`. See the [note on these documents](README.md).

*Version 2, 7 December 2026. Final after review. No code. The implementation brief is not published.*

**Changes from version 1 (after review):** (1) Amazon's whole-call measure is labelled Q&A-only and kept out of cross-company comparisons of pooled whole-call tone; (2) the 400-day strict gap rule is now a required sensitivity check next to the 500-day primary rule; (3) `tone_pct` confirmed as the existing Stage 3 formula, with how it differs from `net_tone`; (4) whole-call eligibility changed: pool all management words and apply the 200-word rule to the pooled total; (5) the counting-noise flag is removed from the first implementation (counts are kept for manual inspection). Optional extras from version 1 (uncertainty Δ, median baseline, 500-word minimum) are dropped from Stage 4.

---

## 0. Summary

For each company, compare each call's negative-word share with the average of the **previous four eligible calls of the same company and the same unit**. The difference, in percentage points, is the unexpected change in negativity (ΔNeg).

- **Primary measure (fixed): ΔNeg in Q&A, using `adj_*`, mean of the previous four eligible calls, 500-day staleness rule.** Companies: MSFT, AAPL, NVDA, AMZN, META.
- **Complement:** ΔTone, using the existing Stage 3 `tone_pct`.
- **Sensitivity:** the same Δs using `adjnq_*`; and the primary sample restricted to baselines within 400 days.
- **Other units:** prepared remarks (MSFT, AAPL, NVDA, META) and a whole-call measure (all management words pooled; all six companies, with Amazon's labelled Q&A-only).
- No standard-deviation scaling, no market data, no regressions in Stage 4.

---

## 1. Economic intuition

- **Markets price expectations.** Stage 3 showed tone *levels* mostly reflect company style. A habitually cautious management tells investors nothing new by being cautious again.
- **The news is the deviation.** What may matter is management sounding *more negative than usual*: the same logic as an earnings surprise (actual minus expected), with management's own recent tone as the "expected" level.
- **Why negativity.** Managers have incentives to sound positive, so positive words are cheap and partly ritual. Negative words are costlier to use and more likely to be informative (Loughran & McDonald, 2011; Tetlock et al., 2008, for news).
- **Why Q&A.** Prepared remarks are scripted and reviewed by lawyers. Q&A is less controlled, so a shift there is more likely to reveal something management did not plan to say.
- **What it could predict (tested in Stage 5, not now).** If investors underreact to soft information, rising negativity could precede lower returns, weaker earnings and higher volatility.

*Background reading (check details before citing): Loughran & McDonald (2011, Journal of Finance); Tetlock, Saar-Tsechansky & Macskassy (2008, Journal of Finance); Feldman, Govindaraj, Livnat & Segal (2010, Review of Accounting Studies) on tone changes in filings; Price, Doran, Peterson & Bliss (2012, Journal of Banking & Finance) on conference-call Q&A tone; Davis, Ge, Matsumoto & Zhang (2015, Review of Accounting Studies) on manager-specific tone.*

---

## 2. Definition

For company *i*, unit *u* and call *t*:

> **ΔX(i,u,t) = X(i,u,t) − mean of X(i,u) over the previous four eligible calls**

- X is `neg_pct` (primary) or `tone_pct` (complement), each in its `adj_` and `adjnq_` version. Δ is in **percentage points**.
- "Previous" means strictly earlier call dates. The current call is never in its own baseline.
- Simple difference, not a percentage change (a percentage change explodes when the baseline is small, and negative shares are under 0.5%).

### The two tone formulas (confirmed from the v4 notebook, Step 6)

- **`tone_pct` = 100 × (pos − neg) ÷ total_words.** NaN only if total_words is 0.
- **`net_tone` = (pos − neg) ÷ (pos + neg).** NaN when pos + neg = 0.

In the `adj_` version, `pos` excludes negated positive words, `neg` excludes "question/questions", and `total_words` is the word count after boilerplate and pleasantries are removed. `adjnq_` is identical except "question/questions" stay in `neg`. No new definition is introduced.

**How they differ.** `net_tone` only looks at the *balance* among sentiment words and is capped at ±1. Because negative words are rare, it is often exactly +1, so it cannot register a change (a call going from 40 positive words to 20, with no negatives, stays at +1). `tone_pct` divides by *all* words, so it is uncapped and reflects how much positive minus negative language there is per 100 words. That makes it suitable for measuring change. `net_tone` stays in the Stage 3 table for description only; no Δ is computed for it.

---

## 3. Decisions on the six questions (final)

### Q1. Measures
- **Primary: ΔNeg** (negative share). Matches the research question ("deterioration"), is supported by the literature, and avoids noise in positive words.
- **Complement: ΔTone** using `tone_pct` (above). If ΔNeg and ΔTone agree, reassuring; if not, the change comes from positive words.
- **Counting noise, explained but not flagged in code yet.** Negative counts per unit are small. Example: 3,000 words at 0.4% is about 12 negative words; chance variation is roughly ±3.5 words (√12), about ±0.12 percentage points. So a ΔNeg of +0.1 pp can be pure chance. The first implementation **keeps the negative-word count and total-word count next to every Δ** so you can judge individual observations by hand.
- **No scaling by company standard deviation.** A standard deviation from four values is unstable and can be near zero by chance. If later regressions need comparable scales, use company fixed effects or a longer window (Stage 5 or later).

### Q2. Baseline and units
- **Mean of the previous four eligible calls**, calculated **separately for each unit**. Four calls ≈ one year, so each fiscal quarter appears once and seasonal patterns balance.
- **Three units:**

| Unit | Companies | Role |
|---|---|---|
| **Q&A** | MSFT, AAPL, NVDA, AMZN, META (Tesla out: unreliable labels) | **Primary, pre-specified** |
| **Prepared remarks** | MSFT, AAPL, NVDA, META (Tesla and Amazon out) | Secondary; prepared-vs-Q&A comparisons |
| **Whole call** | All six. Scope `pooled` for five; **`qa_only` for Amazon** | Secondary; the overall management measure, keeps Tesla in |

- **Whole-call construction:** add up the counts (pos, neg, total words) across the sections used, then divide. Never average two percentages.
- **Amazon's whole-call value is its Q&A only** and is labelled `call_scope = qa_only`. By construction it equals Amazon's Q&A measure. It is **excluded from any cross-company comparison of pooled whole-call tone**; within-Amazon analysis can use it, labelled as Q&A-only.

### Whole-call eligibility (revised, point 4)
**Rule: pool every management word on the call (both sections, whatever their individual length), except Amazon's prepared remarks; the call is eligible if the pooled total is at least 200 adjusted words.**

Reasoning:
- **The 200-word rule exists to protect a *percentage* from being computed on too few words.** For the whole-call measure, the percentage is computed on the pooled total, so that is where the rule belongs.
- **Requiring each section to pass 200 words separately would discard usable calls** (e.g. a 150-word prepared section next to a 4,000-word Q&A) and, worse, would make the result depend on how the call happened to be split.
- **Including short sections keeps the meaning "everything management said on the call".** Dropping a short section changes what the unit covers from call to call; including it does not. Because pooling adds counts, a 150-word section carries 150 words of weight and barely moves a 4,000-word total.
- **Consistent for all companies.** The same rule applies to Tesla (whose labels don't matter once pooled) and to the other four. Amazon is the only exception, by design, because its prepared remarks are excluded for format reasons, not length.
- **Transparency:** each whole-call row records the words contributed by each section, so unusual compositions are visible.

### Q3. Missing quarters and gaps
- Order calls by `call_date`, not fiscal labels. Never impute or carry forward a missing call.
- Baseline = the four most recent earlier **eligible** calls (ineligible calls are skipped).
- **Primary rule (500 days):** the oldest baseline call must be no more than 500 days before the current call. That allows at most one missing or ineligible quarter. If it fails, Δ is missing (reason `stale_baseline`).
- **Strict sensitivity (400 days):** the same Δ, kept only when the oldest baseline call is within 400 days (no skipped quarter). Implemented as a True/False column, so the strict sample is simply a filter on the primary results; the baseline calls are identical.
- Each row records the oldest and most recent baseline dates, the span in days, and days since the previous eligible call.

### Q4. Amazon's prepared remarks
- Excluded from **all** Δs (prepared unit and whole-call unit), with reason `amzn_prepared_excluded`. Rows stay in the table.
- Why: format breaks (IR script only, roughly late 2016 to early 2020) mean Δs across a break measure format, not tone; the 2017–19 units are not management commentary; and 2009–16 negative words ("unfavorable" FX, segment "loss") mechanically track reported numbers the market already has.
- Amazon stays fully in the primary Q&A measure. Its Q&A format is consistent throughout.

### Q5. Warm-up and the 200-word threshold
- **Warm-up:** no Δ until four eligible prior calls exist for that company and unit (reason `warm_up`). No shortened baselines: a one-to-three-call baseline is noisier and would make early Δs systematically more extreme.
- **Section units (Q&A, prepared):** use Stage 3's existing `excluded` flag unchanged. An excluded current unit gets no Δ (reason `excluded_current`). An excluded unit is skipped when building later baselines; it does not reset the warm-up.
- **Whole-call unit:** the pooled 200-word rule above.
- The "question" exclusion does not change word totals, so `adj_*` and `adjnq_*` have identical eligibility (the notebook should assert this).
- Every row is kept, with a `delta_reason` (blank when Δ exists).

### Q6. `adj_*` and `adjnq_*`
- Compute every Δ for both versions using the **same eligible calls and the same baseline calls**, so the score version is the only difference.
- `adj_*` drives all headline tables and charts. `adjnq_*` is reported alongside as sensitivity. Changes in `adjnq` ΔNeg in Q&A partly reflect how many questions were asked or how IR moderated the call, which is why it is the sensitivity measure.
- No Δs for `raw_*`.

---

## 4. Validation in Stage 4 (descriptive only)

| # | Check | What you are looking for |
|---|---|---|
| D1 | Counts of Δ available / missing, by company × unit × reason; also how many primary Δs fail the 400-day strict rule | No unexpected losses; reasons as expected |
| D2 | Distribution of ΔNeg by company: Q&A, prepared, whole call (Amazon's `qa_only` shown separately, not in pooled cross-company summaries) | Centred near zero; no company dominated by one extreme call |
| D3 | ΔNeg over time per company | Plausibility: do spikes line up with known difficult periods (e.g. early 2020; 2022 for Meta and Amazon)? |
| D4 | Top 10 and bottom 10 primary ΔNeg calls, with current and baseline negative counts and word counts | You then read those Q&A sections: would a human agree tone deteriorated, or is it one word, a topic (litigation, FX) or a format change? |
| D5 | ΔNeg(adj) vs ΔNeg(adjnq): correlation by unit and overlap of the top-10 lists | How much the "question" exclusion changes the Δ |
| D6 | Primary results with the 500-day rule vs the 400-day strict rule | Whether gaps are driving anything |
| D7 | Correlation of Q&A ΔNeg with prepared ΔNeg within the same call (MSFT, AAPL, NVDA, META) | Do the sections move together, or does Q&A carry separate information? |

---

## 5. Limitations and potential biases

**Most important (for Stage 5):**
1. **Tone may simply reflect the results.** The press release comes before the call. Bad results mean more negative words, so ΔNeg may repeat the earnings surprise, which the market prices immediately. Stage 5 must control for the earnings surprise (actual vs consensus EPS) to claim *incremental* information. This is the biggest threat to the project's claim.
2. **Common shocks.** In early 2020 every company's tone worsened together; that is macro, not company news. Handle in Stage 5 (time effects or comparison with the cross-company average).
3. **Small, unrepresentative sample.** Six mega-cap, tech-heavy companies chosen for their size today (survivorship and look-ahead in selection). Roughly 300 primary Δs, correlated within company. Stage 4 is descriptive.

**Measurement:**
4. **Counting noise** (Q1).
5. **Dictionary limits:** no context ("decline in costs" counts as negative); negation handled crudely and only for positive words.
6. **Topic mix:** litigation, regulation or FX-heavy calls score more negative without more pessimism about the business.
7. **Management changes:** a new CEO or CFO changes style; the Δ around the change partly measures the person (Davis et al., 2015).
8. **Format changes:** Amazon and Tesla handled; other undetected changes may exist (D4 is the check).
9. **Mechanical mean reversion:** a very negative call enters the next four baselines, so following calls tend to show negative Δs. Expected, not a finding.

**Research process:**
10. **Researcher look-ahead:** the Amazon flag and question exclusion were set after reading the sample. Acceptable for cleaning; rules are now frozen before any market data is seen.
11. **Multiple testing:** the primary measure is fixed now; everything else is labelled secondary or sensitivity.

---

## 6. Scope of Stage 4

**In scope:** ΔNeg and ΔTone, `adj_*` and `adjnq_*`, three units, 500-day rule plus 400-day flag, warm-up and exclusion handling, checks D1–D7.

**Deferred to Stage 5 or later:** market data and returns/volatility windows; earnings-surprise control; common-shock adjustment; scaling; management-change flags; a counting-noise flag; printing the specific negative words behind each Δ.

---

## 7. Agreed decisions

1. Primary measure = ΔNeg, Q&A, `adj_*`, mean of the previous four eligible calls, 500-day rule. **Fixed.**
2. Complement = ΔTone using the existing `tone_pct` = 100 × (pos − neg) ÷ total_words. No Δ for net tone.
3. Units: Q&A, prepared, whole call. Whole call pools all management words; eligible if pooled ≥ 200 adjusted words.
4. Amazon prepared remarks excluded from all Δs; Amazon's whole-call row is labelled `qa_only` and kept out of pooled cross-company comparisons.
5. Gaps: order by date, no imputation, 500-day rule (primary), 400-day strict sensitivity.
6. Warm-up of four eligible calls; excluded units get no Δ and are skipped in baselines.
7. `adj_*` primary, `adjnq_*` sensitivity, same eligibility and baselines.
8. No standard-deviation scaling and no noise flag in the first implementation; counts kept for inspection.
