# Data: sources, what is included and how to obtain the rest

This repository publishes code, method documents, aggregate result tables and figures. It does not publish transcripts, licensed data or row-level datasets built from them.

## Sources

| Source | Used for | Terms | In this repository |
|---|---|---|---|
| Hugging Face `zcyeee/sp500-earnings-call-turns`, revision `4d654ea923810ae0de6716643d61099327d3b411` | Speaker-turn transcripts | Licence not stated | No. Notebook 02 downloads the pinned revision. |
| [Loughran-McDonald Master Dictionary](https://sraf.nd.edu/loughranmcdonald-master-dictionary/) 1993–2025 | Sentiment word lists | Free for academic use | No. SHA-256 in `config/data_sources.yaml`. |
| SEC EDGAR | 8-K Item 2.02 acceptance times, press releases (call times), company CIKs | Public US government records | No raw filings. Notebooks 01, 06 and 09 download them (set `SEC_USER_AGENT`, see `.env.example`). |
| Yahoo Finance via `yfinance` | Daily prices for the stocks and SPY | Personal-use terms | No. Notebook 07 downloads them. |
| [Kenneth R. French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | Fama-French daily factors (one sensitivity) | Free; cite | No. Notebook 07 downloads them. |
| S&P Capital IQ Pro | Point-in-time consensus EPS and revenue; transcripts for quarters missing from the main source (UNH, LRCX, NFLX, MS, WFC and some pilot quarters); the market-cap screen that defined the universe | Subscription licence | **No raw or row-level data.** Only aggregate regression results that use these variables as controls or inputs. |

Source for all consensus-based variables (earnings and revenue surprise, SUE) and for the second-source transcripts: **S&P Global Market Intelligence**.

## What is included

- Aggregate result tables: coefficients, confidence intervals and p-values for H1 to H4, sensitivities, secondary tests, per-company slopes, leave-one-out estimates, power calculations and outcome standard deviations.
- The exploratory Wells Fargo check (notebook 16): H1 to H4 with WFC added, WFC's own H1 slope and its call counts. No WFC per-call values are included.
- The final write-up ([`docs/writeup/writeup.md`](docs/writeup/writeup.md)), which reports aggregate results only.
- Figures produced by the notebooks.
- Table 1 counts of firms and calls by GICS sector and by period.
- The 53-company universe as a ticker list (company name, exchange, ticker, screen order). Market-cap values are not included.

## What is not included, and why

| Excluded | Reason |
|---|---|
| Transcript text, converted transcripts, and per-call tone scores | Transcript licence not stated; the second-source transcripts are licensed |
| Consensus exports and any table that carries consensus values (firm-quarter tables, analysis datasets, consensus audit and spot-check files) | Licensed S&P Capital IQ data |
| Per-call event timing, transcript inventories and second-source search windows | Built partly from licensed transcripts |
| Raw price, EDGAR and factor downloads | Re-downloadable; third-party terms |
| Run logs and check files with input hashes | Refer to files and commits in the private working repository |

## Rebuilding the analysis

1. Copy `.env.example` to `.env` (or add Colab Secrets) and set `SEC_USER_AGENT`.
2. Notebooks 01 to 03 need only public downloads: the pinned Hugging Face dataset, the dictionary and SEC EDGAR.
3. Notebooks 04 and 05 need Capital IQ Pro transcripts (Word exports) for the gap quarters, and notebook 06 reads the transcript inventory notebook 04 writes. Each notebook checks the SHA-256 of its inputs against the frozen run, so a rebuild with different inputs stops at those checks until the expected hashes are updated. Treat any such rebuild as a replication, not a rerun.
4. Notebook 08 needs Capital IQ Pro consensus exports (EPS and revenue, 4 decimals) for every firm-quarter on the request list notebook 07 writes.
5. Notebooks 09 to 15 then run on the files the earlier steps produce.
6. The Wells Fargo check runs notebooks 01 to 09 again with `SAMPLE = "wfc"` (WFC's own Capital IQ transcripts and consensus export, kept in separate folders) and then notebook 16.

The notebooks expect Google Colab with Google Drive, and the expansion notebooks clone and push to a GitHub repository set in their first cell. Point `GITHUB_REPO` at your own copy before running them.

Prices from Yahoo and factors from the French library are revised over time, so a fresh download will not reproduce the published numbers exactly.

## Licence scope

The MIT licence covers the source code and notebooks in this repository. It does not cover third-party data or material (transcripts, the Loughran-McDonald dictionary, S&P Capital IQ data, Yahoo Finance prices, SEC filings or the Kenneth R. French Data Library), none of which is redistributed here.
