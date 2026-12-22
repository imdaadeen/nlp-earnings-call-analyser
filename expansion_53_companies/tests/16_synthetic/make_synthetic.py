"""Synthetic test of notebook 16 (Wells Fargo exploratory check, Decision 83).

Usage: python make_synthetic.py MODE REPO_DIR
  MODE = null     WFC's outcomes are pure noise
         planted  WFC's CAR[0,+1] = -3.0 pp x its own dneg_std + noise (a strong WFC-only effect)
         flip     WFC's CAR[0,+1] = +15 pp x its own dneg_std + noise (implausibly large; only exercises the other
                  branch of the W7 reading rule)

No WFC data exists yet, so this builds a stand-in WFC from JPMorgan's calls, in a copy of the repository at
/tmp/t16_<MODE>/repo:
  - outputs_09_analysis_variables_wfc/analysis_09.csv: JPM's rows of the 46-firm analysis table, relabelled WFC
    (CIK 72971), with car_0_1, car_2_60, log_rv_ratio and sue_t1 replaced by synthetic values (missing values kept);
    tone and controls are JPM's; dneg_std is recomputed over these rows, as notebook 09 would;
  - outputs_03_unexpected_tone_wfc/unexpected_tone.csv: JPM's tone rows, relabelled WFC;
  - run_info_09.csv / run_info_03.csv for the stand-in, with the counts and hashes notebook 16 checks;
  - notebook 16's expected hashes are swapped for the stand-in files' hashes. Nothing else in notebook 16 changes.
The 46-firm and six-firm files are the real ones: their outcomes were already analysed in notebooks 10 and 11, and
notebook 16 must reproduce those saved results before it fits anything with WFC in it.
"""
import sys, os, json, shutil, hashlib
import numpy as np, pandas as pd

mode, repo = sys.argv[1], os.path.abspath(sys.argv[2])
assert mode in ("null", "planted", "flip")
dst_root = f"/tmp/t16_{mode}"
shutil.rmtree(dst_root, ignore_errors=True)
shutil.copytree(repo, os.path.join(dst_root, "repo"), symlinks=True, ignore=shutil.ignore_patterns(".git"))
EXP = os.path.join(dst_root, "repo", "expansion_53_companies")
shutil.rmtree(os.path.join(EXP, "outputs_16_wfc_exploratory"), ignore_errors=True)
shutil.rmtree(os.path.join(dst_root, "repo", ".run_markers"), ignore_errors=True)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
rng = np.random.default_rng({"null": 21, "planted": 23, "flip": 29}[mode])

# ---------- analysis_09 stand-in ----------
a46 = pd.read_csv(os.path.join(EXP, "outputs_09_analysis_variables", "analysis_09.csv"))
w = a46[a46["symbol"] == "JPM"].copy()
w["symbol"], w["cik"] = "WFC", 72971
prim = w["primary"].astype(str).str.lower().eq("true")
sd_w = w.loc[prim, "adj_dneg"].std(ddof=1)
w["dneg_std"] = w["adj_dneg"] / sd_w
x = w["dneg_std"].fillna(0).to_numpy()
for col, s in [("car_0_1", 0.04), ("car_2_60", 0.09), ("log_rv_ratio", 0.3), ("sue_t1", 0.002)]:
    v = rng.normal(0, s, len(w))
    if mode == "planted" and col == "car_0_1":
        v = v - 0.03 * x
    if mode == "flip" and col == "car_0_1":
        v = v + 0.15 * x
    w[col] = np.where(w[col].isna(), np.nan, v)
w["is_financial"] = True
d9 = os.path.join(EXP, "outputs_09_analysis_variables_wfc"); os.makedirs(d9, exist_ok=True)
p9 = os.path.join(d9, "analysis_09.csv")
w.to_csv(p9, index=False, float_format="%.10g")

# ---------- tone stand-in ----------
t46 = pd.read_csv(os.path.join(EXP, "outputs_03_unexpected_tone", "unexpected_tone.csv"))
tw = t46[t46["symbol"] == "JPM"].copy()
tw["symbol"] = "WFC"
if "cik" in tw.columns:
    tw["cik"] = 72971
d3 = os.path.join(EXP, "outputs_03_unexpected_tone_wfc"); os.makedirs(d3, exist_ok=True)
p3 = os.path.join(d3, "unexpected_tone.csv")
tw.to_csv(p3, index=False)
pd.DataFrame([dict(notebook="03_unexpected_tone.ipynb (synthetic stand-in)", fills_integrated=True, tone_status="final",
                   **{"sha256_unexpected_tone.csv": sha(p3)})]).to_csv(os.path.join(d3, "run_info_03.csv"), index=False)

# ---------- run_info_09 stand-in ----------
w2 = pd.read_csv(p9)
for f in ["primary", "in_h1_h2", "in_h3_h4"]:
    w2[f] = w2[f].astype(str).str.lower().eq("true")
CTRL = ["sue_t", "rev_surprise_t", "car_m60_m2", "adj_neg_pct_base", "log_qa_words"]
need = {"H1": ["car_0_1"], "H2": ["car_2_60", "car_0_1"], "H3": ["log_rv_ratio", "log_rv_ratio_spy"], "H4": ["sue_t1"]}
samp = {"H1": "in_h1_h2", "H2": "in_h1_h2", "H3": "in_h3_h4", "H4": "in_h3_h4"}
ri = dict(notebook="09_analysis_variables.ipynb (synthetic stand-in)", calls=len(w2), primary=int(w2["primary"].sum()),
          in_h1_h2=int(w2["in_h1_h2"].sum()), in_h3_h4=int(w2["in_h3_h4"].sum()), dneg_sd_pp=round(sd_w, 6),
          tone_sha256=sha(p3), **{"sha256_analysis_09.csv": sha(p9)})
for h in need:
    ri[f"complete_{h}"] = int(w2.loc[w2[samp[h]], need[h] + ["dneg_std"] + CTRL].notna().all(axis=1).sum())
pd.DataFrame([ri]).to_csv(os.path.join(d9, "run_info_09.csv"), index=False)

# ---------- point notebook 16 at the stand-in ----------
nbp = os.path.join(EXP, "notebooks", "16_wfc_exploratory.ipynb")
nb = json.load(open(nbp))
swap = {'"analysis_wfc":    None': f'"analysis_wfc":    "{sha(p9)}"',
        '"run_info_09_wfc": None': f'"run_info_09_wfc": "{sha(os.path.join(d9, "run_info_09.csv"))}"',
        '"tone_wfc":        None': f'"tone_wfc":        "{sha(p3)}"',
        '"run_info_03_wfc": None': f'"run_info_03_wfc": "{sha(os.path.join(d3, "run_info_03.csv"))}"',
        '"notebook_10":     None': f'"notebook_10":     "{sha(os.path.join(EXP, "notebooks", "10_confirmatory_test.ipynb"))}"'}
done = 0
for c in nb["cells"]:
    s = "".join(c["source"])
    for a, b in swap.items():
        if a in s:
            s = s.replace(a, b); done += 1
    c["source"] = s.splitlines(keepends=True)
assert done == len(swap), done
json.dump(nb, open(nbp, "w"), indent=1, ensure_ascii=False)
print(f"stand-in WFC: {len(w)} calls, {int(prim.sum())} primary, SD {sd_w:.4f} pp; mode {mode}; copy at {dst_root}/repo")
