# NLP Earnings Call Analyser

Does management sound gloomier than usual on an earnings call, and does the market care?

This project scores how negative management's answers are in the Q&A of an earnings call, compares each call with the same company's previous four, and tests whether an unexpected change goes with the share price reaction, later returns, volatility and the next earnings surprise. It covers 53 US mega caps (companies worth at least $200bn) and calls held up to September 2026.

**The short answer.** A gloomier Q&A than usual goes with a slightly weaker share price over two days, beyond what the earnings and revenue surprises explain. In the pre-registered test the difference is −0.34 percentage points for one standard deviation (95% range −0.59 to −0.10). There is no evidence that it predicts anything later. The effect is too small to trade on by itself. Its use is as a prompt to go back to the transcript.

**Read the full write-up: [Gloomier than usual](docs/writeup/writeup.md)**

![H1 estimates for the 46 and 53 companies, before and after adding the 2026 calls](docs/figures/h1_estimates.png)

## Results

### The pre-registered test

The hypotheses, model and sample rule were fixed before any outcome data was pulled. The method was developed on six other companies, then run on 46 companies that had played no part in it: 2,660 calls held January 2007 to December 2025.

| Hypothesis | Outcome | Predicted sign | Result |
|---|---|---|---|
| **H1** | Return on the call day and the next day | Negative | **Supported: −0.34 points (−0.59 to −0.10)**, Holm-adjusted p 0.022 |
| H2 | Return over days 2 to 60 | Negative | Inconclusive |
| H3 | Change in volatility | Positive | Inconclusive |
| H4 | Next quarter's earnings surprise | Negative | Inconclusive |

- **Steady sign.** All 17 planned checks give a negative estimate (−0.22 to −0.39), 16 of them with p below 0.05. Dropping any one company leaves it negative.
- **Less secure strength.** Counting "question" as a negative word cuts the estimate to −0.22, with a range that includes 0. Without Bank of America, Cisco or Palantir, two of the three significance measures rise just above 5%.

### Exploratory results, including 2026

Everything below was chosen after past results were known, so it cannot confirm the test above.

| Two day return for one standard deviation more negative wording, points (95% range) | Original 46 | All 53 |
|---|---|---|
| Finished study, calls held January 2007 to December 2025 | −0.34 (−0.59 to −0.10), the pre-registered test | −0.31 (−0.54 to −0.08) |
| Combined, calls held November 2006 to September 2026 | −0.34 (−0.56 to −0.13) | −0.28 (−0.57 to +0.01) |

- The 53 are the original 46, the six development companies and Wells Fargo, which the first screen missed. Their combined range just includes 0.
- The 2026 calls are about 5% of the total, so the combined figures cannot show whether they agree with earlier ones. On their own they give +0.82 for the 53 companies (−1.09 to +2.72), a range too wide to say.
- The other three outcomes stay inconclusive for both groups.

One standard deviation is 0.2112 percentage points, about one extra negative word in every 470. Method and full results of the update: [`annual_update/`](annual_update/).

### What moved the scores

The write-up also reads the calls behind the most unusual scores. These are examples and do not test anything.

- **Four calls from 2025.** JPMorgan's score jumped because its executives were talking about a recession. Palantir's jumped because they kept saying they solve customers' problems. Texas Instruments scored as calm on a call where four analysts asked why management sounded cautious, and the shares fell 14.5% against the market in two days. American Express named its main risk and held its guidance.
- **Four case studies from 2026.** Philip Morris and Mastercard were the two most negative companies on the 2026 list, and Eli Lilly and JPMorgan the two least negative. Each study covers the result, the words behind the score, guidance, the question that matters for forecasts, and what followed.
- **Ranking on tone alone did not sort returns.** This held for ten companies in 2025 and ten in 2026. Vocabulary with little to do with trading distorted five of the ten scores in 2025 and two in 2026.

A second write-up will look at the context behind the negative words.

## Method

The measure is **unexpected Q&A negativity (ΔNeg)**: the share of negative words in management's answers on a call, minus the company's average over its previous four eligible calls. Comparing each company with itself removes stable differences in house style and leaves the change. The Q&A is used because it is the part of the call management cannot script.

