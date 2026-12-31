# Addendum A1 to the Stage 5 pre-registration: two pilot-motivated secondary questions for the mega-cap sample (APPROVED 12 Dec 2026)

> **Wording edited on 31 December 2026, after the analysis.** The names of tools used in drafting, checking and review were removed from this public copy. No hypothesis, rule, number, date or result was changed. SHA-256 of the original: `7f0dbc2054261e06242f9b77c3f822bdd3c991691e19fbab0d4e550943a34bfe`. See the [note on these documents](README.md).

*Drafted 12 Dec 2026 after a review of the pilot results. Status: **approved by Imdaad on 12 Dec 2026 (S2 on H1 only)**, logged in section 11 of `docs/stage5_preregistration_v3.1_FROZEN.md`. Frozen from approval: any later change goes in the deviations log. No mega-cap transcript, tone or outcome data has been processed or inspected.*

## 0. Boundary with the frozen plan

- **H1–H4 are unchanged.** Their models, inference, sensitivities and Holm family (sections 5–10) stay exactly as frozen. Nothing in this addendum enters that family or changes how H1–H4 are reported.
- **S1 and S2 are secondary and pilot-motivated.** They were added **after** the pilot outcomes were seen (Decision 38) and must always be presented that way, never as original hypotheses.
- **What motivated them.** Two pilot results: H2 excluding 2008–10 (b = −1.65 pp per SD, p = 0.011, uncorrected, 1 of 38 sensitivities) and NVIDIA's firm-level H1 slope (+1.42 pp, p = 0.037, 1 of 20 firm slopes). The pilot motivates the questions. It does not confirm them, and the pilot firms are not in the mega-cap sample.
- **No NVIDIA-specific test.** NVIDIA is a pilot firm and is not in the mega-cap sample. S2 asks the general question.

## 1. Questions

| | Question | Outcome | Null | Direction |
|---|---|---|---|---|
| **S1** | Does the H2 tone slope differ between calls in 2008–10 and calls in other years? | CAR[+2,+60] given CAR[0,+1] (H2 as frozen) | The interaction d = 0 | Two-sided. The pilot suggests the slope is more negative outside 2008–10, but no direction is assumed. |
| **S2** | Do H1 tone slopes vary across companies? | CAR[0,+1] (H1 as frozen) | All company slopes are equal | Omnibus; no single company is tested |

**Why S2 covers H1 only.** H1 is where the pilot's company difference appeared. Extending S2 to H2–H4 would add three more tests on the same small secondary budget. Imdaad chose H1 only at approval.

## 2. Models

**Shared rules for S1 and S2:**
- Same estimation sample, controls, company fixed effects, outcome construction and ΔNeg standardisation as the corresponding confirmatory H-model (H2 for S1, H1 for S2).
- No sensitivities are run for S1 or S2.

**S1 (period interaction):**

`CAR[+2,+60] = b·ΔNeg + d·(ΔNeg × P) + c·P + H2 controls (incl. CAR[0,+1]) + company FE + e`

- `P` = 1 if the calendar year of the call date is 2008, 2009 or 2010. This is the same rule as the registered sensitivity 4 (`s_excl_2008_10`).
- **Test:** d = 0.
- **Context only, not tests:** the period-specific slopes, b for other years and b + d for 2008–10, each with a 95% CI.
- **Reporting rule:** a difference is claimed only if the test of d supports it. One period being significant and the other not is not evidence of a difference.

**S2 (company heterogeneity):**

`CAR[0,+1] = b·ΔNeg + Σ_g d_g·(ΔNeg × firm_g) + H1 controls + company FE + e`

- One interaction per company except a reference company, the one with the most Δ calls.
- **Test:** all d_g = 0, a joint test with G − 1 restrictions.
- **Who is included:** companies with **≥ 20** Δ calls in the H1 sample. Companies with fewer stay in the model, but share the common slope b.
- **Secondary display, labelled as such:** company-specific slopes with 95% CIs from firm-by-firm Newey-West regressions, as in notebook 06. Also reported, without a test:
  - Cochran's Q and I² across those firm estimates, as a descriptive measure of heterogeneity;
  - the number of firms whose own 95% CI excludes 0, set against the number expected by chance (5% of firms).

## 3. Inference

