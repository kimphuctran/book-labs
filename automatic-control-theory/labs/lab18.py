"""Learn a stabilising feedback gain by off-policy quadratic policy iteration."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

from scipy.linalg import solve_discrete_are

rng = np.random.default_rng(75)
x,u = rng.uniform(-2.,2.,(2,300))
xp = 1.2*x+u
ell = x*x+u*u
def phi(x,u):
    return np.column_stack((x*x,2*x*u,u*u))
def improve(K):
    M = phi(x,u)-phi(xp,-K*xp)
    q,res,rank,_ = np.linalg.lstsq(M,ell,rcond=None)
    if rank != 3 or q[2] <= 0:
        raise ValueError("Insufficient excitation or invalid curvature")
    assert np.max(abs(M@q-ell))<1e-9
    return q[1]/q[2], q
K = .3
gains = [K]
for i in range(6):
    K,q = improve(K)
    print(i+1, "Q coefficients", q, "K", K, "pole", 1.2-K)
    gains.append(K)
    assert abs(1.2-K)<1
P = solve_discrete_are([[1.2]],[[1.]],[[1.]],[[1.]]).item()
assert abs(K-1.2*P/(1+P))<1e-9
gains = np.array(gains)
values = (1+gains**2)/(1-(1.2-gains)**2)
assert (np.diff(values)<1.e-12).all()
fig, ax = plt.subplots(1,2,**style)
ax[0].plot(gains,'o-',color=c)
ax[0].axhline(1.2*P/(1+P),ls=':',color='k')
ax[1].plot(values,'o-',color=d)
ax[0].set(xlabel="Policy iteration",ylabel="Gain")
ax[1].set(xlabel="Policy iteration",ylabel="Cost from unit state")
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab18.pdf")
plt.close(fig)
