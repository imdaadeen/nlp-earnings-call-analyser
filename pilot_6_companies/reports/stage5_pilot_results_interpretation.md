# Stage 5 pilot results: interpretation and limitations (FINAL, pilot closed 12 Dec 2026)

*Drafted 12 Dec 2026 by Claude; revised after ChatGPT's review and Imdaad's comments. **Run of record:** the single notebook 06 run (Colab, 12 Dec 2026, 20:55:47–20:55:51 UTC, 16 of 16 checks). Run info: `outputs_06_hypothesis_tests/run_info_06.csv`, SHA-256 `ebab16d7aabf8757471c0edcc294e2bf99f37d56a62d9d820a7720d91318127b` (Decision 38). No other notebook run was made. **Only the bootstrap tie-counting was corrected afterwards.** Claude recomputed the wild-bootstrap p-values with the corrected code, notebook SHA-256 `4c1d153a98b3d86fbb28901262caefbd82b1e3351ba53f5092cb4d5079fd4b00`, on the same frozen inputs and with the same library versions as Colab. Output: `outputs_06_hypothesis_tests/bootstrap_correction_2026-12-12/corrected_bootstrap_p_06.csv`, SHA-256 `e6f6797745257c1f141554671bf7ab5f027a36125702470fba918b803e5c7dc3`. Recompute run info: `run_info_06_bootstrap_recompute.csv`, SHA-256 `48b1eb387ed3132a93efb76e165b9c22a986eb966d918bc2d0be1446ba0b2a18`. The tone models were not rerun as a new test. Every estimate, standard error and non-bootstrap p-value comes from the run of record, and the recompute reproduced them exactly. The pilot is exploratory (Decision 23): nothing below is a confirmed finding. Skills used: statsmodels, data:statistical-analysis, scientific-critical-thinking.*

## 1. Headline

**In the five-company pilot, unexpected Q&A negativity (ΔNeg) shows no detectable association with any of the four pre-registered outcomes.** All four slopes are close to zero. All four Holm-adjusted p-values are 1.00. The three inference methods agree, with every p-value above 0.58. This does **not** show that there is no relationship. For H1, H3 and H4, in this model and pilot sample, the 95% intervals exclude large effects in the predicted direction. For H2 the interval still includes effects an investor would care about.

## 2. Primary results (pre-registered specification, n = 325, 74 quarters)

Effect = change in the outcome for a call whose ΔNeg is 1 SD (0.177 pp) more negative than its baseline.

| | Outcome | Predicted | b per 1 SD | 95% CI (Driscoll-Kraay) | p (DK) | p (Holm) | p (quarter cluster) | p (wild bootstrap, corrected)* |
|---|---|---|---|---|---|---|---|---|
| H1 | CAR[0,+1] | − | +0.14 pp | −0.76 to +1.03 pp | 0.76 | 1.00 | 0.75 | 0.852 |
| H2 | CAR[+2,+60] given CAR[0,+1] | − | +0.00 pp | −1.95 to +1.95 pp | 1.00 | 1.00 | 1.00 | 0.999 |
| H3 | log RV ratio | + | +0.6% | −2.2% to +3.5% (vol ratio) | 0.68 | 1.00 | 0.66 | 0.647 |
| H4 | SUE next quarter | − | −0.8 bp of price | −3.8 to +2.2 bp | 0.62 | 1.00 | 0.63 | 0.589 |
| H2 unconditional (secondary) | CAR[+2,+60] | − | +0.02 pp | −2.03 to +2.07 pp | 0.98 | n/a | 0.98 | 0.949 |

*Corrected code (Decision 38). The run's saved file has 0.851, 0.998, 0.646, 0.588 and 0.948. The difference comes from six exactly tied draws out of 7,776, which floating-point noise had dropped.

**Design sanity check (not a tone result):** the EPS surprise has a positive coefficient on CAR[0,+1] (t = 4.4). That is consistent with the expected earnings-response pattern. It does not establish the model's general power or validity for detecting a tone effect.

## 3. What the 95% intervals exclude (economic significance)

All bounds apply to the pre-registered model and the pilot sample only. They are per 1 SD of ΔNeg, compared with each outcome's own spread across the 325 calls.

| | The 95% interval excludes effects more extreme than | As a share of the outcome's SD |
|---|---|---|
| H1 | −0.76 pp over two days | 0.09 SD (outcome SD 8.2%) |
| H2 | −1.95 pp over ~3 months | 0.17 SD (outcome SD 11.3%) |
| H3 | +3.5% higher volatility ratio | 0.09 SD in log units (outcome SD 0.40) |
| H4 | −3.8 bp of price | 0.21 SD (outcome SD 18 bp) |

