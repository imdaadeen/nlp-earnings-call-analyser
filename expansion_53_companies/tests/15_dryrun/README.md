# Dry run of notebook 15 (Decision 81)

Notebook 15 redraws three saved H1 estimates (pilot, all 52, the 46) as Figure 1 of the write-up. It reads committed files only, so no synthetic data were needed: it was dry-run on 20 Dec 2026 on a scratch copy of the repository at `d51e865`, and that copy's outputs were discarded. The run of record is mine, in Colab.

## How
`python -I ../14_synthetic/run_notebook.py <copy>/expansion_53_companies/notebooks/15_figure1.ipynb` runs the code cells in order, skipping `%pip` and the push cell (pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, Python 3.13).

## Results
| Run | What happened | Checks |
|---|---|---|
| first | All six input hashes matched; the pilot manifest, `run_info_10.csv` and `run_info_11.csv` record the three results files; H1 calls 325, 3,068 and 2,660; plotted slopes +0.14, −0.28 and −0.34 pp, Holm p 1.00, 0.060 and 0.022. Files saved. | 15 of 15 |
| second | Stopped by the rerun rule | — |
