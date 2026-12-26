"""Check the Riccati solution and quantify a scalar robust stability margin."""
from pathlib import Path
import numpy as np
from scipy.linalg import solve_discrete_are
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
a, q, r = 1.2, 1., 1.
P = solve_discrete_are([[a]], [[1.]], [[q]], [[r]]).item()
K = a*P/(P+r)
f = a-K
assert abs(P-q-r*K**2-P*f*f) < 1.e-12
print("P, K, pole, margin:", P, K, f, 1-abs(f))
seq = [0.]
for _ in range(12):
    seq.append(q+a*a*r*seq[-1]/(r+seq[-1]))
gains = np.linspace(.225, 2.175, 501)
costs = (q+r*gains**2)/(1-(a-gains)**2)
assert costs.min() >= P - 1e-12
fig, (b, d) = plt.subplots(1, 2, figsize=(7.1, 2.65), layout="constrained")
b.plot(seq, "o-", color="#006C77", ms=3.5)
b.axhline(P, color="#C64F27", ls="--", label="Infinite horizon")
b.set(xlabel="Stages remaining", ylabel="Value for initial state 1", ylim=(-.05, 2.3))
b.legend(frameon=False, loc="lower right", fontsize=8)
d.semilogy(gains, costs, color="#006C77", lw=2)
d.plot(K, P, "o", color="#C64F27", label="LQR optimum")
d.set(xlabel="Feedback gain", ylabel="Infinite sum for initial state 1")
d.legend(frameon=False, loc="upper center", fontsize=8)
for ax in (b, d):
    ax.grid(alpha=.22)
fig.savefig(out / "lab11.pdf")
plt.close(fig)