1. **Transcripts.** Speaker-turn transcripts from a pinned Hugging Face dataset, matched to companies by SEC CIK with fixed entity rules. Quarters missing from that dataset were filled, by one rule for every company, from a second licensed source (S&P Capital IQ Pro), with layout-only conversion rules and an overlap test against the main source.
2. **Tone.** Loughran-McDonald negative, positive and uncertainty word shares, scored separately for prepared remarks and Q&A, management speech only, with boilerplate, pleasantries and negated positives removed.
3. **Unexpected tone.** Each call's Q&A negativity minus the mean of the company's previous four eligible calls (oldest baseline call within 500 days; 400 days as a sensitivity).
4. **Event timing.** Day 0 comes from the 8-K Item 2.02 acceptance time on SEC EDGAR and the call start time, so the return window starts after the information is public, including for releases after the close.
5. **Outcomes and controls.** Returns in excess of SPY, realised volatility and standardised unexpected earnings from point-in-time analyst consensus. Every regression controls for the EPS and revenue surprise, pre-call momentum (CAR[−60,−2]), the tone baseline and Q&A length.
6. **Inference.** Company fixed effects, Driscoll-Kraay standard errors (robust to cross-sectional and serial correlation), quarter-clustered standard errors and a wild cluster bootstrap by company as checks, and a Holm correction across H1 to H4.

Each pipeline stage was frozen with SHA-256 hashes before the next stage's data was looked at, and every notebook checks the hashes of its inputs before it runs. Changes after the pre-registration are logged in its section 11 with a date and a reason. On 31 December 2026, after the analysis, the wording of three methodology documents was edited to remove tool names; the method was not changed. Both sets of hashes are in [`docs/methodology/README.md`](docs/methodology/README.md).

The 2026 update uses the same model and controls. It adds the calls held January to September 2026, 37 repaired transcripts and three early calls. What changed and why is in [`annual_update/README.md`](annual_update/README.md) and Table 9 of the write-up.

### How the finished study's samples compare

Each sample here is scaled by its own standard deviation (0.211 for the 46, 0.212 with Wells Fargo), so the figures can differ slightly from the tables above, which use 0.2112 throughout.

| Sample | Status | Calls | H1: CAR[0,+1] per 1 SD of ΔNeg | H2 to H4 |
|---|---|---|---|---|
| Pilot, 5 firms | Exploratory (used to develop the method) | 325 | +0.14 pp (95% CI −0.76 to +1.03) | Not significant |
| **46 held-out mega-caps** | **Confirmatory** | **2,660** | **−0.34 pp (−0.59 to −0.10); Holm p 0.022** | Not significant after Holm |
| All 52 pooled | Descriptive (includes the pilot firms) | 3,068 | −0.28 pp (−0.51 to −0.06); Holm p 0.060 | Not significant after Holm |
| 46 + Wells Fargo | Exploratory (WFC added after the confirmatory results were known) | 2,720 | −0.37 pp (−0.61 to −0.12); Holm p 0.015, for comparison only | Same signs, not significant |
| All 52 + Wells Fargo | Descriptive | 3,128 | −0.31 pp (−0.54 to −0.07); Holm p 0.041, for comparison only | Same signs, not significant |

The effect is weaker when the six development companies are added, and NVIDIA's own slope is positive. The Wells Fargo check was run after the main results were known, so it does not strengthen them. Result tables are in [`expansion_53_companies/`](expansion_53_companies/) and [`pilot_6_companies/`](pilot_6_companies/), with a [chart of the 17 planned checks](expansion_53_companies/outputs_14_exhibits/fig3_h1_sensitivities_14.png).

## Limitations

- **Survivorship.** Firms were chosen by their market capitalisation in November 2026, so the sample is today's largest companies looked at backwards. The result describes them, not the market as a whole.
- **A word list, not a language model.** The Loughran-McDonald dictionary counts words without context. It cannot tell a negative word used about a competitor from one used about the company's own outlook.
- **Small effect.** −0.34 pp per standard deviation is statistically detectable across 2,660 calls but modest next to the typical two day move.
- **Timing.** Most companies publish results and hold the call close together. Daily prices cannot separate the reaction to the Q&A from the reaction to the release.
- **One of four.** Only H1 is supported out of the four hypotheses.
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
│   ├── figures/                 the chart at the top of this page
│   └── data_dictionary/         how the pilot datasets connect
├── pilot_6_companies/           six-company development pilot
│   ├── notebooks/               notebooks 02 to 06 (tone, unexpected tone, data, variables, tests)
│   ├── outputs_06_hypothesis_tests/   result tables and forest plot
│   └── reports/                 interpretation of the pilot results
├── annual_update/               2026 update (exploratory): notebooks and results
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
