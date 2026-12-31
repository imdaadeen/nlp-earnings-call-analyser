# Pilot datasets: what each file is and how they connect

To list every column of the pilot CSVs in this repository, with its type and an example, run `python src/make_data_dictionary.py pilot_6_companies pilot_schema_auto.md` from the repository root. This page explains what the files are, their keys and the variables that matter. Exact definitions are in the methodology documents named in each section.

Paths are relative to `pilot_6_companies/`.

## Lineage

```text
Hugging Face transcripts (4d654ea) + LM dictionary
        │  notebook 02
        ▼
outputs_02_lm_baseline/lm_scores_call_section.csv      748 rows = 374 calls × 2 sections
        │  notebook 03
        ▼
outputs_03_unexpected_tone/unexpected_tone.csv         1,122 rows = 374 calls × 3 units
        │  notebook 04  (+ Capital IQ, Yahoo, SEC EDGAR)
        ▼
outputs_04_pilot_data/calls_04.csv (325) , firm_quarters_04.csv (334)
        │  notebook 05  (+ Fama-French factors)
        ▼
outputs_05_analysis_variables/analysis_05.csv (325) , firm_quarters_05.csv (334)
        │  notebook 06
        ▼
outputs_06_hypothesis_tests/results_*.csv
```

Each `run_info*.csv` records the SHA-256 of the inputs it read and the outputs it wrote, so every result can be traced back.

## outputs_02_lm_baseline/lm_scores_call_section.csv (Stage 3)

- **Grain:** one row per call × section (`prepared`, `qa`). Key: `symbol`, `call_date`, `section`.
- **Score sets:** `raw_*` (dictionary hits as is), `adj_*` (after removing boilerplate, pleasantries and negated positives; also excludes "question/questions"), `adjnq_*` (adjusted but keeps "question(s)"; sensitivity).
- **Per set:** `*_total_words`, `*_pos`, `*_neg`, `*_unc` (counts), `*_pos_pct`, `*_neg_pct`, `*_unc_pct` (100 × count ÷ words), `*_net_tone` ((pos − neg) ÷ (pos + neg)), `*_tone_pct` (100 × (pos − neg) ÷ words), `*_coverage_pct`.
- **Flags:** `excluded`, `exclusion_reason` (e.g. under 200 words), `structure_caveat` (Amazon prepared remarks), `is_tesla`.
- Method: notebook 02 and tracker Decisions 2–9. No transcript text is stored.

## outputs_03_unexpected_tone/unexpected_tone.csv (Stage 4, authoritative)

- **Grain:** one row per call × unit (`qa`, `prepared`, `call` = whole call). Key: `symbol`, `call_date`, `unit`.
- **Core measures:** `adj_neg_pct`, `adj_tone_pct` (current call); `*_base` (mean of the previous four eligible calls); `adj_dneg` = `adj_neg_pct` − `adj_neg_pct_base` (**primary measure, unit `qa`**); `adj_dtone`; `adjnq_dneg`, `adjnq_dtone` (sensitivity).
- **Baseline detail:** `eligible`, `delta_reason`, `base_n`, `base_first_date`, `base_last_date`, `baseline_span_days`, `within_400d` (strict sensitivity).
- **Stage 5 input:** `unit == "qa"` and `adj_dneg` not missing = 325 rows (AAPL 73, MSFT 73, AMZN 68, NVDA 66, META 45).
- The Parquet file holds the same data; the CSV is authoritative (Decision 21).
- Method: `docs/methodology/stage4_methodology_unexpected_tone.md`; limitations L1–L10 in `reports/stage4_signoff_review.md` (not published).

## outputs_04_pilot_data/ (data pull)

| File | Grain | Contents |
|---|---|---|
| `calls_04.csv` | 325 calls | Matched fiscal quarter, release 8-K (`release_accession`, `t_release_et`), call time (`t_call_et_final`, `t_call_source`), event day 0 (`day0`, `timing_rule`) and timing flags (`release_call_split`, `release_time_unknown`, `intraday_call`, …) |
| `firm_quarters_04.csv` | 334 firm-quarters | Capital IQ actual and consensus EPS (Normalized) and revenue: mean, median, high, low, SD, number of estimates; rounding flags; release and call times. **Contains Capital IQ values.** |
| `edgar_8k_item202_04.csv` | 428 filings | SEC 8-K Item 2.02 filings (accession number, acceptance time UTC and ET) |
| `spotcheck_consensus_dates.csv`, `spotcheck_prices.csv` | 10 rows each | Random quarters checked by hand against Capital IQ |

Timing rules and exceptions: `reports/notebook04_timing_exceptions.md`, pre-registration sections 3–4.

## outputs_05_analysis_variables/analysis_05.csv (analysis dataset)

- **Grain:** 325 calls (the Stage 5 sample). Key: `symbol`, `call_date`. Parquet copy with identical data.
- **Tone:** `adj_dneg`, `dneg_std` (standardised, the regressor), `adjnq_dneg(_std)`, `dneg_std_within` (within-firm SD; sensitivity).
- **Outcomes:** `car_0_1` (H1), `car_2_60` (H2), `log_rv_ratio` (H3), `sue_t1` (H4). Alternatives: `bhar_*`, `car_ff_*` (Fama-French), `log_rv_ratio_spy`, `*_no` variants.
- **Controls:** `sue_t`, `rev_surprise_t`, `car_m60_m2`, `adj_neg_pct_base`, `log_qa_words`.
- **Inputs kept for audit:** prices and dates used for SUE (`price_m2_t`, …), `eps_actual_t`, `eps_mean_t`, `rev_actual_t`, `rev_mean_t` (**Capital IQ values**).
- **Sample flags:** `in_h1_h2`, `s_within_400d`, `s_excl_2008_10`, `s_excl_sparse`, `s_excl_split`, `s_excl_inferred`.
- Definitions: pre-registration sections 5–9 and its section 11 deviations log (Decisions 33–35).

`firm_quarters_05.csv` (334 rows) holds SUE and revenue surprise per firm-quarter, including `rev_surprise_t1`, which is out of the H4 scope (Decision 34).

## outputs_06_hypothesis_tests/

| File | Contents |
|---|---|
| `results_primary_06.csv` | H1–H4: coefficient per 1 SD of ΔNeg, Driscoll-Kraay CI and p, Holm p, quarter-cluster p, wild bootstrap p |
| `results_h2_unconditional_06.csv` | H2 without the CAR[0,+1] control (secondary) |
| `coefficients_full_06.csv` | All coefficients, including controls |
| `results_firm_by_firm_06.csv` | Firm-level slopes: 5 firms plus an inverse-variance pooled estimate, for each of H1–H4 (24 rows) |
| `results_sensitivity_06.csv` | The 13 pre-registered sensitivities |
| `forest_firm_by_firm_06.png` | Forest plot of firm and pooled estimates |
| `checks_06.csv` | 16 automated checks |
| `bootstrap_correction_2026-12-12/` | Tie-corrected wild-bootstrap p-values (Decision 38) |

Interpretation: `reports/stage5_pilot_results_interpretation.md`.