| | Primary test | Required check | Why |
|---|---|---|---|
| S1 | Driscoll-Kraay t-test on d (Bartlett kernel, 4 lags, small-sample factor and t(T−1) as in the Decision 37 entry) | Restricted wild cluster bootstrap by calendar quarter (Rademacher weights, B = 9,999, seed 20261212) | The interaction is identified only by the 12 quarters of 2008–10. Driscoll-Kraay standard errors from 12 effective periods may be too small. |
| S2 | Wald statistic for the G − 1 interactions (HC1 covariance), with its p-value from a restricted wild cluster bootstrap by calendar quarter (common slope imposed; Rademacher, B = 9,999, seed 20261212) | none | With about 40 restrictions and 74 quarters, a Driscoll-Kraay or clustered Wald test has a poorly estimated covariance matrix and over-rejects. The bootstrap gives the reference distribution. Resampling whole quarters keeps the common shocks across firms; serial dependence in CAR[0,+1] residuals is close to zero (section 8.1). |

**When S1 counts as supported:** both the Driscoll-Kraay p-value and the bootstrap p-value fall below the Holm threshold.

## 4. Multiplicity

- **Separate family.** S1 and S2 form their own **secondary family of two tests, Holm at α = 0.05**: the smaller p is compared with 0.025, the larger with 0.05.
- **No effect on H1–H4.** This family does not alter the H1–H4 family or its thresholds. The write-up reports both families, and gives unadjusted and Holm-adjusted p-values for S1 and S2.
- **If one test drops out:** if S1 cannot be run under the feasibility rule (section 5), S2 is tested alone at α = 0.05, and this is reported.

## 5. Feasibility: does the mega-cap sample span 2008–10?

**What the screen shows** (`data/megacap_screen_2026-11-30.xlsx`, 47 non-pilot firms):

| Group | Firms | Implication |
|---|---|---|
| Not public, or a different listed entity, in 2008–10 | AbbVie (2013), Palantir (2020), Palo Alto Networks (2012), CrowdStrike (2019), Arista (2014), GE Vernova (2024); Dell Technologies and Linde plc (current entities from 2018) | No 2008–10 calls |
| Partial: listed in or near the period | Visa (IPO Mar 2008), Philip Morris International (spun off Mar 2008), Broadcom/Avago (IPO Aug 2009) | The four-call warm-up means their first Δ falls in 2009–10 |
| No earnings calls | Berkshire Hathaway | Drops out entirely |
| Uncertain ticker history | RTX (UTX before 2020) | Depends on how the transcript dataset labels symbols |
| The rest | about 33 firms | Up to 12 Δ calls each in 2008–10 if the transcript coverage is complete |

**Expected size:** about 330–420 Δ calls in 2008–10, roughly 12–14% of an expected 2,500–3,300. This assumes complete coverage. In the pilot, coverage was patchy for some firms: META is present only from 2013, and TSLA only from 2020.

**This has to be checked, not assumed.** I can't reach the Hugging Face dataset from here. One metadata-only cell for Imdaad to run is below. It reads symbol and call date only: no text, tone or outcomes, so it is allowed before approval.

```python
from datasets import load_dataset
import pandas as pd
DATASET_ID, REV = "zcyeee/sp500-earnings-call-turns", "4d654ea"
TICKERS = ["GOOGL","GOOG","AVGO","LLY","WMT","JPM","V","MU","AMD","XOM","JNJ","MA","ABBV","COST","CVX","KO",
           "PLTR","PG","CSCO","HD","MRK","ORCL","GE","BAC","PANW","UNH","INTC","PM","MS","RTX","UTX","AMAT","CAT",
           "TXN","TMO","NFLX","AMGN","GS","LRCX","LIN","PX","CRWD","IBM","ANET","DIS","GILD","AXP","DELL","GEV","BRK.B","BRK.A"]
meta = load_dataset(DATASET_ID, revision=REV, split="train").select_columns(["symbol","date"]).to_pandas()
meta = meta[meta["symbol"].isin(TICKERS)]
meta["year"] = pd.to_datetime(meta["date"], errors="coerce").dt.year
tab = meta.pivot_table(index="symbol", columns="year", values="date", aggfunc="count", fill_value=0)
print(tab.loc[:, 2006:2011])
print("Firms with >= 1 call in each of 2007-2010:", int((tab.loc[:, 2007:2010] > 0).all(axis=1).sum()))
print("Calls dated 2008-2010:", int(tab.loc[:, 2008:2010].sum().sum()))
print("Tickers not found:", sorted(set(TICKERS) - set(meta["symbol"])))
```

**Pre-specified feasibility rule for S1**, applied after Stage 3–4 has run on the mega-cap sample and before any outcome is linked:
- S1 is tested only if 2008–10 contributes **≥ 200 Δ calls from ≥ 20 firms** in the H2 sample.
- Otherwise S1 is reported as "not testable" and the family reduces to S2.

The rule is fixed now, so the decision can't depend on results.

## 6. Updated power plan (illustrative; replaces the section 8 and 10.3 numbers for planning)

### 6.1 Inputs