**Reading:**
- **H1 and H3:** the 95% interval excludes two-day effects more negative than about −0.76 pp per SD, and volatility-ratio increases above about 3.5% per SD. Effects inside the interval are small next to the typical 8% earnings-day move.
- **H2:** the 95% interval includes a drift of about −2 pp per quarter per SD, which would matter to a portfolio. The pilot's answer here is "we don't know".
- **H4:** the 95% interval excludes effects more negative than about −3.8 bp of price, about 0.2 SD of the next quarter's surprise.

**Power assumption to correct.** Section 8 assumed an SD of about 5% for CAR[0,+1]. The pilot's realised SD is 8.2%. Rough scaling (0.158 SD-units × 8.2%) suggests the pilot MDE for H1 was about 1.3 pp per SD, not 0.8 pp. No power simulation was run, and the exact figure depends on the full model and the inference method. The CAR[+2,+60] assumption of 11% matches the realised 11.3%. The planned confirmatory power analysis still uses outcome variability from outside the confirmatory sample. Addendum A1 section 6 uses the pilot firms' SDs, because those firms are held out of the mega-cap sample. A full simulation with the real ΔNeg structure remains section 8's requirement before the confirmatory run.

## 4. Inference set and firm-by-firm results

- **Methods agree:** Driscoll-Kraay, quarter clustering and the wild bootstrap are on the same side of 5% for all four hypotheses.
- **Firm-by-firm (descriptive, forest plot).** 20 firm-level slopes; one has p < 0.05.
  - That slope is **NVIDIA in H1: +1.42 pp per SD (p = 0.037)**, the opposite sign to the prediction. The other four firms' H1 slopes are negative (−0.3 to −0.7 pp), none significant.
  - About one p < 0.05 result would be expected across 20 tests under the global null of no effect in any firm.
  - Pattern worth noting: NVIDIA's positive slope offsets the other firms' small negative slopes, so the pooled H1 estimate is about zero. NVIDIA also supplied 9 of the 20 most extreme ΔNeg values in Stage 4. **Exploratory only, no correction applied.**

## 5. Robustness (section 9 sensitivities, DK, no multiplicity correction)

- **37 of 38 sensitivity models are non-significant.** The one exception: **H2 excluding 2008–10 (sensitivity 4): b = −1.65 pp per SD, 95% CI −2.90 to −0.39, p = 0.011, n = 279.**
  - Treat it as exploratory. Among 38 tests at 5%, about 2 false positives are expected. A Bonferroni adjustment over 38 tests gives p ≈ 0.42.
  - A possible, **untested** reading: the predicted negative drift may exist outside the crisis years and be cancelled in the full sample by 2008–10, when gloomy calls were followed by the 2009 rebound (46 calls, from AAPL, AMZN, MSFT and NVDA).
  - The pilot did **not** estimate the H2 slope within 2008–10, so this cancellation idea is unverified. Whether the slopes differ is what the planned S1 interaction test will assess.
  - It cannot be reported as a pilot finding. What it motivates is a different question: **does the H2 association differ between 2008–10 and other years?** That question asks whether the slopes differ. It does not ask whether one subgroup is significant and the other is not. It is now pre-registered for the mega-cap sample as secondary question S1 (Addendum A1, approved 12 Dec 2026, Decision 39), and is always presented as secondary and pilot-motivated.
- **Signs vary, sizes stay small.**
  - H1 ranges from −0.56 to +0.43 pp across sensitivities, and H3 from −0.8% to +1.9%.
  - The "ratio to primary" column is meaningless for H2, whose primary estimate is about 0.
- **Not applicable or identical:** sensitivity 12 equals the primary, because no calls are flagged `timing_inferred`. Sensitivity 13 does not apply, because the pilot has no financials.

## 6. Other observation (exploratory, disclosed)

- **The control result:** in the H1 model, the baseline negativity *level* (`adj_neg_pct_base`, a control) has a negative coefficient: −5.7 pp of CAR[0,+1] per 1 pp of baseline negativity, p = 0.03 (DK).
- **Why it is not evidence:**
  - It is a control, not a hypothesis.
  - It was not corrected for multiplicity.
  - It was already seen in the stand-in test run (disclosed in the Decision 37 log entry).
