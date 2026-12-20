# Synthetic test of notebook 14 (Decision 79)

Notebook 14 builds Table 1 (firms and estimation-sample calls by GICS sector and by period) and Figure 3 (the H1 estimate and its 17 pre-specified checks) for the write-up. It is descriptive: it counts rows and redraws saved estimates, and computes no test. It was tested on 19 Dec 2026 with a made-up sector export, so that the first table built from the real Capital IQ sectors is produced by Imdaad's logged Colab run.

## What was tested
- **Data** (`make_synthetic.py MODE REPO_DIR OUT_CSV`): a sector export for the 52 firms with random sectors (seed 14), an exchange prefix on every fifth ticker (`NasdaqGS:AAPL`), and the Berkshire row the screen includes. The committed analysis and results files are the real ones; the sectors are not.
- **Modes:** `good`; `missing` (Cisco left out, must stop); `bad_sector` (one sector misspelt, must stop).
- **How:** `GICS_FILE=<export> python run_notebook.py <copy>/repo/expansion_53_companies/notebooks/14_exhibits.ipynb` runs the code cells in order, skipping `%pip` and the push cell.
- **Environment:** pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, Python 3.13.

## Results
| Mode | What happened | Checks |
|---|---|---|
| good | Estimation samples matched notebooks 10 and 11 (46 firms 2,660 / 2,874; all 52 3,068 / 3,282); sector and period totals matched them; firm totals 46 and 52; Figure 3 had the primary and 17 checks, all negative (−0.39 to −0.22 pp). Files saved. | 32 of 32 |
| missing | Stopped: "export: exactly the 52 firms" (missing CSCO) and the totals checks; nothing saved | 5 failed, by design |
| bad_sector | Stopped: "every sector is a GICS sector" ("Information Tech"); nothing saved | 2 failed, by design |
| good, second run | Stopped by the rerun rule | — |

The first `good` run found that the period panel's firm total summed firms across periods (164). It now counts each firm once; the sector check also confirms each firm sits in one sector.

## Real data
The synthetic test did not use the real sector export. The real run is Imdaad's in Colab.
