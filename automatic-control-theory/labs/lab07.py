"""State feedback on a unit-mass positioning stage. Run with Python 3."""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.signal import place_poles
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
A = np.array([[0., 1.], [0., 0.]])
B = np.array([[0.], [1.]])
C = np.array([[1., 0.]])
reach = np.hstack((B, A @ B))
obs = np.vstack((C, C @ A))
print("Reachability and observability ranks:", np.linalg.matrix_rank(reach),
      np.linalg.matrix_rank(obs))
assert np.linalg.matrix_rank(reach) == np.linalg.matrix_rank(obs) == 2

t = np.linspace(0., 4., 401)
fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.65), layout="constrained")
for speed, color, style in [(1, "#006C77", "-"), (2, "#C64F27", "--")]:
    poles = speed * np.array([-3., -2.])
    K = place_poles(A, B, poles).gain_matrix
    F = A - B @ K
    state = np.array([expm(F*s) @ np.array([1., 0.]) for s in t])
    effort = (-state @ K.T).ravel()
    assert np.allclose(np.sort(np.linalg.eigvals(F)), poles)
    assert np.allclose(state[:, 0], 3*np.exp(-2*speed*t)-2*np.exp(-3*speed*t))
    print("K, peak absolute force (N):", K, abs(effort).max())
    for ax, y in zip(axes, (state[:, 0], effort)):
        ax.plot(t, y, style, color=color, lw=1.9, label=f"poles {poles[0]:g}, {poles[1]:g}")
for ax, name in zip(axes, ["Position error (m)", "Force (N)"]):
    ax.set(xlabel="Time (s)", ylabel=name, xlim=(0, 4))
    ax.grid(alpha=.22)
    ax.legend(frameon=False, fontsize=8)
fig.savefig(out / "lab07.pdf")
plt.close(fig)
