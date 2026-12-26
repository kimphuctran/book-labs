"""Find the exact hold-period boundary for a sampled positioning stage."""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
K = np.array([[6., 5.]])
aug = np.array([[0., 1., 0.], [0., 0., 1.], [0., 0., 0.]])

def sampled(h):
    E = expm(aug*h)
    return E[:2, :2] - E[:2, 2:] @ K

def radius(M):
    return abs(np.linalg.eigvals(M)).max()

hgrid = np.linspace(.001, .5, 400)
radii = np.array([radius(sampled(h)) for h in hgrid])
assert np.all((radii < 1.) == (hgrid < .4))
assert np.isclose(radius(sampled(.4)), 1.)
fig, (a, b) = plt.subplots(1, 2, figsize=(7.1, 2.65), layout="constrained")
a.plot(hgrid, radii, lw=2, color="#006C77", label="Held feedback")
a.plot(hgrid, np.exp(-2*hgrid), "--", color="#C64F27", label="Continuous feedback")
a.axhline(1., color="0.35", lw=1)
a.axvline(.4, color="0.35", lw=1, ls=":")
a.set(xlabel="Period (s)", ylabel="Spectral radius", xlim=(0, .5))
a.legend(fontsize=8, frameon=False, loc="upper left")
for h, color, marker in [(.35, "#006C77", "o"), (.45, "#C64F27", "x")]:
    F = sampled(h)
    x = np.array([1., 0.])
    states = [x]
    for _ in range(13):
        x = F @ x
        states.append(x)
    b.plot(np.arange(14)*h, np.asarray(states)[:, 1], marker=marker,
           ms=3, color=color, lw=1.25, label=f"h = {h} s")
    print("h, poles, radius:", h, np.linalg.eigvals(F), radius(F))
b.legend(frameon=False, fontsize=8)
b.set(xlabel="Time (s)", ylabel="Sampled velocity (m/s)")
for ax in (a, b):
    ax.grid(alpha=.22)
fig.savefig(out / "lab08.pdf")
plt.close(fig)
