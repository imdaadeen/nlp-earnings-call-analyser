"""Make a synthetic copy of the repository for testing notebook 10 (Decision 70).

Every return, volatility and earnings column of analysis_09.csv is replaced by random noise (missing values kept
where they were); tone columns are kept. In "planted" mode, known effects are added (H1 -1.0 pp per SD, H3 +3% per SD)
to check that the notebook recovers them. The notebook's two expected hashes are swapped for the synthetic files'.

Usage: python3 make_synthetic.py null|planted REPO_DIR BUILT_NOTEBOOK
Then run the notebook's code cells from <copy>/repo/expansion_53_companies/notebooks/.
"""
import sys, shutil, hashlib, numpy as np, pandas as pd, os
mode, REPO, NB = sys.argv[1], sys.argv[2], sys.argv[3]   # mode: null | planted
root = f"/tmp/t10_{mode}"
if os.path.exists(root): shutil.rmtree(root)
shutil.copytree(REPO, root + "/repo", symlinks=True)
E = root + "/repo/expansion_53_companies/"
shutil.rmtree(E + "outputs_10_confirmatory_test", ignore_errors=True)   # start as a first run
shutil.rmtree(root + "/repo/.run_markers", ignore_errors=True)
shutil.rmtree(E + "tests", ignore_errors=True)
f = E + "outputs_09_analysis_variables/analysis_09.csv"
a = pd.read_csv(f)
rng = np.random.default_rng(7 if mode == "null" else 11)
sd = {"car_0_1": .06, "car_2_60": .10, "car_m60_m2": .08, "bhar_0_1": .06, "bhar_2_60": .10, "bhar_m60_m2": .08,
      "car_ff_0_1": .06, "car_ff_2_60": .10, "car_ff_m60_m2": .08, "log_rv_ratio": .3, "log_rv_ratio_no": .35,
      "log_rv_ratio_spy": .25, "log_rv_ratio_spy_no": .3, "sue_t": .002, "sue_t1": .002, "rev_surprise_t": .02,
      "rv_post": .01, "rv_pre": .01, "rv_post_spy": .01, "rv_pre_spy": .01}
for c, s in sd.items():
    m = a[c].notna()
    a.loc[m, c] = rng.normal(0, s, m.sum())
# replace the raw earnings and price inputs too
for c in ["eps_actual_t", "eps_mean_t", "rev_actual_t", "rev_mean_t", "eps_actual_t1", "eps_mean_t1", "price_m2_t", "price_m2_t1"]:
    m = a[c].notna(); a.loc[m, c] = rng.normal(1, .1, m.sum())
if mode == "planted":
    m = a["car_0_1"].notna() & a["dneg_std"].notna()
    a.loc[m, "car_0_1"] += -0.01 * a.loc[m, "dneg_std"]          # plant H1: -1 pp per SD
    m = a["log_rv_ratio"].notna() & a["dneg_std"].notna()
    a.loc[m, "log_rv_ratio"] += 0.03 * a.loc[m, "dneg_std"]       # plant H3: +3% per SD
a.to_csv(f, index=False, float_format="%.10g")
h = hashlib.sha256(open(f, "rb").read()).hexdigest()
ri = E + "outputs_09_analysis_variables/run_info_09.csv"
r = pd.read_csv(ri, dtype=str); r["sha256_analysis_09.csv"] = h; r.to_csv(ri, index=False)
h2 = hashlib.sha256(open(ri, "rb").read()).hexdigest()
nbp = NB
s = open(nbp).read().replace("4588081aa36a6eed0eb69905ccb9d80f81d4ffdcd9a911953a9a5e2cf4ae4be6", h).replace(
    "e9150876f022133ef6ea1d7af9d27a07efbf8102a00f34c14a24672c74a2e159", h2)
open(E + "notebooks/10_confirmatory_test.ipynb", "w").write(s)
print(root, h[:12], h2[:12])
