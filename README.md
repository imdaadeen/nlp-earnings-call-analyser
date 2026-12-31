# NLP Earnings Call Analyser

Does management sound gloomier than usual on an earnings call, and does the market care?

This project measures how the tone of management's answers on quarterly earnings calls changes from one call to the next, and tests whether an unexpected change predicts the share price reaction, later drift, volatility and next quarter's earnings surprise. The tests were pre-registered before any outcome data was pulled, developed on a six-company pilot and then run once on 46 held-out S&P 500 mega-caps (2,660 calls, 2007 to 2025).

**Main result.** When management's Q&A answers are more negative than that company's recent norm, the two-day abnormal return around the call is lower, beyond what the earnings and revenue surprise explain: about −0.34 percentage points per one standard deviation of unexpected negativity (95% CI −0.59 to −0.10, Holm-adjusted p = 0.022, wild cluster bootstrap p = 0.028). The effect is small, and the other three pre-registered hypotheses (drift, volatility, next-quarter surprise) are not supported. An exploratory check that adds Wells Fargo, which the frozen screen missed, leaves the H1 conclusion unchanged (−0.37 pp per SD, 95% CI −0.61 to −0.12).

**2026 update (exploratory).** Adding calls held to September 2026 gives −0.34 (95% CI −0.56 to −0.13) for the same 46 companies. For all 53 companies it gives −0.28 (−0.57 to +0.01), a range that just includes 0. The method and all results are in [`annual_update/`](annual_update/).

The full write-up is in [`docs/writeup/writeup.md`](docs/writeup/writeup.md). It covers the word count. A second write-up will follow on the context behind the negative words.

![H1 estimate in the pilot, all 52 firms and the 46 held-out firms](expansion_53_companies/outputs_15_figure1/fig1_h1_three_samples_15.png)

## Research question

Earnings calls have two parts: prepared remarks, which are scripted and legally reviewed, and the Q&A, where management answers analysts in real time. If anything in the language carries information the numbers do not, the Q&A is the likelier place for it.

The measure is **unexpected Q&A negativity (ΔNeg)**: the share of Loughran-McDonald negative words in management's Q&A answers on a call, minus the company's average over its previous four eligible calls, scaled by the sample standard deviation. Comparing each company with itself removes stable differences in house style (some management teams always sound cautious) and leaves the change.

| Hypothesis | Outcome | Predicted sign |
|---|---|---|
| H1 | Announcement return, CAR[0,+1] | negative |
| H2 | Post-call drift, CAR[+2,+60], given CAR[0,+1] | negative |
| H3 | Change in volatility, log RV[+2,+61] / RV[−61,−2] | positive |
| H4 | Next quarter's standardised earnings surprise | negative |

## Method

1. **Transcripts.** Speaker-turn transcripts from a pinned Hugging Face dataset, matched to companies by SEC CIK with fixed entity rules. Quarters missing from that dataset were filled, by one rule for every company, from a second licensed source (S&P Capital IQ Pro), with layout-only conversion rules and an overlap test against the main source.
2. **Tone.** Loughran-McDonald negative, positive and uncertainty word shares, scored separately for prepared remarks and Q&A, management speech only, with boilerplate, pleasantries and negated positives removed.
3. **Unexpected tone.** Each call's Q&A negativity minus the mean of the company's previous four eligible calls (oldest baseline call within 500 days; 400 days as a sensitivity).
4. **Event timing.** Day 0 comes from the 8-K Item 2.02 acceptance time on SEC EDGAR and the call start time, so the return window starts after the information is public, including for releases after the close.
5. **Outcomes and controls.** Returns in excess of SPY, realised volatility and standardised unexpected earnings from point-in-time analyst consensus. Every regression controls for the EPS and revenue surprise, pre-call momentum (CAR[−60,−2]), the tone baseline and Q&A length.
6. **Inference.** Company fixed effects, Driscoll-Kraay standard errors (robust to cross-sectional and serial correlation), quarter-clustered standard errors and a wild cluster bootstrap by company as checks, and a Holm correction across H1 to H4.

