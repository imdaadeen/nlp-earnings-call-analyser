"""Synthetic test of notebook 13 (Decision 76, descriptive outcome SDs).

Usage: python make_synthetic.py MODE REPO_DIR
  MODE = known_sd    every outcome (car_0_1, car_2_60, log_rv_ratio, sue_t1) is replaced by pure noise with a known SD
                     (6%, 12%, 0.40 log points, 50 bp); the notebook's raw and residual SDs should land close to these
         bad_slope   as known_sd, but the saved H3 slope of notebook 10 is moved by 1e-9; the notebook must stop
                     before saving anything

Builds a copy of the repository in /tmp/t13_<MODE>/repo in which:
  - the four outcomes in both analysis_09.csv files (46 firms and the six pilot firms) are replaced by noise
    (missing values kept where they were); tone and controls (other than car_0_1 in H2) are real;
  - results_primary_10.csv / results_primary_11.csv hold slopes (b) for H1-H4 computed here, independently of
    notebook 13, with notebook 10's own estimation function (read from notebook 10 itself);
  - run_info_10.csv / run_info_11.csv point to the synthetic files;
  - notebook 13's expected hashes are swapped for the synthetic files' hashes. Nothing else in notebook 13 changes.
No statistic on the real outcomes is computed.
"""
import sys, os, json, shutil, hashlib
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats

mode, repo = sys.argv[1], os.path.abspath(sys.argv[2])
assert mode in ("known_sd", "bad_slope")
dst_root = f"/tmp/t13_{mode}"
shutil.rmtree(dst_root, ignore_errors=True)
shutil.copytree(repo, os.path.join(dst_root, "repo"), symlinks=True)
EXP = os.path.join(dst_root, "repo", "expansion_53_companies")
shutil.rmtree(os.path.join(EXP, "outputs_13_outcome_sds"), ignore_errors=True)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rng = np.random.default_rng(23)
TRUE_SD = {"car_0_1": 0.06, "car_2_60": 0.12, "log_rv_ratio": 0.40, "sue_t1": 0.005}

files = {"46": "outputs_09_analysis_variables/analysis_09.csv", "6": "outputs_09_analysis_variables_pilot6/analysis_09.csv"}
for key, rel in files.items():
    p = os.path.join(EXP, rel)
    d = pd.read_csv(p)
    for col, sd in TRUE_SD.items():
        d[col] = np.where(d[col].isna(), np.nan, rng.normal(0, sd, len(d)))
    d.to_csv(p, index=False, float_format="%.10g")

# --- independent reference slopes (notebook 10's estimation function) ---
nb10 = json.load(open(os.path.join(EXP, "notebooks", "10_confirmatory_test.ipynb")))
c21 = [''.join(c["source"]) for c in nb10["cells"] if c["cell_type"] == "code" and "def wild_cluster_bootstrap_p" in ''.join(c["source"])][0]
ns = dict(np=np, pd=pd, sm=sm, stats=stats, MAXLAGS=4, ALPHA=0.05, B_DRAWS=9999, SEED=20261212)
exec(c21, ns)
CTRL = ["sue_t", "rev_surprise_t", "car_m60_m2", "adj_neg_pct_base", "log_qa_words"]
HYP = {"H1": ("car_0_1", [], "in_h1_h2"), "H2": ("car_2_60", ["car_0_1"], "in_h1_h2"),
       "H3": ("log_rv_ratio", ["log_rv_ratio_spy"], "in_h3_h4"), "H4": ("sue_t1", [], "in_h3_h4")}
def prep(d):
    d = d.sort_values(["symbol", "call_date"]).reset_index(drop=True)
    for f in ["primary", "in_h1_h2", "in_h3_h4"]:
        d[f] = d[f].astype(str).str.lower().eq("true")
    q = pd.PeriodIndex(d["cal_quarter"], freq="Q"); d["t_index"] = (q - q.min()).map(lambda v: v.n).astype(int)
    d["dneg_std"] = d["adj_dneg"] / d.loc[d["primary"], "adj_dneg"].std(ddof=1)
    return d
a46 = pd.read_csv(os.path.join(EXP, files["46"])); a6 = pd.read_csv(os.path.join(EXP, files["6"]))
ref = {}
for key, d in {"10": prep(a46), "11": prep(pd.concat([a46, a6[a46.columns]], ignore_index=True))}.items():
    ref[key] = {}
    for h, (y, extra, flag) in HYP.items():
        dh = d[d[flag]].dropna(subset=[y, "dneg_std"] + CTRL + extra)
        r = ns["fit"](dh, y, "dneg_std", CTRL + extra)
        ref[key][h] = dict(b=r["b"], n=r["n"], k=r["k"])
        print(f"reference {h} ({key}): n {r['n']}, k {r['k']}, b {r['b']:+.6g}, residual SD {np.sqrt(r['_ols'].mse_resid):.5g}"
              f" (true {TRUE_SD[y]})")

out = {"10": "outputs_10_confirmatory_test", "11": "outputs_11_all52"}
for key in out:
    rp = os.path.join(EXP, out[key], f"results_primary_{key}.csv")
    t = pd.read_csv(rp)
    for h, v in ref[key].items():
        for c, val in v.items():
            t.loc[t["hypothesis"] == h, c] = val
    if mode == "bad_slope" and key == "10":
        t.loc[t["hypothesis"] == "H3", "b"] += 1e-9
    t.to_csv(rp, index=False, float_format="%.15g")
    ri = os.path.join(EXP, out[key], f"run_info_{key}.csv")
    r = pd.read_csv(ri)
    r[f"sha256_results_primary_{key}.csv"] = sha(rp)
    if key == "10":
        r["input_sha256_analysis_09.csv"] = sha(os.path.join(EXP, files["46"]))
    else:
        r["input_sha256_outputs_09_analysis_variables_pilot6__analysis_09.csv"] = sha(os.path.join(EXP, files["6"]))
    r.to_csv(ri, index=False)

nbp = os.path.join(EXP, "notebooks", "13_outcome_sds.ipynb")
swap = {"analysis_46": files["46"], "analysis_6": files["6"],
        "results_10": "outputs_10_confirmatory_test/results_primary_10.csv", "run_info_10": "outputs_10_confirmatory_test/run_info_10.csv",
        "results_11": "outputs_11_all52/results_primary_11.csv", "run_info_11": "outputs_11_all52/run_info_11.csv"}
nb13 = json.load(open(nbp))
for c in nb13["cells"]:
    s = ''.join(c["source"])
    if "EXPECTED_SHA256 = {" in s:
        for key, rel in swap.items():
            orig = sha(os.path.join(repo, "expansion_53_companies", rel))
            assert orig in s, key
            s = s.replace(orig, sha(os.path.join(EXP, rel)))
        c["source"] = s
json.dump(nb13, open(nbp, "w"), indent=1, ensure_ascii=False)
print("synthetic copy ready:", EXP)
