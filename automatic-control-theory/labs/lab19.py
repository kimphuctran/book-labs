"""Test a common quadratic Lyapunov function for a pair of learned modes."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

import cvxpy as cp

def modes(t):
    F = np.array([[.6,t],[0.,.6]])
    return F,F.T
def rho(F):
    return max(abs(np.linalg.eigvals(F)))
def certify(t):
    I = np.eye(2)
    P = cp.Variable((2,2),symmetric=True)
    s = cp.Variable()
    constraints = [cp.trace(P)==2,P >> .01*I]
    for F in modes(t):
        constraints.append(P-F.T@P@F >> s*I)
    prob = cp.Problem(cp.Maximize(s),constraints)
    prob.solve(solver='CLARABEL')
    if prob.status!=cp.OPTIMAL:
        raise RuntimeError(prob.status)
    R = P.value
    margin = min(np.linalg.eigvalsh(R-F.T@R@F)[0] for F in modes(t))
    return margin
fig,ax = plt.subplots(1,2,**style)
for t,color in [(.4,c),(.8,d)]:
    F,G = modes(t)
    m = certify(t)
    print("shear, individual radius, product radius, checked margin:",
          t,rho(F),rho(G@F),m)
    assert (m>1e-5 and rho(G@F)<1) if t==.4 else (m<0 and rho(G@F)>1)
    z=[np.array([1.,1.])]
    for k in range(24):
        z.append((F,G)[k%2]@z[-1])
    ax[0].semilogy(np.linalg.norm(z,axis=1),color=color,label=f"t = {t}")
v=np.linspace(0,1,101)
ax[1].plot(v,[rho(G@F) for F,G in map(modes,v)],color=c)
ax[1].axhline(1,color='0.4',ls='--')
ax[0].set(xlabel="Sample",ylabel="State norm")
ax[0].legend(frameon=False)
ax[1].set(xlabel="Shear",ylabel="Two-step spectral radius")
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab19.pdf")
plt.close(fig)
