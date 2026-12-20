# Synthetic test of notebook 10 (Decision 70)

Notebook 10 was tested **before its one real run**, on synthetic outcomes only, so that no real tone–outcome statistic was seen while it was being built. The test was run in a separate environment on 15 Dec 2026, between 06:15 and 06:28 UTC. The real run came later (commit `8f2a9ab`, 18:19 UTC, code `805fa9a`).

## What was tested
- **Code tested:** `10_confirmatory_test.ipynb` exactly as in commit `82819a8` (PR 49). In each copy, the two expected hashes of `analysis_09.csv` and `run_info_09.csv` were swapped for the synthetic files' hashes. Nothing else was changed.
- **Input repository state:** `main` at `10913f3`.
- **Data** (`make_synthetic.py`):
  - In a copy of the repository, every return, volatility and earnings column of `analysis_09.csv` was replaced by random noise. This covers CAR, BHAR, FF3, RV, SUE, revenue surprise and the raw EPS and price inputs. Missing values were kept where they were.
  - The tone columns are real.
  - Seed 7 was used for `null` and seed 11 for `planted`.
  - The synthetic `analysis_09.csv` hash is `9b12819b9e80…` for null.
- **Environment:** pandas 3.1.2, statsmodels 0.14.6, scipy 1.18.1, numpy 2.5.3, Python 3.13.

## Results
| Test | Result |
|---|---|
| Null run (no effect anywhere) | All 27 checks pass. Every H1–H4 result is "indeterminate". Rebuilt Δs reproduce the frozen tone exactly (2,880 Q&A Δs). |
| Planted effects | H1, planted −1.0 pp per SD: estimated −0.92 pp (95% CI −1.15 to −0.69), "supported". H3, planted +3% per SD: estimated +3.1%. H2 and H4 (no effect planted): "indeterminate". Bootstrap p floors at 1/10,000, never 0. |
| Run-once guard | A second run stops with the STOP message. A marker with no "results shown" time, as after a crash, gives `run_kind = rerun_after_technical_failure` and the run completes. |
| Company bootstrap size, null, no quarter shocks (600 replications, 399 draws) | Rejects 5.0% at the 5% level. The quarter bootstrap rejects 4.5%. |
| Same, with quarter shocks common to all firms (400 replications) | The company bootstrap rejects 8.0%; it does not protect against shocks within a quarter. Driscoll-Kraay and quarter clustering do (section 7). |
| S2, null of a common slope with quarter shocks (300 replications, 199 draws) | The quarter bootstrap rejects 4.7%; the asymptotic HC1 Wald test rejects 15.7%. This is why A1 uses the bootstrap. |

## Follow-up of 15 Dec 2026, evening (code only, after the real run)
- A hard stop was added before saving: if any check fails, nothing is saved or pushed.
- The notebook was rerun on a fresh null copy. Its results are identical to the morning run, with 27 of 27 checks.
- A forced failed check was tested and stops the notebook before anything is saved.

## Files
- `make_synthetic.py null|planted REPO_DIR NOTEBOOK`: builds the synthetic copy in `/tmp/t10_<mode>/`.
- `size_company_bootstrap.py R B QUARTER_SHOCK_SD`: the bootstrap size check. It needs a fresh null copy that has not been run yet.
- `size_s2_bootstrap.py`: the S2 size check.

The notebook's code cells were run in order from `<copy>/repo/expansion_53_companies/notebooks/`, skipping `%pip` lines.
