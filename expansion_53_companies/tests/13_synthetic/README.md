# Synthetic test of notebook 13 (Decision 76)

Notebook 13 (outcome SDs for the write-up, descriptive) was tested on synthetic outcomes before its real run, so that its numbers on real data are first produced by Imdaad's logged Colab run. The test was run on 19 Dec 2026.

## What was tested
- **Data** (`make_synthetic.py MODE REPO_DIR`): a copy of the repository in `/tmp/t13_<MODE>/` in which the four outcomes (`car_0_1`, `car_2_60`, `log_rv_ratio`, `sue_t1`) in both `analysis_09.csv` files (46 firms and the six pilot firms) are replaced by pure noise with known SDs (6%, 12%, 0.40 log points, 50 bp; missing values kept; seed 23). Tone and the other controls are real. The saved slopes (b, n, k) for H1–H4 in `results_primary_10.csv` and `results_primary_11.csv` are replaced by fits computed in the script with notebook 10's own `fit` function, and the run_info files and notebook 13's expected hashes are pointed at the synthetic files. Nothing else in notebook 13 changes.
- **Modes:** `known_sd` (as above) and `bad_slope` (as above, but notebook 10's saved H3 slope is moved by 1e-9, which must stop the notebook).
- **How:** `run_notebook.py <copy>/repo/expansion_53_companies/notebooks/13_outcome_sds.ipynb` runs the code cells in order, skipping `%pip` and the push cell.
- **Environment:** pandas 3.1.2, statsmodels 0.14.6, scipy 1.18.1, numpy 2.5.5, Python 3.13.

## Results
| Mode | What happened | Checks |
|---|---|---|
| known_sd | Every refit reproduced the reference slope (difference 0 at 12 significant figures); n and k matched (46 firms 2,660 / 2,874, k 52–53; all-52 3,068 / 3,282, k 58–59). Raw and residual SDs landed on the planted values: H1 5.96–5.98 pp (true 6), H2 12.11–12.19 pp (12), H3 39.8–40.0 log points × 100 (40), H4 49.99–50.06 bp (50). | 61 of 61; files saved |
| bad_slope | Stopped at "46: H3 refit slope = saved slope"; nothing saved | 1 failed, by design |
| known_sd, second run | Stopped by the rerun rule ("Type a reason in RERUN_REASON") | — |

## Real data
Nothing in notebook 13 was run on the real files. The real run is Imdaad's in Colab.
