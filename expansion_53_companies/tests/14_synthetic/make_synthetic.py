# Make a synthetic Capital IQ sector export for testing notebook 14 (Decision 79).
# Usage: python make_synthetic.py MODE REPO_DIR OUT_CSV
#   MODE good       : the 52 firms with made-up sectors (seed 14), some tickers with an exchange prefix, plus a Berkshire row
#   MODE missing    : as good, without one firm (must stop the notebook)
#   MODE bad_sector : as good, with one sector misspelt (must stop the notebook)
# The sectors are random, not real GICS sectors: the test checks the notebook's logic, not the labels.
import sys, os
import numpy as np, pandas as pd
mode, repo, out = sys.argv[1], sys.argv[2], sys.argv[3]
uni = pd.read_csv(os.path.join(repo, "expansion_53_companies/outputs_01_universe/universe_status_01.csv"))
rng = np.random.default_rng(14)
sectors = ["Communication Services", "Consumer Discretionary", "Consumer Staples", "Energy", "Financials", "Health Care",
           "Industrials", "Information Technology", "Materials", "Real Estate", "Utilities"]
g = uni[["company_name", "ticker"]].copy()
g["gics_sector"] = rng.choice(sectors, len(g))
g.loc[g.index[::5], "ticker"] = "NasdaqGS:" + g.loc[g.index[::5], "ticker"]   # exchange prefix on every fifth row
if mode == "missing":
    g = g[g["ticker"] != "CSCO"]
elif mode == "bad_sector":
    g.loc[g.index[3], "gics_sector"] = "Information Tech"
g.to_csv(out, index=False)
print("written", out, len(g), "rows")
