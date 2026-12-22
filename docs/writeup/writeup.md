# Gloomier than usual: negative tone in earnings calls and what followed for US mega cap stocks

Final version, 20 December 2026; updated 21 December 2026 with the Wells Fargo check (section 8).

## 0. Key findings

This note studies 52 US mega caps and asks whether a management Q&A that is more negative than the firm’s own recent calls goes with the share price reaction, and with what follows. Across all 52 firms, a descriptive analysis that includes the 6 pilot firms, a Q&A one standard deviation more negative than usual goes with a two day abnormal return 0.28 pp lower, beyond what the earnings and revenue surprises explain, but the estimate is not significant after adjustment (Holm p 0.060). The note’s claims rest on the preregistered test on the 46 firms held out from method development, where the estimate is −0.34 pp (95% CI −0.59 to −0.10; Holm p 0.022). The tests of drift over the next three months, of volatility and of next quarter’s earnings surprise are indeterminate: they neither support nor rule out an effect.

- **Design.** Hypotheses, model and sample rule were frozen before any share price or earnings data were downloaded. The 6 firms used to develop the method were held out, and the test ran on the other 46 (2,660 calls, 2007 to 2025), with Holm’s adjustment across four outcomes.
- **Size.** −0.34 pp is about 5% of the standard deviation of the two day abnormal return (6.46%). It shows up across thousands of calls, not in a single one, and whether it could be traded was not tested.
- **Limits.** One of four hypotheses is supported. The sign holds under all 17 prespecified checks, but significance after adjustment depends partly on treating “question” as neutral and on any one of three companies, so the result is moderately robust. It is an association: with daily prices, the reaction to the Q&A cannot be separated from the reaction to the release.

![Figure 1. H1 in the pilot, all 52 firms and the 46 held-out firms](../../expansion_53_companies/outputs_15_figure1/fig1_h1_three_samples_15.png)

Figure 1. The two day association in the pilot, all 52 firms and the 46 held-out firms. Points are H1 slopes (two day abnormal return per one SD of ΔNeg, in pp); bars are 95% Driscoll–Kraay intervals; Holm p on the right. Each slope is per SD of its own sample’s ΔNeg. The pilot (5 firms, 325 calls) is exploratory and ran an earlier version of the pipeline, and all 52 includes both the pilot firms and the 46, so the three rows are not independent[^1].

**What this means for an analyst.** An unusually negative Q&A is a reason to go back to the transcript and read what management was asked, not a standalone trading signal.

## 1. Introduction

Analysts listen closely to how management answers their questions. The quarterly financials are typically released prior to the call dates, but the Q&A is where analysts push on what the earnings leave out, and where management answers with less of a script than in the prepared remarks. If management sounds gloomier than usual when they answer, that may convey to the market what the reported results do not.

This note measures that with a word count. For each call it takes the share of management’s Q&A words that are negative in the Loughran–McDonald financial dictionary and compares it with the same firm’s previous four eligible earnings calls. Each firm has its own baseline tone, and some managements always use more negative words than others (section 4), so the measure, ΔNeg, is the change against the firm’s own recent calls rather than the level.

The question is the one an analyst would ask after an unusually downbeat call. Does a ‘gloomier than usual’ Q&A go with a weaker share price reaction over the next two days, once the earnings and revenue surprises are accounted for? And does it say anything about what comes after: drift over the following three months, a change in volatility, or next quarter’s earnings surprise?

Earlier studies find that call tone, and changes in it, go with returns around the announcement in broad samples of US firms (section 2). This note tests the idea on the largest and most closely followed US companies, where information should be priced fastest, under a design written down before any share price or earnings data had been downloaded (section 5). Six firms were used to develop the method and are held out of the test, which runs on the other 46 S&P 500 mega caps (2,660 calls from 2007 to 2025 for the two day test). Every rule, exclusion and correction is logged, including a pilot that supported none of the hypotheses and an error that forced a rerun.

The four questions and their answers, from the test on the 46 firms:

- H1, the two day reaction: supported. A Q&A one standard deviation gloomier than usual goes with a two day abnormal return 0.34 pp lower (95% CI −0.59 to −0.10; Holm p 0.022).
- H2, drift over days +2 to +60: indeterminate.
- H3, a change in volatility: indeterminate.
- H4, next quarter’s earnings surprise: indeterminate.

Across all 52 firms, including the six pilot firms, the two day estimate has the same sign but is weaker and not significant after adjustment (−0.28 pp; Holm p 0.060). That analysis is descriptive.

The results are associations, not causes: with daily prices, the reaction to the Q&A cannot be separated from the reaction to the release. They cover US mega caps (US$200bn or more) only, and the measure counts words rather than reading them. Section 11 sets out these limits.

## 2. What earlier work found

