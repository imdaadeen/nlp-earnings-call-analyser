# Annual update, calls held to September 2026

This folder adds the calls held January to September 2026 to the finished study. It covers all 53 companies. Everything here is exploratory. The confirmed result is still the pre-registered test on 46 companies: −0.34 (95% range −0.59 to −0.10).

| H1: two day return for one standard deviation more negative wording, points | 53 companies | Original 46 |
|---|---|---|
| Finished study, calls held January 2007 to December 2025 | −0.31 (−0.54 to −0.08) | −0.34 (−0.59 to −0.10) |
| Combined, calls held November 2006 to September 2026 | −0.28 (−0.57 to +0.01) | −0.34 (−0.56 to −0.13) |

The combined estimate for all 53 companies has a range that just includes 0. The 2026 calls are only 5% of the total, so the combined number cannot show whether they agree with earlier ones. On their own they give +0.82 (−1.09 to +2.72), a range too wide to say.

## Method

- **Model.** The finished study's model, with the same controls and company effects, and one tone effect for all calls.
- **Scale.** One standard deviation is 0.2112 percentage points for both groups of companies.
- **Past calls.** 37 transcripts were repaired: 25 that the finished study had to leave out and 12 that it had read wrongly. Three early calls were added (Disney, Oracle and Microsoft, November 2006 to January 2007). Microsoft's speakers were inferred, because no source names them.
- **Ranges.** Driscoll-Kraay standard errors with 4 lags, as in the finished study. Two estimates use errors grouped by company instead, H1 for the 53 and H2 for the 46, because the usual method narrowly missed a coverage mark set in advance (92.7% and 92.9% against 93%). With the usual method, H1 for the 53 would be −0.51 to −0.06.
- **What was known.** Past results were known when the 53 companies, the repairs, the early calls and the combined analysis were chosen. The combined analysis was fixed on 23 December 2026, before any 2026 tone, return or result was calculated.
- **One run.** Notebook 05 ran once on 2026 data, on 30 December 2026.

All four outcomes, the 2026 calls alone and every side check are in [`outputs/report.md`](outputs/report.md). The same estimates are in [`outputs/results.csv`](outputs/results.csv), as fractions rather than percentage points.

## Files

| File | What it does |
|---|---|
| `01_transcripts.ipynb` | Reads the transcripts and lists who said what |
| `02_release_times.ipynb` | Finds the results announcement and sets day 0 |
| `03_consensus.ipynb` | Matches each call to its analyst consensus |
| `04_variables.ipynb` | Scores tone and builds returns, volatility and surprises |
| `05_results.ipynb` | Fits the model and writes the report |

The notebooks need licensed transcripts and consensus data, and saved files from the finished study that are not published. They also read the finished study at a fixed commit (`FROZEN_COMMIT`) that exists only in the private working repository. They will not run from this repository alone. The only change from the versions that were run is the repository name in `GITHUB_REPO`. See [DATA.md](../DATA.md).
