"""Size check of S2's quarter bootstrap vs the asymptotic HC1 Wald test under a common slope (Decision 70 test).
Usage: python3 size_s2_bootstrap.py   (expects size_company_bootstrap.py beside it)
"""
exec(open("size_company_bootstrap.py").read().split("rng = np.random.default_rng(1)")[0])
d = sample_of("H1"); cnt = d["symbol"].value_counts(); incl = sorted(cnt[cnt >= 20].index)
REF = sorted(incl, key=lambda s: (-cnt[s], s))[0]
inter = {f"x_{f}": d["dneg_std"] * (d["symbol"] == f).astype(float) for f in incl if f != REF}
X2 = design(d, "dneg_std", BASE, extra_cols=inter); Xn = X2.to_numpy(float)
J = [list(X2.columns).index(c) for c in inter]; n2, k2 = Xn.shape
A2 = np.linalg.inv(Xn.T @ Xn) @ Xn.T; RA = A2[J]
def wald(Y):
    Bt = A2 @ Y; E = Y - Xn @ Bt; out = np.empty(Y.shape[1])
    for s in range(Y.shape[1]):
        M = RA * E[:, s]; rb = Bt[J, s]; out[s] = rb @ np.linalg.solve((M @ M.T) * n2 / (n2 - k2), rb)
    return out
Xr = np.delete(Xn, J, axis=1); gq = pd.factorize(d["t_index"])[0]; firm = pd.factorize(d["symbol"])[0]
rng = np.random.default_rng(3); R, B = 300, 199; rej = rej_a = 0
from scipy import stats
for r in range(R):
    y = 0.02*rng.normal(size=firm.max()+1)[firm] + 0.03*rng.normal(size=gq.max()+1)[gq] + 0.06*rng.standard_t(4, size=len(d))
    W0 = wald(y[:, None])[0]
    fr = Xr @ np.linalg.lstsq(Xr, y, rcond=None)[0]; u = y - fr
    Wq = rng.choice([-1.0, 1.0], size=(B, gq.max()+1))
    Ws = wald(fr[:, None] + u[:, None] * Wq[:, gq].T)
    rej += (1 + (Ws >= W0).sum()) / (B + 1) < 0.05; rej_a += stats.chi2.sf(W0, len(J)) < 0.05
print(f"S2 size at 5%: bootstrap {rej/R:.3f}, asymptotic HC1 chi2 {rej_a/R:.3f} (R={R}, B={B})")
