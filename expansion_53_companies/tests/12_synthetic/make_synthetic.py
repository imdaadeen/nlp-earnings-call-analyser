"""Synthetic test of notebook 12 (Decision 75).

Usage: python make_synthetic.py MODE REPO_DIR
  MODE = null         CAR[0,+1] is pure noise in every company
         planted_all  CAR[0,+1] = -1.0 pp x dneg_std + noise in every company
         planted_one  CAR[0,+1] = noise, plus -15 pp x dneg_std in CSCO only

Builds a copy of the repository in /tmp/t12_<MODE>/repo in which:
  - car_0_1 in both analysis_09.csv files (46 firms and the six pilot firms) is replaced by synthetic values
    (missing values kept where they were); tone and controls are real;
  - results_primary_10.csv / results_primary_11.csv hold an H1 row computed here, independently of notebook 12,
    with notebook 10's estimation functions (read from notebook 10 itself);
  - run_info_10.csv / run_info_11.csv point to the synthetic files;
  - notebook 12's expected hashes are swapped for the synthetic files' hashes. Nothing else in notebook 12 changes.
No real tone-outcome statistic beyond the saved full-sample H1 is computed.
"""
import sys, os, json, shutil, hashlib, subprocess
import numpy as np, pandas as pd
import statsmodels.api as sm
from scipy import stats

mode, repo = sys.argv[1], os.path.abspath(sys.argv[2])
assert mode in ("null", "planted_all", "planted_one")
dst_root = f"/tmp/t12_{mode}"
shutil.rmtree(dst_root, ignore_errors=True)
shutil.copytree(repo, os.path.join(dst_root, "repo"), symlinks=True)
EXP = os.path.join(dst_root, "repo", "expansion_53_companies")
shutil.rmtree(os.path.join(EXP, "outputs_12_leave_one_out"), ignore_errors=True)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rng = np.random.default_rng({"null": 7, "planted_all": 11, "planted_one": 13}[mode])

files = {"46": "outputs_09_analysis_variables/analysis_09.csv", "6": "outputs_09_analysis_variables_pilot6/analysis_09.csv"}
for key, rel in files.items():
    p = os.path.join(EXP, rel)
    d = pd.read_csv(p)
    noise = rng.normal(0, 0.06, len(d))
    x = d["dneg_std"].fillna(0).to_numpy()
    if mode == "planted_all":
        noise = noise - 0.010 * x
    elif mode == "planted_one":
        noise = noise - 0.15 * x * (d["symbol"] == "CSCO").to_numpy()
    d["car_0_1"] = np.where(d["car_0_1"].isna(), np.nan, noise)
    d.to_csv(p, index=False, float_format="%.10g")

# --- independent reference H1 fits (notebook 10's functions) ---
nb10 = json.load(open(os.path.join(EXP, "notebooks", "10_confirmatory_test.ipynb")))
c21 = [''.join(c["source"]) for c in nb10["cells"] if c["cell_type"] == "code" and "def wild_cluster_bootstrap_p" in ''.join(c["source"])][0]
ns = dict(np=np, pd=pd, sm=sm, stats=stats, MAXLAGS=4, ALPHA=0.05, B_DRAWS=9999, SEED=20261212)
exec(c21, ns)
CTRL = ["sue_t", "rev_surprise_t", "car_m60_m2", "adj_neg_pct_base", "log_qa_words"]
def prep(d):
    d = d.sort_values(["symbol", "call_date"]).reset_index(drop=True)
    for f in ["primary", "in_h1_h2"]:
        d[f] = d[f].astype(str).str.lower().eq("true")
    q = pd.PeriodIndex(d["cal_quarter"], freq="Q"); d["t_index"] = (q - q.min()).map(lambda v: v.n).astype(int)
    d["dneg_std"] = d["adj_dneg"] / d.loc[d["primary"], "adj_dneg"].std(ddof=1)
    return d[d["in_h1_h2"]].dropna(subset=["car_0_1", "dneg_std"] + CTRL)
a46 = pd.read_csv(os.path.join(EXP, files["46"])); a6 = pd.read_csv(os.path.join(EXP, files["6"]))
ref = {}
for key, d in {"10": prep(a46), "11": prep(pd.concat([a46, a6[a46.columns]], ignore_index=True))}.items():
    r = ns["fit"](d, "car_0_1", "dneg_std", CTRL)
    r.update(ns["wcb_company"](d, "car_0_1", "dneg_std", r["_X"]))
    ref[key] = {k: v for k, v in r.items() if not k.startswith("_")}
    print(f"reference H1 ({key}): b {100*r['b']:+.3f} pp, DK p {r['p_dk']:.4f}, bootstrap p {r['p_wcb']:.4f}")

out = {"10": "outputs_10_confirmatory_test", "11": "outputs_11_all52"}
for key in out:
    rp = os.path.join(EXP, out[key], f"results_primary_{key}.csv")
    t = pd.read_csv(rp)
    for c, v in ref[key].items():
        if c in t.columns:
            t.loc[t["hypothesis"] == "H1", c] = v
    t.to_csv(rp, index=False, float_format="%.10g")
    ri = os.path.join(EXP, out[key], f"run_info_{key}.csv")
    r = pd.read_csv(ri)
    r[f"sha256_results_primary_{key}.csv"] = sha(rp)
    if key == "10":
        r["input_sha256_analysis_09.csv"] = sha(os.path.join(EXP, files["46"]))
    else:
        r["input_sha256_outputs_09_analysis_variables_pilot6__analysis_09.csv"] = sha(os.path.join(EXP, files["6"]))
    r.to_csv(ri, index=False)

nbp = os.path.join(EXP, "notebooks", "12_leave_one_out_h1.ipynb")
txt = open(nbp).read()
swap = {"analysis_46": files["46"], "analysis_6": files["6"],
        "results_10": "outputs_10_confirmatory_test/results_primary_10.csv", "run_info_10": "outputs_10_confirmatory_test/run_info_10.csv",
        "results_11": "outputs_11_all52/results_primary_11.csv", "run_info_11": "outputs_11_all52/run_info_11.csv"}
nb12 = json.load(open(nbp))
for c in nb12["cells"]:
    s = ''.join(c["source"])
    if "EXPECTED_SHA256 = {" in s:
        for key, rel in swap.items():
            orig = sha(os.path.join(repo, "expansion_53_companies", rel))
            assert orig in s, key
            s = s.replace(orig, sha(os.path.join(EXP, rel)))
        c["source"] = s
json.dump(nb12, open(nbp, "w"), indent=1, ensure_ascii=False)
print("synthetic copy ready:", EXP)