- **What it suggests:** persistent tone may carry more information than the change. That fits L4: ΔNeg mean-reverts against its baseline.
- **Status:** a candidate exploratory question, not a result.

## 7. Limitations

1. **Exploratory pilot (Decision 23):** ΔNeg on these five firms was inspected in Stage 4, and n = 325 has low power, especially for H2.
2. **Five firms, all today's mega-caps:** a survivorship-selected sample (L6, 10.5). Firm-clustered inference rests on 5 clusters. Firm-level heterogeneity, such as NVIDIA, can cancel out in the pooled estimate.
3. **Consensus timing:**
   - `Final Est.` was checked point-in-time for only 10 randomly chosen quarters, all of which passed. The 95% upper bound on the failure rate is about 26%.
   - The adviser accepted this limitation for the pilot (section 11 log, 12 Dec 2026), and it will be disclosed in the write-up. The series is described as "checked for 10 randomly chosen quarters", not as confirmed point-in-time data.
   - **Likely direction of the bias.** If some values include estimates revised after the release, those revisions were made with the actual result known, so they would probably move the consensus toward the actual. SUE would then be pulled toward zero. That is likely, not guaranteed. The effect on the tone coefficient is less clear: a weaker SUE control absorbs less of the earnings news, and H4's outcome becomes noisier.
   - **Planned improvement for scale-up:** an "as of the trading day before each release" pull through the Capital IQ Excel plug-in.
4. **Release and call share day 0** for almost all calls. H1 is an incremental association, conditional on the EPS and revenue surprises. Guidance and other release content remain omitted confounders.
5. **Measurement noise in ΔNeg:**
   - The dictionary counts are sparse: 20% of units have ≤ 5 negative words.
   - The baseline is a four-call mean.
   - Under classical-error assumptions, measurement noise can attenuate slopes toward zero, so a true effect could look smaller than it is. Excluding sparse units (sensitivity 5) did not change H1, but it is a partial check only.
6. **Dependence:** the volatility windows and ΔNeg baselines overlap across quarters. Driscoll-Kraay handles this asymptotically with 74 quarters, but averages only 4–5 firms per quarter.
7. **Many secondary tests:** there are 38 sensitivities and 20 firm slopes, none corrected. Isolated significant results among them are expected by chance.
8. **Dictionary measure only:** a null for LM-dictionary negativity does not exclude information in tone that other methods might capture, such as transformer models like FinBERT, which are planned for a later stage.

## 8. Recommended next steps

**Archive (closing the pilot)**
- This note, the run-of-record files in `outputs_06_hypothesis_tests/` and the bootstrap correction folder are archived with their hashes (tracker Decision 40).

**Already agreed (Addendum A1, frozen 12 Dec 2026, Decision 39; unchanged by this note)**
- **S1, secondary and pilot-motivated:** does the H2 association differ between 2008–10 and other years? It is one planned interaction test.
  - **Feasibility rule:** S1 proceeds only if, after each company's four-call baseline warm-up and the other frozen eligibility rules, the mega-cap H2 sample has at least 200 usable calls dated 2008–10 from at least 20 companies.
  - **Evidence so far:** the metadata check found 394 calls dated 2008–10, and about 250–280 usable calls are expected. This is feasibility evidence, not a test result.
- **S2, secondary and pilot-motivated:** one omnibus test of whether H1 tone slopes vary across companies.
- **Exploratory unless separately pre-registered:** company-specific estimates, heterogeneity in H2–H4, and any claim about NVIDIA.

**Preparation for the mega-cap data pull (not pilot findings)**
- **Coverage gaps** are logged, not filled. Examples: UNH has no calls in 2006–11; LRCX has none before 2011, NFLX none before 2010 and MS none before 2009; several firms dip in 2010. Details are in `docs/megacap_coverage_check_2026-12-12.md`.
- **SEC CIK verification** is required before inclusion for Dell (pre-2013 calls are probably the old Dell Inc.), RTX (Raytheon or United Technologies history) and Broadcom/AVGO records from before its 2009 IPO.

**Can wait (exploratory notebook 07, labelled as such)**
- Leave-one-firm-out estimates (single-company influence).
- Equivalence-style bounds, formalising section 3.
- ΔTone, prepared and whole-call units.
- Baseline level versus change.

**Before the confirmatory run**
- The section 8 power simulation with external outcome SDs.
- The as-of consensus pull through the Capital IQ plug-in.