- **Outcome SDs come from the pilot.** That is outside the mega-cap sample at the firm level (all pilot firms are excluded), so it serves as the "external" source section 8 asked for. Using outcome SDs, not tone–outcome estimates, does not use the pilot's tone results.
  - The SDs are CAR[0,+1] 8.2%, CAR[+2,+60] 11.3%, log RV ratio 0.40 and SUE_t+1 0.18% of price.
  - Residual SDs after the controls (pilot R²): 7.8%, 10.9%, 0.24 and 0.17%.
- **Mega-cap tech is probably more volatile than the average mega-cap,** so these inputs are likely conservative.
- **Design effect.** DE = 1 means effectively independent observations. DE = 2 allows for common shocks within a quarter and for overlapping baselines. A VIF of 1.1 accounts for ΔNeg's correlation with its baseline (−0.29).
- **Test settings:** α two-sided, 80% power.

### 6.2 H1–H4 main effects (per 1 SD of ΔNeg)

Holm's first step (α = 0.0125) is shown, with α = 0.05 in brackets.

| n | DE | H1 CAR[0,+1] | H2 CAR[+2,+60] | H3 vol ratio | H4 SUE_t+1 |
|---|---|---|---|---|---|
| 3,000 | 1 | 0.50 pp (0.42) | 0.70 pp (0.59) | 1.5% (1.3%) | 1.1 bp (0.9) |
| 3,000 | 2 | 0.70 pp (0.59) | 0.99 pp (0.83) | 2.2% (1.8%) | 1.6 bp (1.3) |
| 2,500 | 2 | 0.77 pp (0.65) | 1.08 pp (0.91) | 2.4% (2.0%) | 1.7 bp (1.4) |

**Correction to section 10.3:**
- 10.3 quoted MDEs of 0.26 pp for H1 and 0.56 pp for H2, using a 5% SD and no Holm adjustment.
- With the realised volatility and Holm, the MDE is about **0.5–0.8 pp for H1** and **0.7–1.1 pp for H2**.
- The confirmatory sample can still detect effects about half the size of the pilot's bounds, which is a meaningful improvement.

### 6.3 S1: H2 × 2008–10 interaction (α = 0.025, Holm's first step of 2)

MDE for the **difference** between the two period slopes:

| Δ calls in 2008–10 (n ≈ 3,000) | DE = 1 | DE = 2 | DE = 4 |
|---|---|---|---|
| 250 | 2.3 pp | 3.3 pp | 4.7 pp |
| 350 | 2.0 pp | 2.8 pp | 4.0 pp |
| 450 | 1.8 pp | 2.6 pp | 3.6 pp |

**What this means:**
- **S1 is weak by design.** Only about 12% of calls fall in the period, and all of them come from 12 quarters in which firms share the crisis and the rebound. So the realistic design effect is above 1, perhaps well above.
- **The test can detect only a large period difference,** at least about 2–4 pp per SD over three months.
- **A non-significant S1 will be indeterminate,** not evidence that the slopes are equal.
- **I did not convert the pilot result into a target effect.** That would need the pilot's period difference, a new tone statistic. Effects selected because they looked significant are also typically overestimated.

### 6.4 S2: company heterogeneity in H1 (α = 0.025)

- **Setup:** about 40–46 companies, so 39–45 restrictions.
- **MDE:** 80% power is reached when the true company slopes have an SD (τ) of about **0.9 pp per SD of ΔNeg with DE = 1, and 1.2–1.3 pp with DE = 2**.
- **Meaning:** S2 can detect heterogeneity only if company slopes typically differ by about 1 pp or more around the average. Smaller differences, which are plausible, would go undetected.

### 6.5 Planning takeaway

- **The main effects are reasonably powered.**
- **S1 and S2 are only powered for large effects.** They are worth registering, because doing so is cheap and makes any later claim honest, but they should be expected to be indeterminate.
- **More power for S1 needs more crisis-era calls,** for example by adding firms that were large in 2007 (the 10.5 optional screen). That would change the sample and would need its own decision. I do not recommend it now.

## 7. Proposed section 11 log entry (one row, on approval)

> **12 Dec 2026, Addendum A1 (pilot-motivated secondary questions for the mega-cap sample).** S1: H2 tone slope × 2008–10 interaction (one planned test; period slopes as context). S2: omnibus test of company heterogeneity in H1 slopes (no company-specific test). Models, inference (S1 Driscoll-Kraay plus a quarter wild bootstrap check; S2 bootstrap Wald by quarter), feasibility rule (S1 needs ≥ 200 2008–10 Δ calls from ≥ 20 firms) and multiplicity (separate Holm family of two) as in `docs/stage5_megacap_addendum_A1.md`. Registered after the pilot outcomes and before any mega-cap tone or outcome data. H1–H4 unchanged. Power plan updated with outcome SDs from the pilot firms (held out of the mega-cap sample).