**Word lists built for finance.** Early studies in finance borrowed general purpose word lists. [Loughran and McDonald (2011)](https://doi.org/10.1111/j.1540-6261.2010.01625.x) showed why that misleads. In 50,115 annual reports (10Ks) filed from 1994 to 2008, almost three quarters (73.8%) of the negative words counted by the Harvard General Inquirer list were words such as *tax*, *cost*, *capital*, *liability* and *foreign*, which are usually not negative in a financial context. With simple word counts, their own negative list was significantly related to returns around the filing date and the Harvard list was not; once words were weighted by how rare they are, the two lists performed about equally. This note uses their dictionary, and the same reasoning lies behind dropping “question” from it (section 4).

**Earnings calls, and the Q&A in particular.** [Matsumoto, Pronk and Roelofsen (2011)](https://doi.org/10.2308/accr-10034) find that both parts of a call add information beyond the press release, but that the analysts’ discussion is the more informative part, especially when performance is poor and more analysts follow the firm. [Price et al. (2012)](https://doi.org/10.1016/j.jbankfin.2011.10.013) find that call tone predicts abnormal returns and trading volume around the call, that it outweighs the earnings surprise over the next 60 trading days, and that Q&A tone helps explain post-announcement drift, mainly among firms that pay no dividends.

**Changes in tone.** The closest study to this one is [Druz et al. (2020)](https://doi.org/10.1080/0015198X.2019.1707592). Using about 100,000 calls by US firms from 2003 to 2016 and the Loughran–McDonald lists, they measure the change in management’s net negativity from the previous quarter’s call, separately for the presentation and the answers. A one-SD rise in the negativity of answers goes with a two day abnormal return 0.32 pp lower (t = −11.6), and rises in negativity matter more than falls. They also report a smaller drift over days +2 to +60 after gloomier presentations, though not after gloomier answers, downward analyst revisions and lower next quarter earnings. Their long–short strategy earns less once the smallest third of firms is dropped, and the version built on answers is then no longer significant; value-weighted returns are not significant, so the drift appears to sit mostly in smaller stocks. Comparing a call with the same firm’s earlier calls also has support: Davis et al. (2015) find a manager-specific component in call tone, a personal tendency towards optimism or pessimism, so part of a call’s tone reflects who is speaking.

**Beyond word counts.** On some tasks, language models now classify financial sentiment better than word lists. [Huang, Wang and Yang (2023)](https://doi.org/10.1111/1911-3846.12832) report that FinBERT beats the Loughran–McDonald dictionary and several machine learning methods at labelling the sentiment of sentences in analyst reports. A later stage of this project may test whether such a model adds anything here; the word count stays primary because it is transparent and was fixed before any outcome was seen.

**What this note adds.** The earlier studies cover broad samples. This note asks whether the two day association holds among the largest and most closely followed US firms, where prices might be expected to absorb information fastest. It does so under a preregistered design: a company-level hold-out, Holm’s adjustment across four outcomes, and standard errors that allow for shocks common to a quarter. Its baseline is four earlier calls rather than one, so each fiscal quarter counts once. Section 7’s confirmatory estimate (−0.34 pp per SD) is close in size to the estimate for answers in Druz et al. (2020), but the tone measure, the return benchmark and the controls all differ, so the comparison is indicative only.

## 3. Data and sample

The sample follows rules fixed before any tone outcome statistic for the 46 firms was computed, and every exclusion is logged with its reason.

**Universe.** The preregistration defined the universe as S&P 500 constituents with a market capitalisation of at least US$200bn, the FINRA mega cap threshold, at the close on the 30th of November 2026, with share classes merged. The Capital IQ Pro screen returned 53 companies; the export was hashed prior to any subsequent data being processed[^2]. A later export from the same source showed that the screen missed one eligible firm, Wells Fargo (WFC); the frozen sample was kept (section 11). An exploratory check that adds WFC, run after the confirmatory results were known, keeps the H1 estimate negative, with its Driscoll–Kraay, quarter-clustered and company bootstrap p values all below 0.05 (section 8); the 46-firm test still governs. Berkshire Hathaway (BRK) holds no quarterly earnings calls, which leaves 52[^3].

**Why 46 firms carry the test.** Six of the 52 (Apple, Microsoft, NVIDIA, Amazon, Meta and Tesla) were used to develop the method, and their outcomes were examined in a pilot. A rule fixed in the preregistration holds all six out of the confirmatory test, leaving 46 firms[^4]. Holding them out keeps the test independent of the pilot’s outcomes, but it also means the 46 are not a random sample of mega caps. On the 30th of November 2026 the six ranked 1, 2, 3, 5, 6 and 7 in the screen and made up 43.2% of the combined market capitalisation of the 53 screened firms (44.5% if BRK is left out). Alphabet (GOOGL), ranked fourth, is in the 46. The confirmatory claim therefore covers a held-out set that excludes most of the very largest names; the all-52 analysis covers the whole frozen screen sample but is not an independent test. Both samples share calendar time and market-wide shocks such as 2008–09 and 2020, so the 46 are held out at the company level, not fully independent of the pilot.

**Transcripts.** The primary source is the Hugging Face dataset `zcyeee/sp500-earnings-call-turns`, pinned to revision `4d654ea`. Gaps were filled from Capital IQ Pro under one rule applied to every firm: a Capital IQ transcript enters only where no kept call lies within three days of it[^5]. Of 3,091 calls, 393 come from Capital IQ; every call is tagged with its source, and a prespecified sensitivity drops the filled calls and rebuilds the tone measure without them.

**Cleaning by rule.** Calls were matched to companies by the SEC CIK, with fixed predecessors; Dell Technologies’ (DELL) five calls before its 2018 listing serve only as baselines. A duplicated transcript, a mid-quarter update that is not an earnings call, and calls whose dates could not be confirmed were handled by rules fixed before any tone outcome statistic was computed[^6].

**From calls to estimation samples (46 firms).**

| Step | Calls | What drops out |
|---|---|---|
| Calls in the transcript files | 3,091 |  |
| Calls with a primary Q&A tone change (ΔNeg) | 2,880 | Warm-up calls without four earlier eligible calls; Q&A sections under 200 words; stale baselines (section 4) |
| Usable for outcomes | 2,875 | DELL’s five prelisting calls |
| H3 and H4 sample (complete cases) | 2,874 | One call with a missing model variable |
| H1 and H2 sample (complete cases) | 2,660 | 214 calls whose trading day of reaction is ambiguous (below); one call with a missing model variable |

The calls run from January 2007 to December 2025 across 76 calendar quarters. The six pilot firms add 432 transcript calls (3,523 in all for the 52), of which 408 enter every estimation sample, giving 3,068 calls for H1 and H2 and 3,282 for H3 and H4 in the all-52 sample.

**Table 1. The samples by sector and by period.** Firms, and calls in the H1–H2 and H3–H4 estimation samples (shown as H1–H2 / H3–H4).

| Panel A: GICS sector | Firms (46) | Calls (46) | Firms (all 52) | Calls (all 52) |
|---|---|---|---|---|
| Information Technology | 15 | 875 / 879 | 18 | 1,101 / 1,105 |
| Health Care | 8 | 503 / 519 | 8 | 503 / 519 |
| Financials | 7 | 442 / 488 | 7 | 442 / 488 |
| Consumer Staples | 5 | 217 / 308 | 5 | 217 / 308 |
| Industrials | 4 | 172 / 217 | 4 | 172 / 217 |
| Communication Services | 3 | 224 / 224 | 4 | 274 / 274 |
| Energy | 2 | 138 / 148 | 2 | 138 / 148 |
| Consumer Discretionary | 1 | 68 / 68 | 3 | 200 / 200 |
| Materials | 1 | 21 / 23 | 1 | 21 / 23 |
| **Total** | **46** | **2,660 / 2,874** | **52** | **3,068 / 3,282** |

| Panel B: Period | Firms (46) | Calls (46) | Firms (all 52) | Calls (all 52) |
|---|---|---|---|---|
| 2007–10 | 35 | 396 / 432 | 39 | 458 / 494 |
| 2011–15 | 40 | 679 / 745 | 46 | 786 / 852 |
| 2016–20 | 43 | 769 / 810 | 49 | 888 / 929 |
| 2021–25 | 46 | 816 / 887 | 52 | 936 / 1,007 |
| **Total** | **46** | **2,660 / 2,874** | **52** | **3,068 / 3,282** |

*Sectors are the current GICS classification from Capital IQ Pro (December 2026), while the universe is fixed at 30 November 2026; no firm is counted in more than one sector. In Panel B a firm counts in every period in which it has at least one call, so the period rows do not add up to the firm total. The 6 pilot firms are three in Information Technology, two in Consumer Discretionary and one in Communication Services. The sample’s financials flag, used in the sensitivity that drops financials, agrees with GICS for every firm. Source: notebook 14 (`table1_sector_14.csv`, `table1_period_14.csv`; 32 of 32 checks).*

**Event timing.** Day 0 is the first trading session that opens after the earnings call. Where the call time is unknown but the release is verified as coming after that session’s close, the call cannot have come before the release, so day 0 is the next trading day (163 calls, flagged and dropped in a sensitivity). Where the call time is unknown and the release came before the close, or at an unknown time, the reaction day is ambiguous: those 214 calls are excluded from H1 and H2, whose windows start on day 0, and kept in H3 and H4, whose windows do not[^7]. Most firms release results after market close and hold earnings calls the same evening, so with daily prices the reaction to the Q&A cannot be separated from the reaction to the financials. That is why the models control for the earnings and revenue surprises (section 5).

**Prices and consensus.** Daily adjusted closes come from Yahoo Finance, with the SPDR S&P 500 ETF (SPY) as the market benchmark. Analyst consensus for EPS and revenue comes from Capital IQ Pro: the mean estimate in force before the release (Capital IQ’s Final Est.). The earnings surprise is actual EPS minus consensus EPS, divided by the share price two trading days before day 0. The consensus values were audited against dated estimate history pages for 30 randomly drawn firm quarters; one EPS value differed, within the rule fixed before the audit[^8].

## 4. Measuring unexpected tone

**ΔNeg** measures how much more negative management’s language is in the Q&A than in the same firm’s recent eligible calls. It is a word count, built by fixed rules that anyone with the transcripts can reproduce.

**Words.** Negative words are those in the Loughran–McDonald Master Dictionary (1993–2025 release, file hash recorded), a list built for financial text, where general purpose word lists misclassify many common business terms such as *tax*, *cost* and *liability* ([Loughran and McDonald, 2011](https://doi.org/10.1111/j.1540-6261.2010.01625.x); section 2). Only management’s spoken words are counted: analysts’ questions and the operator are excluded. Safe-harbour boilerplate and pleasantries are removed from the word total. One change to the dictionary was made in Stage 3, before any market data existed: “question” and “questions” are not counted as negative, because they made up about 30% of all negative word matches in the first scoring run on the six pilot firms’ calls and in a call they almost always refer to analysts’ questions[^9]. A prespecified sensitivity puts them back.

**Unit.** The unit is the Q&A section of a call. The negative share is negative words divided by adjusted management words, as a %. A Q&A section enters only if it has at least 200 adjusted management words; shorter ones give unstable percentages. The Q&A is the primary unit because it is the least scripted part of the call and the part analysts probe[^10].

**Baseline.** Each firm has its own baseline tone: some managements habitually use more negative words than others. The measure therefore compares each call with the firm’s own recent history. The baseline is the mean negative share of the previous four eligible calls of the same firm, about a year, so each fiscal quarter appears once. The oldest of the four must be no more than 500 days before the current call, which allows at most one missing or ineligible quarter; otherwise the call gets no ΔNeg. A stricter 400 day version is a sensitivity. No ΔNeg is computed until four earlier eligible calls exist, so early values do not rest on shorter, noisier baselines[^11]. In the text, “recent eligible calls” is shorthand for this rule.

ΔNeg = negative share of this call’s Q&A − mean negative share of the previous four eligible Q&As (percentage points)

**Scaling.** Effects are reported per one standard deviation of ΔNeg, taken over the sample’s primary values: 0.211 pp for the 46 firms (2,880 values) and 0.207 pp for all 52. A one SD change is roughly the move from a typical call to a noticeably gloomier one, about one more negative word in every 470 words of management Q&A.

**Validation.** The 20 most extreme pilot values were read in context with their baseline calls; none reflected a calculation or parsing error, and none were removed[^12]. For the 46 firms, possible errors in where the Q&A section starts are handled by a prespecified sensitivity that makes doubtful Q&A sections ineligible and rebuilds ΔNeg[^13].

## 5. Design

The four hypotheses and their primary analysis were frozen prior to any share price, return, estimate or earnings data had been downloaded. Every later addition is dated and labelled; Appendix A gives the detail.

**Four questions.** Each asks whether a ‘gloomier than usual’ Q&A goes with a different outcome, holding this quarter’s EPS and revenue surprises fixed. Each also names the rival explanation it is designed to test against[^14].

|  | Outcome | Predicted sign | Rival explanation |
|---|---|---|---|
| H1 | Abnormal return over days 0 and +1, CAR[0,+1] | Negative | Tone only repackages the numbers, so it adds nothing once the earnings surprise is controlled for |
| H2 | Abnormal return over days +2 to +60, given CAR[0,+1] | Negative | Tone is fully priced on the announcement days |
| H3 | Change in volatility: log of realised volatility over days +2 to +61 divided by days −61 to −2 | Positive | Market-wide volatility moved, which the same ratio for SPY controls for |
| H4 | Next quarter’s earnings surprise, SUE(t+1) | Negative | Analysts already absorb the tone into their next forecasts |

Abnormal returns are the stock’s daily return minus SPY’s. H4 uses the consensus set just before the next quarter’s release, so it asks whether tone predicts the part of next quarter earnings that analysts did not anticipate after hearing the call.

**Model.** Each outcome is regressed on ΔNeg (per one SD) with company fixed effects, so each firm is compared with itself. The same five controls enter every model: this quarter’s EPS surprise and revenue surprise (what the release already said), the abnormal return over days −60 to −2 (news and momentum before the call), the baseline negativity level (because ΔNeg mean-reverts against it) and the log length of the Q&A (because short Q&As give noisier ΔNeg). H2 adds CAR[0,+1], and H3 adds SPY’s volatility ratio.

**Inference.** Calls in the same quarter share market shocks, and a firm’s consecutive calls share baseline calls and, for volatility, overlapping windows. The primary standard errors are therefore Driscoll–Kraay (Driscoll and Kraay, 1998), which allow for common shocks and for dependence up to four quarters, with time measured in calendar quarters. Two alternatives are reported beside them: standard errors clustered by quarter, and a restricted wild bootstrap that resamples whole companies. Because four hypotheses are tested, p-values are adjusted with Holm’s method (Holm, 1979) across H1–H4; a hypothesis is supported only if its Holm-adjusted p is below 0.05 with the predicted sign. A nonsignificant result whose confidence interval still contains meaningful effects is called indeterminate, not evidence of no effect[^15].

**Power.** Minimum detectable effects were fixed before the run from residual SDs measured on the pilot firms[^16]. Measured on this sample, the H1 test was somewhat more sensitive than planned (about 0.43 to 0.61 pp per SD, against 0.53 to 0.75 pp), and the H4 test about 1/3 as sensitive, because next quarter surprises were about 3x as dispersed as in the pilot[^17]. Appendix A.3 gives all four. These realised figures rescale the planned ones by the measured residual SDs: a descriptive calculation, not a new power analysis.

## 6. The pilot (exploratory)

The pilot ran the frozen analysis on the development firms before the 46 were touched. It supported none of the four hypotheses, and its intervals were too wide to say much either way.

Only five of the six development firms had Q&A tone changes under the pilot’s rules (Apple, Microsoft, NVIDIA, Amazon and Meta; Tesla’s calls did not qualify), giving 325 calls. With five companies, the pilot was never expected to be decisive; it was labelled exploratory before it ran[^18]. All four Holm-adjusted p values were 1.00. The H1 estimate was +0.14 pp per SD of ΔNeg, with a 95% interval from −0.76 to +1.03 pp, nearly four times as wide as the confirmatory interval later turned out to be[^19].

Two unadjusted patterns stood out, and both were treated as questions, not findings:

- NVDA’s own H1 slope was positive, +1.42 pp per SD (p = 0.037), one of 20 firm-level slopes.
- H2 excluding 2008–10 was negative, −1.65 pp per SD (p = 0.011), one of 38 sensitivity estimates.

With that many estimates, one or two p values below 0.05 are expected by chance[^20]. Rather than test either pattern on the pilot firms, which had produced it, the project registered two general questions for the 46 firms on the same day: whether H1 slopes differ across companies (S2) and whether the H2 slope differs in 2008–10 (S1). Neither is a test of NVDA, which is not in the 46. Section 9 reports them.

## 7. Main results: all 52 firms and the confirmatory test

Across all 52 firms, a Q&A one standard deviation more negative than the firm’s recent eligible calls is associated with a two day abnormal return 0.28 pp lower. This figure includes the 6 pilot firms and is not significant after adjusting for four tests (Holm p 0.060). In the preregistered test on the 46 held-out firms, which governs our conclusions, the figure is −0.34 pp (Holm p 0.022). The evidence on later drift, volatility and next quarter earnings is indeterminate in both samples.

**Table 2. Tone and outcomes, per one SD of ΔNeg.** The 46 firm column is the preregistered confirmatory test; the all-52 column is not an independent test, because it includes six firms whose outcomes were examined in the pilot. 95% Driscoll–Kraay intervals; Holm across H1–H4 within each column.

| Outcome | All 52: descriptive (includes the 6 pilot firms), effect (95% CI) | Holm p (bootstrap p) | 46 held-out: confirmatory (governs all claims), effect (95% CI) | Holm p (bootstrap p) |
|---|---|---|---|---|
| H1 two day return | −0.28 pp (−0.51 to −0.06) | 0.060 (0.055) | **−0.34 pp (−0.59 to −0.10)** | **0.022 (0.028)** |
| H2 drift, days +2 to +60 | +0.44 pp (+0.04 to +0.84) | 0.090 (0.024) | +0.37 pp (−0.15 to +0.90) | 0.49 (0.054) |
| H3 volatility ratio | −0.5% (−1.6 to +0.6) | 0.72 (0.17) | −0.7% (−1.8 to +0.5) | 0.52 (0.085) |
| H4 next-quarter surprise | −0.4 bp (−2.7 to +2.0) | 0.74 (0.69) | −0.3 bp (−2.7 to +2.1) | 0.81 (0.77) |
| Calls (H1, H2 / H3, H4) | 3,068 / 3,282 |  | 2,660 / 2,874 |  |

Source: notebooks 10 and 11[^21].

**H1, the two day reaction (supported in the confirmatory test).** The 46-firm interval excludes 0, and its far end is −0.59 pp. The estimate is small next to how much these stocks move: the raw standard deviation of the two day abnormal return is 6.46%, so the estimate is about 5% of that standard deviation[^22]. The controls already include the EPS and revenue surprises, so the estimate is the association beyond the headline numbers, not a measure of how much the Q&A itself moved the price. The three inference methods agree at the 5% level (Driscoll–Kraay p 0.0055, quarter-clustered 0.018, company bootstrap 0.028). In the all-52 sample, the estimate has the same sign but is weaker and not significant after Holm, and the three methods disagree (Driscoll–Kraay 0.015, quarter-clustered 0.037, bootstrap 0.055).

**H2, drift after the announcement (indeterminate).** The 46-firm interval runs from −0.15 to +0.90 pp. It includes 0, includes positive values, and contains no negative value beyond −0.15 pp. The prediction gave a sign, not a size, so the result is read as indeterminate under the preregistered rule rather than as a refutation. All 18 sensitivity estimates for H2 are positive[^23]. In the all-52 sample, the interval lies above zero (unadjusted Driscoll–Kraay p 0.030; Holm 0.090): a descriptive sign opposite to the prediction, not evidence of a reversal.

**H3, volatility (indeterminate).** The 46-firm interval runs from −1.8% to +0.5% of the volatility ratio. A rise in volatility after gloomier calls, as predicted, is not supported, and rises above about 0.5% fall outside the interval.

**H4, next quarter’s earnings surprise (indeterminate, not a precise zero).** The 46-firm interval runs from −2.7 to +2.1 bp of price. Next quarter surprises were about 3x as dispersed as the pilot suggested, so, with the planned figures rescaled by the measured residual SD, this test could reliably detect only effects of roughly 3.2 to 4.6 bp, against a planned 1.1 to 1.6 bp (a descriptive calculation; Appendix A.3). Negative effects of up to about 2.7 bp remain compatible with the data. The result says little either way about whether analysts fully absorb management’s tone.

**Reading the two samples together.** The two day association has the same sign in both samples and is weaker when the 6 pilot firms are included. That is consistent with a weaker or noisier association among the 6 pilot firms, NVDA especially (section 8), but the all-52 sample was not designed to test that. No materiality threshold was set in advance, so the note reports intervals and does not claim that effects of any size are ruled out.

## 8. How robust is H1? (exploratory checks)

The negative sign of the H1 estimate survives every check. Whether it stays significant after Holm’s adjustment depends partly on the choice of measure and on any one of three companies, so the confirmatory result is best described as moderately robust. Every p value in this section is unadjusted and exploratory; none of these checks is a new test or changes the result in section 7.

**Correction of record.** After the first confirmatory run, a conversion error was found and fixed, and the corrected rerun is the run of record (Appendix B.1). The first run gave −0.37 pp per SD (Holm p 0.019); the corrected run gives −0.34 pp (Holm p 0.022).

**Prespecified sensitivities.** H1 was reestimated under 14 prespecified changes and 3 data quality checks (Appendix A.4). All 17 estimates are negative, from −0.22 to −0.39 pp per SD, and 16 of 17 have a Driscoll–Kraay p below 0.05[^24]. Two deserve a sentence each:

- **Counting “question” as negative** is the one exception: −0.22 pp (95% CI −0.52 to +0.07; p = 0.14). The exclusion was fixed in Stage 3, before any market data existed, because the word mostly refers to analysts’ questions rather than management’s mood. Still, a reader should know that about 1/3 of the estimate depends on it.
- **Excluding 2008–10** gives −0.29 pp (p = 0.039), so the result does not rest on the financial crisis. Its quarter-clustered p is 0.067.

The quarter-clustered p is below 0.05 in 15 of the 17.

![Figure 2. H1 under the 17 prespecified checks, 46 firms](../../expansion_53_companies/outputs_14_exhibits/fig3_h1_sensitivities_14.png)

Figure 2. H1 under the 17 prespecified checks, 46 firms. Points are slopes of the two day abnormal return on ΔNeg per one SD, in pp; bars are unadjusted 95% Driscoll–Kraay intervals. Only the row that counts “question” as negative has an interval that crosses 0[^25].

**Leaving out one company at a time.** This check was planned after the confirmatory and all-52 results were known, with its reading rule fixed before any leave-one-out number existed[^26]. In the 46 firms, every one of the 46 deletions keeps a negative slope with a Driscoll–Kraay p below 0.05 (slopes −0.25 to −0.39 pp), so under the fixed rule the result is “not driven by one company”. Leaving out Bank of America, Cisco or Palantir moves the company bootstrap and quarter-clustered p-values just above 0.05. In the all-52 sample, leaving out NVDA, whose own slope is the most positive of the 48 firm slopes estimated there (+1.85 pp per SD; the four firms with fewer than 20 calls have none), moves the estimate from −0.28 to −0.31 pp. Appendix B.2 gives the detail.

**Company-by-company slopes.** Estimated separately for the 42 companies with at least 20 calls, the slopes are noisy: 21 are negative and 21 positive, and only Cisco and RTX have intervals that exclude 0, against 2.1 expected by chance. The preregistered test of equal slopes (S2, section 9) does not reject (bootstrap p 0.29); a descriptive heterogeneity statistic that was not a planned test gives a lower p (Cochran’s Q p = 0.025). So the data neither show that a few firms drive H1 nor rule out real differences between firms (Appendix B.3).

**Adding Wells Fargo.** The screen missed one eligible firm, WFC (section 3). It was added as an exploratory check after the confirmatory results were known, with its settings and reading rule fixed prior to any WFC tone, return or outcome value was computed or any pooled regression run, and run once. The test on the 46 firms still governs the claim. WFC adds 60 calls from 2010 to 2025; its earlier calls had no Q&A to measure. On the 46 firms plus WFC, the H1 estimate stays negative and below 0.05 under all three methods: −0.37 pp per SD (95% CI −0.61 to −0.12; Driscoll–Kraay p 0.004; quarter-clustered p 0.012; company bootstrap p 0.018; Holm p 0.015, quoted only for comparison with section 7, not as a test), against −0.34 pp for the 46. Each sample is scaled by its own ΔNeg SD (0.2112 pp for the 46, 0.2119 pp with WFC), so the two are close but not in identical units. In the all-52 sample, which includes the pilot firms and is descriptive, adding WFC moves the estimate from −0.28 to −0.31 pp. Its Holm p of 0.041 (0.060 without WFC) is likewise quoted only for comparison, not as a new test. H2 to H4 keep their signs and remain indeterminate. WFC’s own slope is −1.23 pp per SD of the pooled sample’s ΔNeg (95% CI −2.19 to −0.27; Newey–West p 0.013; 60 calls). It is more negative than the pooled slope, which is why adding WFC moves the pooled estimate down, but as one firm’s unadjusted estimate it is descriptive.

**Table 3. H1 with and without Wells Fargo, per one SD of ΔNeg.** Only the 46-firm row is the pre-registered test; the other rows are quoted for comparison. Effects are in percentage points of the two day abnormal return, with 95% Driscoll–Kraay intervals. Holm adjusts across H1–H4 within each sample.

| Sample | Status | Firms | Calls | H1 effect, pp per SD (95% CI) | Driscoll–Kraay p | Company bootstrap p | Holm p |
|---|---|---|---|---|---|---|---|
| 46 firms | Confirmatory | 46 | 2,660 | −0.34 (−0.59 to −0.10) | 0.0055 | 0.028 | 0.022 |
| 46 + WFC | Exploratory | 47 | 2,720 | −0.37 (−0.61 to −0.12) | 0.0038 | 0.018 | 0.015 |
| All 52 | Descriptive | 52 | 3,068 | −0.28 (−0.51 to −0.06) | 0.015 | 0.055 | 0.060 |
| All 52 + WFC | Descriptive | 53 | 3,128 | −0.31 (−0.54 to −0.07) | 0.010 | 0.035 | 0.041 |

Source: notebook 16[^38].

## 9. The two pilot motivated questions (secondary)

Neither pilot motivated question finds support in the 46 firms: both secondary tests are indeterminate. They form their own Holm family of two and do not affect H1–H4[^27].

| Question | Estimate | Driscoll–Kraay p | Bootstrap p (by quarter) | Holm p | Reading |
|---|---|---|---|---|---|
| S1: does the H2 slope differ in 2008–10? | 2008–10 minus other years: −0.72 pp per SD (95% CI −1.51 to +0.07) | 0.072 | 0.19 | 0.38 | Indeterminate |
| S2: do H1 slopes differ across companies? | Wald statistic 53.5 on 41 restrictions (42 firms) | — (asymptotic p 0.091) | 0.29 | 0.38 | Indeterminate |

**S1.** The 2008–10 window holds 331 of the 2,660 H2 calls. The point estimate says the post announcement slope was lower in the crisis years: −0.24 pp per SD then, against +0.49 pp in other years. Neither slope is distinguishable from zero, and the difference is not significant. The pilot pattern that motivated S1 was a negative H2 slope outside 2008–10; in the 46 firms the slope outside those years is positive, so the pattern did not repeat in direction. The test was designed to detect only large differences: about 2.1 pp at 80% power with Holm’s first-step α of 0.025, or 2.9 pp allowing for common shocks[^28].

**S2.** The test asks whether the 42 companies with at least 20 calls share one H1 slope. Its p value comes from a bootstrap that resamples whole quarters, because with 41 restrictions the usual asymptotic test overrejects. Equal slopes are not rejected. The planned test could detect a spread in company slopes (their SD) of about 0.9 pp, or 1.3 pp allowing for common shocks. Section 8 gives the descriptive heterogeneity measures.

## 10. Discussion

How big is −0.34 pp? Small next to how much these stocks move. The two day abnormal return has a raw standard deviation of 6.46%, so a Q&A one standard deviation gloomier than usual goes with a reaction of about 5% of that standard deviation. On any one call it is far smaller than the typical move, and it can be detected only across thousands of calls. This note does not test whether it could be traded. Transaction costs, when the call falls relative to the close, and position sizing are all outside its scope.

What the result does show is that, at the announcement, management’s tone in the Q&A goes with the price reaction beyond what the EPS and revenue surprises explain. The estimate is close in size to what Druz et al. (2020) report for a broad sample of US firms (section 2), which fits the idea that how management answers carries some news even for the most closely followed companies. It does not show whether that news is priced in full by day +1. The drift test is indeterminate: its interval runs from −0.15 to +0.90 pp, and the point estimate is positive, the opposite of the prediction. The data fit both no drift and a small reversal, and they do not show the slow pricing a trading strategy would need. Saying the tone is “fully priced” is a higher claim than the test can show.

Next quarter’s earnings surprise shows no clear association with tone. One reading is that analysts hear the same call and fold its tone into their forecasts, so little of it is left in the surprise. Another is that a word count is too coarse to pick up the specific concerns that later show up in earnings. The test cannot tell these apart. It also had about 1/3 of its planned sensitivity, because next quarter surprises were about 3x as dispersed as in the pilot, and its interval still allows negative effects of up to about 2.7 bp of price.

The two samples point the same way, with a difference worth noting for anyone who covers the largest names. Adding the 6 pilot firms weakens the two day estimate from −0.34 to −0.28 pp and takes it above Holm’s threshold. NVDA’s own slope is the most positive of the 48 estimated in the all-52 sample (+1.85 pp per SD), and dropping it brings the all-52 estimate to −0.31 pp, in an exploratory check that leaves the confirmatory result unchanged. The association may be weaker, or at least noisier, among the very largest firms, though the all-52 analysis was not designed to test that.

In practice, an unusually negative Q&A is a reason to go back to the transcript and read what management was asked and what it would not commit to. On this evidence it is not a signal to trade on by itself.

Preregistration shaped what this note can claim. The pilot on the development firms supported none of the four hypotheses. A conversion error found after the first confirmatory run forced a corrected rerun, which moved the estimate from −0.37 to −0.34 pp. The all-52 analysis, which the note presents first, came out weaker than the held-out test. Each of these results is reported, and the confirmatory claim rests on a test whose rules were fixed before any outcome for the 46 firms was seen.

## 11. Limitations

Six limitations matter most.

1. **Association, not cause.** Most firms release results after the close and hold the call the same evening, so with daily prices the reaction to the Q&A cannot be separated from the reaction to the release. The models control for the EPS and revenue surprises, but not for guidance or other content of the release, which remain possible confounders. The models explain little of the variation in returns (R² about 4% for H1, including the company effects), as expected for event returns.
2. **Who is in the sample.** Firms were chosen for being mega caps in November 2026, so the results describe the history of companies that became very large, not the market. The 46 firms are held out at the company level only: they share calendar time, and the 2008–09 and 2020 shocks, with the pilot firms, and they exclude most of the very largest names. The sample comes from one Capital IQ screen as of the 30th of November 2026. A later export from the same source showed that the screen missed one eligible firm, WFC (about US$244bn), for reasons we could not establish. We kept the frozen sample. An exploratory check that adds WFC as a 47th firm, with its rules fixed in advance, keeps the H1 estimate negative, with its Driscoll–Kraay, quarter-clustered and company bootstrap p values all below 0.05 (section 8). It was run after the confirmatory results were known, so it cannot strengthen the confirmatory evidence.
3. **How fragile the one supported result is.** The sign of H1 survives every check, but significance after Holm’s adjustment depends partly on counting “question” as neutral (with it counted, −0.22 pp, p = 0.14) and on any one of three companies (Bank of America, Cisco or Palantir). Those checks are exploratory and unadjusted.
4. **What a word count can see.** ΔNeg counts vocabulary, not meaning, and handles negation only for positive words. The baseline is the firm’s own recent calls, not the speaker’s, so a change of CEO or CFO can move ΔNeg without any change in outlook. Calls dominated by litigation, regulation or currency effects can also score more negative without more pessimism about the business.
5. **Power.** The H4 test had about 1/3 of its planned sensitivity, because next quarter surprises were about 3x as dispersed as in the pilot. S1 and S2 could detect only large differences. Indeterminate results are therefore not evidence of no effect, and no materiality threshold was set in advance.
6. **Data.** Transcripts come from two sources (393 of 3,091 calls from Capital IQ), the consensus audit covered 30 firm quarters, and 214 calls with an ambiguous reaction day are excluded from H1 and H2. Licensing prevents sharing transcript text, so others can rerun the code and check the tone scores but must obtain the transcripts themselves.

## 12. Conclusion

Across all 52 US mega caps, including the 6 used to develop the method, a management Q&A gloomier than the firm’s recent calls went with a lower two day abnormal return (−0.28 pp per one-SD rise in ΔNeg; Holm p 0.060), a descriptive estimate. Among the 46 held-out firms, which carry the claim, the association was stronger, beyond what the earnings and revenue surprises explain: −0.34 pp (95% CI −0.59 to −0.10; Holm p 0.022). It is the only one of the four preregistered hypotheses that the data support. The association is about 5% of the standard deviation of two day abnormal returns (6.46%), keeps its sign under every check, and its significance after adjustment rests partly on one measurement choice and on any one of three firms.

The study does not detect the predicted drift. The drift estimate is indeterminate and its point estimate positive; the volatility and next quarter earnings results are indeterminate too, the latter from a test with less power than planned. The two day estimate is similar in size to what earlier work reports for US stocks in general, which is consistent with changes in management’s tone carrying news beyond the headline numbers even for the most closely followed firms.

The most direct next tests are calls after 2025, which none of the analyses has seen; intraday prices, to separate the Q&A from the release; and a baseline built on the same executives rather than the same firm.

## Sources

The numbered notes cite files in this repository, [imdaadeen/nlp-earnings-call-analyser](https://github.com/imdaadeen/nlp-earnings-call-analyser). E/ stands for expansion_53_companies/, and the preregistration is [docs/methodology/stage5_preregistration_v3.1_FROZEN.md](../methodology/stage5_preregistration_v3.1_FROZEN.md). Tracker rows and Decisions refer to the decision log in the private working repository, which is not published; notes marked *(not published)* cite files that stay there because they hold per-call or licensed data. Transcripts and licensed market data are not in this repository ([DATA.md](../../DATA.md)).

## References

Davis, A.K., Ge, W., Matsumoto, D. and Zhang, J.L. (2015) ‘The effect of manager-specific optimism on the tone of earnings conference calls’, *Review of Accounting Studies*, 20(2), pp. 639–673. Available at: [https://doi.org/10.1007/s11142-014-9309-4](https://doi.org/10.1007/s11142-014-9309-4).

Driscoll, J.C. and Kraay, A.C. (1998) ‘Consistent covariance matrix estimation with spatially dependent panel data’, *Review of Economics and Statistics*, 80(4), pp. 549–560. Available at: [https://doi.org/10.1162/003465398557825](https://doi.org/10.1162/003465398557825).

Druz, M., Petzev, I., Wagner, A.F. and Zeckhauser, R.J. (2020) ‘When managers change their tone, analysts and investors change their tune’, *Financial Analysts Journal*, 76(2), pp. 47–69. Available at: [https://doi.org/10.1080/0015198X.2019.1707592](https://doi.org/10.1080/0015198X.2019.1707592).

Holm, S. (1979) ‘A simple sequentially rejective multiple test procedure’, *Scandinavian Journal of Statistics*, 6(2), pp. 65–70. Available at: [https://www.jstor.org/stable/4615733](https://www.jstor.org/stable/4615733).

Huang, A.H., Wang, H. and Yang, Y. (2023) ‘FinBERT: a large language model for extracting information from financial text’, *Contemporary Accounting Research*, 40(2), pp. 806–841. Available at: [https://doi.org/10.1111/1911-3846.12832](https://doi.org/10.1111/1911-3846.12832).

Loughran, T. and McDonald, B. (2011) ‘When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks’, *Journal of Finance*, 66(1), pp. 35–65. Available at: [https://doi.org/10.1111/j.1540-6261.2010.01625.x](https://doi.org/10.1111/j.1540-6261.2010.01625.x).

Matsumoto, D., Pronk, M. and Roelofsen, E. (2011) ‘What makes conference calls useful? The information content of managers’ presentations and analysts’ discussion sessions’, *The Accounting Review*, 86(4), pp. 1383–1414. Available at: [https://doi.org/10.2308/accr-10034](https://doi.org/10.2308/accr-10034).

Price, S.M., Doran, J.S., Peterson, D.R. and Bliss, B.A. (2012) ‘Earnings conference calls and stock returns: the incremental informativeness of textual tone’, *Journal of Banking & Finance*, 36(4), pp. 992–1011. Available at: [https://doi.org/10.1016/j.jbankfin.2011.10.013](https://doi.org/10.1016/j.jbankfin.2011.10.013).

Webb, M.D. (2023) ‘Reworking wild bootstrap-based inference for clustered errors’, *Canadian Journal of Economics*, 56(3), pp. 839–858. Available at: [https://doi.org/10.1111/caje.12661](https://doi.org/10.1111/caje.12661).

## Appendix A. Design detail and chronology

### A.1 Variables

| Variable | Definition | Role |
|---|---|---|
| ΔNeg (std.) | Q&A negative share minus the mean of the previous four eligible Q&As, divided by its SD over the sample’s primary values (46 firms 0.211 pp; all 52 0.207 pp) | Regressor |
| CAR[0,+1] | Sum of daily (stock − SPY) simple returns, days 0 to +1 | H1 outcome; H2 control |
| CAR[+2,+60] | The same, days +2 to +60 | H2 outcome |
| Volatility ratio | log of the SD of daily log returns over days +2 to +61 divided by that over days −61 to −2 | H3 outcome |
| SPY volatility ratio | The same ratio for SPY | H3 control |
| SUE(t), SUE(t+1) | (actual EPS − consensus) ÷ share price at day −2; consensus as of the last trading day before the release | Control; H4 outcome |
| Revenue surprise | (actual − consensus revenue) ÷ consensus revenue, same timing | Control |
| CAR[−60,−2] | Abnormal return before the call | Control |
| Baseline level | Mean negative share of the four baseline Q&As | Control |
| Q&A length | log of adjusted management words in the Q&A | Control |

### A.2 Estimation and inference

- **Model:** ordinary least squares with company fixed effects; the estimation sample is the complete cases of each model’s variables (2,660 calls for H1 and H2, 2,874 for H3 and H4; all 52: 3,068 and 3,282).
- **Primary standard errors:** Driscoll–Kraay (Bartlett kernel, 4 lags, time = calendar quarter of day 0; statsmodels `hac-groupsum`), with t(T − 1) critical values, where T is the number of quarters (76).
- **Alongside:** standard errors clustered by calendar quarter; a restricted wild cluster bootstrap by company (the slope set to zero under the null, one Webb (2023) six-point weight per company per draw, CR1 t statistic, 9,999 draws, seed 20261212). The bootstrap gives a p value only.
- **Multiplicity:** Holm over the four Driscoll–Kraay p values of H1–H4 at α = 0.05.
- **Secondary family (Addendum A1, pilot-motivated):** S1 asks whether the H2 slope differs between 2008–10 and other years; S2 asks whether H1 slopes differ across companies. They form their own Holm family of two and do not affect H1–H4. S1 uses a Driscoll–Kraay test with a wild bootstrap by quarter (Rademacher weights) and counts as supported only if both p values clear the threshold; S2 uses a Wald test of equal company slopes with its p value from a quarter bootstrap.
- **Why S2 uses a bootstrap:** with 41 restrictions the asymptotic Wald test overrejects; in synthetic tests before the run it rejected a true null 15.7% of the time at the 5% level, against 4.7% for the quarter bootstrap[^29].

### A.3 Planned minimum detectable effects

Per one SD of ΔNeg, 80% power, Holm’s first-step α of 0.0125, variance inflation 1.1 for ΔNeg’s correlation with its baseline. DE is the design effect (1: calls behave as independent; 2: common shocks halve the effective sample). Planning residual SDs come from the pilot firms (Addendum A1, 6.1)[^30].

| Hypothesis | n | Planning residual SD | Residual SD in this sample | MDE, DE 1 | MDE, DE 2 |
|---|---|---|---|---|---|
| H1 two day return | 2,660 | 7.8% | 6.38% | 0.53 pp | 0.75 pp |
| H2 drift, days +2 to +60 | 2,660 | 10.9% | 11.79% | 0.74 pp | 1.05 pp |
| H3 volatility ratio | 2,874 | 0.24 log points | 0.25 log points | 1.6% | 2.2% |
| H4 next-quarter SUE | 2,874 | 0.17% of price | 0.49% of price | 1.1 bp | 1.6 bp |

The MDE is proportional to the residual SD, so multiplying the planned MDE by the ratio of the two SD columns gives the sensitivity each test actually had. This is arithmetic on logged values, not a new power analysis: H1 0.43 to 0.61 pp (0.82 times plan), H2 0.80 to 1.13 pp (1.08), H3 1.7 to 2.4% (1.05) and H4 3.2 to 4.6 bp (2.90). Residual SDs come from notebook 13[^31].

### A.4 Sensitivities and checks for H1

Fourteen sensitivities apply to H1. They are listed in preregistration section 9, or were added through its section 11 log before any outcome was seen: the “question” words counted as negative; the 400-day baseline rule; ΔNeg standardised within company; excluding 2008–10; excluding sparse or short units; Fama–French three factor abnormal returns; buy and hold abnormal returns; dropping the baseline level and length controls; excluding calls where release and call fall in different sessions; excluding calls with inferred timing; excluding financials; winsorising the outcome at 1% and 99%; excluding Capital IQ fills (ΔNeg rebuilt); and making doubtful Q&A sections ineligible (ΔNeg rebuilt). Three data quality checks fixed before the run add to these: excluding calls with several candidate earnings releases, calls with no release found, and calls flagged by the date check[^32]. All are reported unadjusted.

## Appendix B. Robustness detail

### B.1 Correction of record

After the first confirmatory run, a conversion error was found. Capital IQ’s legal notice of about 529 words had been counted as management Q&A text in 31 filled calls from 22 of the 46 firms, and through the baselines it also shifted later calls’ ΔNeg; the rerun changed 60 primary values in 16 firms. A corrected rerun was made the run of record[^33]. The first run gave −0.37 pp per SD (95% CI −0.62 to −0.12; Holm p 0.019); the corrected run gives −0.34 pp (−0.59 to −0.10; Holm p 0.022). The first run’s outputs are kept unchanged[^34].

### B.2 Leaving out one company at a time

In the 46 firms, 43 of the 46 deletions still clear 0.0125, the threshold H1 had to clear as the first Holm step, used here as a reference bar rather than a new adjustment. The three weakest deletions are below; for each, the company bootstrap and quarter-clustered p values move just above 0.05.

| Company left out | Calls removed | Slope, pp per SD (95% CI) | Driscoll–Kraay p | Bootstrap p | Quarter-clustered p |
|---|---|---|---|---|---|
| None (run of record) | 0 | −0.34 (−0.59 to −0.10) | 0.0055 | 0.028 | 0.018 |
| Bank of America | 70 | −0.27 (−0.53 to −0.02) | 0.034 | 0.063 | 0.0505 |
| Cisco | 74 | −0.28 (−0.53 to −0.03) | 0.028 | 0.057 | 0.053 |
| Palantir | 17 | −0.25 (−0.46 to −0.03) | 0.024 | 0.061 | 0.072 |

Source: notebook 12[^35].

In the all-52 sample (descriptive), every deletion is also negative (−0.20 to −0.31 pp), and 49 of 52 have an unadjusted Driscoll–Kraay p below 0.05. Dropping Palantir, Bank of America or Cisco gives p values of 0.060 to 0.062. NVDA, whose own slope is the most positive of the 48 firm slopes estimated in the all-52 sample (+1.85 pp per SD, p = 0.025; GEV, PG, Palantir and Walmart have fewer than 20 calls, so no slope of their own), weakens the pooled all-52 estimate: without it the slope is −0.31 pp (95% CI −0.54 to −0.09; Driscoll–Kraay p 0.0073; quarter-clustered p 0.022; the bootstrap was reserved for the three weakest deletions)[^36].

### B.3 Company-by-company slopes

Estimated separately for the 42 companies with at least 20 calls (median 69 calls), the slopes are noisy: 21 are negative and 21 positive, and only Cisco (−2.35 pp) and RTX (−1.23 pp) have intervals that exclude 0, against 2.1 expected by chance. Their precision-weighted average is −0.14 pp (p = 0.09). It is smaller than the pooled −0.34 pp, partly because each firm’s own regression lets its controls differ, so the two are not directly comparable. The preregistered test of equal slopes (S2, section 9) does not reject (bootstrap p 0.29). A descriptive heterogeneity statistic, which was not a planned test, gives a lower p (Cochran’s Q p = 0.025; I² = 32%)[^37]. So the data neither show that a few firms drive H1 nor rule out real differences between firms.

[^1]: E/outputs_15_figure1/fig1_data_15.csv.

[^2]: Tracker, row 27.

[^3]: E/outputs_01_universe/universe_status_01.csv *(not published)*; the universe is in E/data/reference/megacap_universe_2026-11-30.csv.

[^4]: Preregistration, section 10.1.

[^5]: Tracker, Decision 44a.

[^6]: Tracker, rows 62–63; preregistration, section 11.

[^7]: Preregistration, section 3.4.

[^8]: E/outputs_08_consensus/consensus_audit_08.csv *(not published)*; tracker, Decision 59.

[^9]: Tracker, Decision 5.

[^10]: Tracker, Decision 10.

[^11]: docs/methodology/stage4_methodology_unexpected_tone.md, questions Q2–Q5.

[^12]: pilot_6_companies/reports/stage4_signoff_review.md *(not published)*.

[^13]: Tracker, Decision 47.

[^14]: Preregistration, section 5.

[^15]: Preregistration, sections 5 and 7.

[^16]: E/outputs_10_confirmatory_test/power_10.csv.

[^17]: E/outputs_13_outcome_sds/sd_13.csv.

[^18]: Tracker, Decision 23.

[^19]: pilot_6_companies/outputs_06_hypothesis_tests/results_primary_06.csv.

[^20]: pilot_6_companies/reports/stage5_pilot_results_interpretation.md.

[^21]: E/outputs_11_all52/results_all52_vs_46_11.csv; E/outputs_10_confirmatory_test/results_primary_10.csv.

[^22]: E/outputs_13_outcome_sds/sd_13.csv.

[^23]: E/outputs_10_confirmatory_test/results_sensitivity_10.csv.

[^24]: E/outputs_10_confirmatory_test/results_sensitivity_10.csv.

[^25]: E/outputs_10_confirmatory_test/results_sensitivity_10.csv.

[^26]: Tracker, rows 75 and 75a.

[^27]: docs/methodology/stage5_megacap_addendum_A1.md; E/outputs_10_confirmatory_test/results_secondary_10.csv.

[^28]: E/outputs_10_confirmatory_test/power_10.csv.

[^29]: Tracker, row 70.

[^30]: E/outputs_10_confirmatory_test/power_10.csv.

[^31]: E/outputs_13_outcome_sds/sd_13.csv; tracker, row 76a.

[^32]: Tracker, Decision 70.

[^33]: Tracker, rows 72 and 72a.

[^34]: E/outputs_10_confirmatory_test_asrun_2026-12-15/.

[^35]: E/outputs_12_leave_one_out/loo_h1_12.csv.

[^36]: E/outputs_11_all52/results_firm_by_firm_11.csv.

[^37]: E/outputs_10_confirmatory_test/results_firm_by_firm_10.csv and results_secondary_10.csv.

[^38]: E/outputs_16_wfc_exploratory/results_side_by_side_16.csv and wfc_h1_slope_16.csv; tracker, Decision 83i.
