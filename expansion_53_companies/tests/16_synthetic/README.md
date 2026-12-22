# Synthetic test of notebook 16 (Decision 83)

Notebook 16 (Wells Fargo exploratory check) was tested before any WFC data existed. The test was run on 20 Dec 2026.

## What was tested
- **Data** (`make_synthetic.py MODE REPO_DIR`): a copy of the repository in `/tmp/t16_<MODE>/` with a stand-in WFC built from JPMorgan's rows of the 46-firm analysis table, relabelled WFC. Its four outcomes (`car_0_1`, `car_2_60`, `log_rv_ratio`, `sue_t1`) are replaced by noise; tone and controls are JPMorgan's. The stand-in has matching `run_info_09.csv`, tone file and `run_info_03.csv`, and notebook 16's five `None` hashes are filled in for it. The 46-firm and six-firm files are the real ones (their outcomes were already analysed in notebooks 10 and 11).
- **Modes:** `null` (seed 21), `planted` (WFC's CAR[0,+1] gets −3 pp per 1 SD of its own ΔNeg, seed 23) and `flip` (+15 pp per SD, implausibly large, only to exercise the other branch of the W7 reading rule, seed 29).
- **How:** `run_notebook.py <copy>/repo/expansion_53_companies/notebooks/16_wfc_exploratory.ipynb` runs the code cells in order, skipping `%pip` and the push cell.
- **Environment:** pandas 3.1.2, statsmodels 0.14.6, scipy 1.18.1, numpy 2.5.5, Python 3.13.

## Results
| Mode | WFC's own H1 slope (47) | H1 on the 47 | W7 reading | Checks |
|---|---|---|---|---|
| null | −0.15 pp, p 0.61 | −0.34 pp, DK p 0.005 | "does not change the H1 conclusion" | 73 of 73 |
| planted | −2.26 pp, p < 0.001 | −0.46 pp, DK p 0.0004 | "does not change the H1 conclusion" | 73 of 73 |
| flip | strongly positive | +0.20 pp, DK p 0.20 | "changes the H1 conclusion" | 73 of 73 |

In every mode, before fitting anything with WFC in it, the notebook reproduced H1–H4 of notebook 10 (46 firms) and notebook 11 (all-52) exactly: slope, both standard errors, both p-values and n, plus the H1 company bootstrap p (0.0275 and 0.0553).

## Other checks
- **Run-once guard:** a second run on the `null` copy stopped with "the WFC results have already been shown".
- **Not yet recorded:** on the real repository, the notebook stops at A1 because WFC's file hashes are still `None`. Nothing is fitted.

## Real data
No WFC data exists yet, so nothing was run on real WFC data. The 46-firm and all-52 numbers above are the saved runs of record, reproduced.
