"""Size check of the bootstraps in notebook 10 under a true null (Decision 70 test).

Loads notebook 10's functions from a synthetic copy (make_synthetic.py null), skipping the rebuilt-tone cell, then
simulates outcomes with company effects, quarter shocks (scale argv[3]) and t(4) noise on the real H1 design.
Usage: python3 size_company_bootstrap.py REPLICATIONS DRAWS QUARTER_SHOCK_SD
"""
import json, os, sys, numpy as np, pandas as pd
from IPython.display import display
os.chdir("/tmp/t10_null/repo/expansion_53_companies/notebooks")   # a fresh make_synthetic.py null copy, not yet run
cells = json.load(open("10_confirmatory_test.ipynb"))["cells"]
g = {"display": display, "__name__": "__main__"}
for c in cells:
    if c["cell_type"] != "code": continue
    s = "".join(c["source"])
    if s.lstrip().startswith("%") or "BUILD_DELTAS_SRC" in s: continue
    exec(s, g)
    if "def wild_cluster_bootstrap_p" in s: break
df, sample_of, design, wcb, B0 = g["df"], g["sample_of"], g["design"], g["wild_cluster_bootstrap_p"], None
BASE = g["BASE_CONTROLS"]
d = sample_of("H1")
X = design(d, "dneg_std", BASE); Xn = X.to_numpy(); j = list(X.columns).index("dneg_std")
rng = np.random.default_rng(1)
R = int(sys.argv[1]); B = int(sys.argv[2])
rej_c, rej_q = 0, 0
# firm-level random effect + quarter shock to mimic clustering under the null
firm = pd.factorize(d["symbol"])[0]; qt = pd.factorize(d["t_index"])[0]
for r in range(R):
    y = 0.02 * rng.normal(size=firm.max()+1)[firm] + float(sys.argv[3]) * rng.normal(size=qt.max()+1)[qt] + 0.06 * rng.standard_t(4, size=len(d))
    p1 = wcb(Xn, y, j, d["symbol"].to_numpy(), B=B, seed=r)["p_wcb"]
    p2 = wcb(Xn, y, j, d["t_index"].to_numpy(), weights="rademacher", B=B, seed=r)["p_wcb"]
    rej_c += p1 < 0.05; rej_q += p2 < 0.05
print(f"size at 5%: company WCB {rej_c/R:.3f}, quarter WCB {rej_q/R:.3f}  (R={R}, B={B})")