Each pipeline stage was frozen with SHA-256 hashes before the next stage's data was looked at, and every notebook checks the hashes of its inputs before it runs. Changes after the pre-registration are logged in its section 11 with a date and a reason. On 31 December 2026, after the analysis, the wording of three methodology documents was edited to remove tool names; the method was not changed. Both sets of hashes are in [`docs/methodology/README.md`](docs/methodology/README.md).

## Results

| Sample | Status | Calls | H1: CAR[0,+1] per 1 SD of ΔNeg | H2 to H4 |
|---|---|---|---|---|
| Pilot, 5 firms | Exploratory (used to develop the method) | 325 | +0.14 pp (95% CI −0.76 to +1.03) | Not significant |
| **46 held-out mega-caps** | **Confirmatory** | **2,660** | **−0.34 pp (−0.59 to −0.10); Holm p 0.022** | Not significant after Holm |
| All 52 pooled | Descriptive (includes the pilot firms) | 3,068 | −0.28 pp (−0.51 to −0.06); Holm p 0.060 | Not significant after Holm |
| 46 + Wells Fargo | Exploratory (WFC added after the confirmatory results were known) | 2,720 | −0.37 pp (−0.61 to −0.12); Holm p 0.015, for comparison only | Same signs, not significant |
| All 52 + Wells Fargo | Descriptive | 3,128 | −0.31 pp (−0.54 to −0.07); Holm p 0.041, for comparison only | Same signs, not significant |

The 2026 update adds two exploratory rows, on the 0.2112 scale and with 37 repaired transcripts:

| Sample | Calls | H1: CAR[0,+1] per 1 SD of ΔNeg |
|---|---|---|
| 46 companies, calls to September 2026 | 2,830 | −0.34 pp (−0.56 to −0.13) |
| All 53 companies, calls to September 2026 | 3,320 | −0.28 pp (−0.57 to +0.01) |

In the first table, each sample is scaled by its own ΔNeg standard deviation (0.211 pp for the 46, 0.212 pp with WFC), so the rows are close to, but not exactly in, the same units. The write-up puts every sample on the 0.2112 scale, where the last row reads −0.31 (−0.54 to −0.08). Only the 46-firm row is the pre-registered test.

What holds up:

- **Not driven by one company.** Dropping each of the 46 firms in turn leaves the H1 slope negative with p < 0.05 every time (range −0.39 to −0.25 pp; exploratory check).
- **Robust to the pre-specified sensitivities.** The sign is stable across 17 pre-specified variations of the measure, window, controls and sample ([sensitivity figure](expansion_53_companies/outputs_14_exhibits/fig3_h1_sensitivities_14.png)).
- **Unchanged by adding Wells Fargo.** With WFC added to the 46 (60 calls, 2.2% of the H1 sample), H1 stays negative with Driscoll-Kraay, quarter-clustered and company bootstrap p-values all below 0.05. WFC's own slope is −1.23 pp per SD (Newey-West p 0.013; descriptive). This check was run after the confirmatory results were known, so it does not strengthen the confirmatory evidence.
- **The design behaves as expected.** The EPS surprise predicts the announcement return with the usual sign, which suggests the timing and outcome construction are sound.

What does not:

- No evidence that tone predicts drift over the following quarter, a change in volatility or next quarter's earnings surprise.
- The effect weakens when the six pilot firms are added. NVIDIA's own slope is positive.

Full result tables are in [`expansion_53_companies/`](expansion_53_companies/) and the pilot's in [`pilot_6_companies/`](pilot_6_companies/).

## Limitations

- **Survivorship.** Firms were chosen by their market capitalisation in November 2026, so the sample is today's largest companies looked at backwards. The result describes them, not the market as a whole.
- **A word list, not a language model.** The Loughran-McDonald dictionary counts words without context. It cannot tell a negative word used about a competitor from one used about the company's own outlook.
- **Small effect.** −0.34 pp per standard deviation is statistically detectable across 2,660 calls but modest next to the typical two-day move.
- **One of four.** Only H1 is supported out of four confirmatory hypotheses.
- **A corrected first run.** After the first confirmatory run, a conversion error was found in the second-source transcripts (a legal notice was being counted as management text). It was corrected and both runs are reported; H1 holds in both ([first run](expansion_53_companies/outputs_10_confirmatory_test_asrun_2026-12-15/)).
- **One firm missing from the sampling frame.** Wells Fargo met the screen's threshold but was not in the frozen screen. The confirmatory sample was not changed. Adding it in an exploratory check, with its rules fixed before any WFC outcome was computed, leaves the H1 conclusion unchanged (notebook 16).

