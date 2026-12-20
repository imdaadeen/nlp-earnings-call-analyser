# Six-company pilot (development sample)

Apple, Microsoft, NVIDIA, Amazon, Meta and Tesla, 374 calls from January 2006 to May 2025. The pilot was used to build and test the method before the confirmatory run, so its results are **exploratory**. Tesla's transcripts have unreliable prepared-remarks/Q&A labels, so Tesla has no Q&A ΔNeg and five firms (325 calls) enter the hypothesis tests.

## Notebooks

| # | Notebook | What it does |
|---|---|---|
| 02 | `02_lm_sentiment_baseline` | Loughran-McDonald scores per call and section, management speech only |
| 03 | `03_unexpected_tone` | ΔNeg against the four-call baseline, with a manual review of the 20 most extreme calls and a list of the measure's limitations (L1 to L10) |
| 04 | `04_pilot_data_pull` | Event timing from SEC EDGAR, prices, consensus |
| 05 | `05_analysis_variables` | Abnormal returns, volatility, earnings surprises, controls |
| 06 | `06_hypothesis_tests` | H1 to H4 with Driscoll-Kraay, quarter-clustered and wild bootstrap inference |

Printed outputs have been cleared from the published copy of notebook 03. `06_hypothesis_tests.ipynb` is the version with corrected bootstrap tie-counting; the corrected p-values are in `outputs_06_hypothesis_tests/bootstrap_correction_2026-12-12/`.

## Findings

All four hypotheses are null in the pilot. The 95% intervals rule out two-day return effects more negative than about −0.76 pp per SD of ΔNeg, but cannot rule out an economically meaningful drift. Two exploratory patterns (the drift slope outside 2008–10, and NVIDIA's positive firm-level H1 slope) were carried forward as pre-registered secondary questions in Addendum A1, not as findings. The full interpretation is in [`reports/stage5_pilot_results_interpretation.md`](reports/stage5_pilot_results_interpretation.md).
