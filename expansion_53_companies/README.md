# Mega-cap sample: confirmatory test

The pilot pipeline applied, unchanged, to S&P 500 companies with a market capitalisation of at least US$200bn on 30 November 2026 (53 companies). The six pilot firms are held out, and Berkshire Hathaway is excluded because it holds no quarterly earnings calls, which leaves **46 firms for the confirmatory test**. The rules were fixed in advance in the [pre-registration](../docs/methodology/stage5_preregistration_v3.1_FROZEN.md) and [Addendum A1](../docs/methodology/stage5_megacap_addendum_A1.md).

## Pipeline

| Step | Notebook | What it does | Published output |
|---|---|---|---|
| 1 | `01_universe_entity_check` | Matches calls to companies by SEC CIK, removes duplicates and calls from other entities, reports coverage | none (per-call) |
| 2 | `02_lm_sentiment_baseline` | Dictionary scores per call and section; first re-scores the pilot and must match it exactly | none (per-call) |
| 2b | `02b_section_label_audit` | Flags calls where the prepared-remarks/Q&A boundary looks wrong | none (per-call) |
| 3 | `03_unexpected_tone` | ΔNeg against the four-call baseline; reproduces the pilot first | none (per-call) |
| 4 | `04_capiq_conversion`, `04d_overlap_diagnostic` | Converts second-source transcripts for gap quarters with layout-only rules and tests them against overlapping calls in the main source | none (licensed) |
| 5 | `05_score_capiq_fills` | Scores the filled calls with notebook 02's own code | none (licensed) |
| 6 | `06_release_timing` | Day 0 from the 8-K acceptance time and the call start time | none (per-call) |
| 7 | `07_prices_consensus_list` | First outcome-data step; stops unless tone and timing are the frozen files. Prices, factors, consensus request list | none |
| 8 | `08_consensus_import` | Matches consensus exports to firm-quarters and audits them | none (licensed) |
| 9 | `09_analysis_variables` | Returns, volatility, earnings surprises and controls | none (licensed) |
| 10 | `10_confirmatory_test` | Pre-registered H1 to H4, sensitivities and the Addendum A1 questions. Runs once; a rerun needs a logged reason | [`outputs_10_confirmatory_test/`](outputs_10_confirmatory_test/) |
| 11 | `11_all52_test` | The same model on all 52 firms (46 plus the pilot six). Descriptive, not an independent test | [`outputs_11_all52/`](outputs_11_all52/) |
| 12 | `12_leave_one_out_h1` | Drops each company in turn and refits H1 (exploratory) | [`outputs_12_leave_one_out/`](outputs_12_leave_one_out/) |
| 13 | `13_outcome_sds` | Outcome standard deviations for interpreting effect sizes | [`outputs_13_outcome_sds/`](outputs_13_outcome_sds/) |
| 14 | `14_exhibits` | Table 1 (firms and calls by sector and period) and the sensitivity figure | [`outputs_14_exhibits/`](outputs_14_exhibits/) |
| 15 | `15_figure1` | H1 in the pilot, all 52 and the 46 | [`outputs_15_figure1/`](outputs_15_figure1/) |

The universe is in [`data/reference/megacap_universe_2026-11-30.csv`](data/reference/megacap_universe_2026-11-30.csv).

## Result files

| File | Contents |
|---|---|
| `results_primary_*.csv` | H1 to H4: slope, Driscoll-Kraay and quarter-clustered intervals, wild cluster bootstrap p, Holm-adjusted p and the reading |
| `results_sensitivity_*.csv` | The pre-specified robustness and data-quality checks |
| `results_secondary_*.csv` | Addendum A1: S1 (does the drift slope differ in 2008–10?) and S2 (do H1 slopes differ across companies?) |
| `results_firm_by_firm_*.csv`, `forest_firm_by_firm_*.png` | Per-company slopes (descriptive) |
| `coefficients_full_*.csv` | Every coefficient of every primary model |
| `power_*.csv` | Minimum detectable effects |
| `outputs_10_confirmatory_test_asrun_2026-12-15/` | The first confirmatory run, before a transcript conversion error was corrected. Kept for the record; H1 is supported in both runs |

Coefficients are in return units (−0.00345 = −0.345 percentage points) per one standard deviation of ΔNeg.

## Tests before each real run

Notebooks 10, 12, 13 and 14 were run on synthetic outcomes, with the real tone and noise in place of returns, earnings and volatility, before their single real run. A planted effect had to be recovered and a null had to come back null. Notebook 15 was dry-run on committed files. See [`tests/`](tests/).

## Running the notebooks

They were written for Google Colab. Each one clones the working repository named in its first cell (`GITHUB_REPO`) using a `GITHUB_TOKEN` Colab Secret, reads licensed inputs from Google Drive, writes its outputs and pushes them back. To run them yourself, point `GITHUB_REPO` at your own copy and obtain the inputs listed in [DATA.md](../DATA.md).
