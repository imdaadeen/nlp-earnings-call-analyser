# Synthetic test of notebook 12 (Decision 75)

Notebook 12 (leave-one-company-out check of H1, exploratory) was tested on synthetic outcomes before its real run, so that no leave-one-out result on real data was seen while it was being built. The test was run on 16–19 Dec 2026.

## What was tested
- **Data** (`make_synthetic.py MODE REPO_DIR`): a copy of the repository in `/tmp/t12_<MODE>/` in which `car_0_1` in both `analysis_09.csv` files (46 firms and the six pilot firms) is replaced by noise (SD 6%; missing values kept). Tone and controls are real. The saved H1 rows of `results_primary_10.csv` and `results_primary_11.csv` are replaced by H1 fits computed in the script with notebook 10's own functions, and the run_info files and notebook 12's expected hashes are pointed at the synthetic files. Nothing else in notebook 12 changes.
- **Modes:** `null` (seed 7), `planted_all` (−1.0 pp per SD in every firm, seed 11), `planted_one` (−15 pp per SD in CSCO only, seed 13).
- **How:** `run_notebook.py <copy>/repo/expansion_53_companies/notebooks/12_leave_one_out_h1.ipynb` runs the code cells in order, skipping `%pip` and the push cell.
- **Environment:** pandas 3.1.2, statsmodels 0.14.6, scipy 1.18.1, numpy 2.5.5, Python 3.13.

## Results
| Mode | Full-sample H1 (46) | Reading (46 firms) | Checks |
|---|---|---|---|
| null | +0.27 pp | "rule not met by any drop: the full-sample slope is not negative with DK p < 0.05" | 27 of 27 |
| planted_all | −1.22 pp | "not driven by one company"; all 46 (and 52) drops negative with DK p < 0.05 | 27 of 27 |
| planted_one | −0.47 pp | "one company matters: dropping CSCO…"; without CSCO b = −0.06 pp, DK p 0.62, bootstrap p 0.50 | 27 of 27 |

In every mode the notebook reproduced the reference H1 rows exactly (b, both SEs, p, and the bootstrap p) before dropping any company.

## Real data
Only Part B (the full-sample reproduction) was run on the real files. It matches the runs of record exactly: 46 firms b = −0.0034490609, bootstrap p 0.0275 (notebook 10, Decision 72a); all-52 b = −0.0028396879, bootstrap p 0.0553 (notebook 11, Decision 73). No leave-one-out fit was run on real data; that is Imdaad's Colab run.
