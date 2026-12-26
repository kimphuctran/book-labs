"""Filtering a noisy position measurement under random held accelerations."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
h = .1
A = np.array([[1., h], [0., 1.]])
b = np.array([h*h/2, h])
c = np.array([1., 0.])
sigma_a, sigma_y = .4, .05
Q, R = sigma_a**2 * np.outer(b, b), sigma_y**2
n = 121
t = np.arange(n)*h
rng = np.random.default_rng(42)
x = np.zeros((n, 2))
x[0] = [0., .4]
measure = np.zeros(n)
post = np.zeros_like(x)
m, P = np.zeros(2), np.diag([.01, .25])
nis = []
for k in range(n):
    if k:
        u = .6*np.sin(t[k-1])
        x[k] = A @ x[k-1] + b*(u + rng.normal(0., sigma_a))
        m, P = A @ m + b*u, A @ P @ A.T + Q
    measure[k] = c @ x[k] + rng.normal(0., sigma_y)
    innovation = measure[k] - c @ m
    S = c @ P @ c + R
    H = P @ c / S
    m = m + H*innovation
    M = np.eye(2) - np.outer(H, c)
    P = M @ P @ M.T + R*np.outer(H, H)
    assert np.linalg.eigvalsh(P).min() >= -1.e-13
    post[k] = m
    nis.append(innovation**2/S)

raw = np.diff(measure)/h
def rmse(e):
    return np.sqrt(np.mean(e**2))
print("Velocity RMSE from differences and filtering (m/s):",
      rmse(raw - x[1:, 1]), rmse(post[1:, 1] - x[1:, 1]))
print("Mean normalized innovation squared:", np.mean(nis))
fig, ax = plt.subplots(figsize=(7.1, 2.65), layout="constrained")
ax.plot(t[1:], raw, color="#B5BCCA", lw=1, label="Backward difference")
ax.plot(t, x[:, 1], lw=2., color="#006C77", label="True velocity")
ax.plot(t, post[:, 1], "--", lw=1.8, color="#C64F27", label="Kalman estimate")
ax.set(xlabel="Time (s)", ylabel="Velocity (m/s)", xlim=(0., t[-1]))
ax.grid(alpha=.22)
ax.legend(ncol=3, loc="upper center", bbox_to_anchor=(.5, 1.2), frameon=False, fontsize=8)
fig.savefig(out / "lab09.pdf")
plt.close(fig)