## Repository layout

```text
nlp-earnings-call-analyser/
├── README.md
├── DATA.md                      data sources, what is not included and how to obtain it
├── LICENSE                      MIT, for the code only
├── requirements.txt
├── .env.example                 settings template (copy to .env; .env is git-ignored)
├── config/data_sources.yaml     pinned dataset revision, dictionary and file hashes
├── src/                         hash checker and data-dictionary generator
├── docs/
│   ├── methodology/             frozen pre-registration, Addendum A1, Stage 4 tone method
│   ├── writeup/                 the write-up, its figures and the data behind them
│   └── data_dictionary/         how the pilot datasets connect
├── pilot_6_companies/           six-company development pilot
│   ├── notebooks/               notebooks 02 to 06 (tone, unexpected tone, data, variables, tests)
│   ├── outputs_06_hypothesis_tests/   result tables and forest plot
│   └── reports/                 interpretation of the pilot results
├── annual_update/               calls held to September 2026 (exploratory): notebooks and results
└── expansion_53_companies/      mega-cap sample (confirmatory test)
    ├── notebooks/               notebooks 01 to 16, in pipeline order
    ├── outputs_10_ … 16_ …/     result tables and figures (16: Wells Fargo, exploratory)
    ├── tests/                   synthetic-data tests run before each real run
    └── data/reference/          the 53-company universe (tickers only)
```

## Running the code

The notebooks were written for Google Colab. Their code is published as it was run, except that comment headings were simplified (notebook 05's search for one of them was updated to match), a line naming design tools was removed from some introductions, and the expansion and annual update notebooks here name this repository in `GITHUB_REPO`. The expansion notebooks have pushing turned off (`PUSH_TO_GITHUB = False`); the annual update notebooks never push. They read licensed inputs from Google Drive and, in the expansion, the runs cloned and pushed to the author's working repository, so **they will not run end to end from this repository alone**. See [DATA.md](DATA.md) for what each step needs and where to get it.

To rerun the pipeline you need your own access to the licensed inputs (S&P Capital IQ Pro for consensus estimates and the second-source transcripts), then run the expansion notebooks in order, 01 to 15, as described in [`expansion_53_companies/README.md`](expansion_53_companies/README.md). The five annual update notebooks also read the finished study from a fixed commit of the private repository; see [`annual_update/README.md`](annual_update/README.md). The Wells Fargo check reruns notebooks 01 to 09 with `SAMPLE = "wfc"` and then runs notebook 16. The analysis notebooks (10 to 16) were each tested on synthetic outcomes before their one real run; the tests are in [`expansion_53_companies/tests/`](expansion_53_companies/tests/) and also need the row-level analysis file, which is not published.

The result tables and figures here are the saved outputs of the logged runs. They have not been regenerated from this public copy, and nothing in this repository has been run end to end outside the original environment.

Commit hashes, pull request numbers and "Decision" numbers that appear in the notebooks and method documents refer to the private working repository and its decision log. Some files also cite internal documents that are not published here.

## Data sources

Transcripts: Hugging Face `zcyeee/sp500-earnings-call-turns` (revision `4d654ea`). Sentiment words: Loughran-McDonald Master Dictionary. Prices: Yahoo Finance. Event times: SEC EDGAR. Factors: Kenneth R. French Data Library. Consensus estimates and second-source transcripts: S&P Capital IQ Pro.

Source for consensus-based variables and second-source transcripts: S&P Global Market Intelligence. No raw or row-level S&P Capital IQ data is included; see [DATA.md](DATA.md).

## Tools

Python 3 (pandas, NumPy, statsmodels, SciPy, matplotlib) in Google Colab.
