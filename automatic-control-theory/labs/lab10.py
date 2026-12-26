"""Certify a local ellipsoid for a nonlinear positioning stage."""
from pathlib import Path
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
F = np.array([[0., 1.], [-6., -5.]])
b = np.array([0., 1.])
P = solve_continuous_lyapunov(F.T, -np.eye(2))
eig = np.linalg.eigvalsh(P)
r = 1.5
c = eig[0]*r*r
eta = 1 - 2*np.linalg.norm(P @ b)*r*r
assert np.linalg.norm(F.T @ P + P @ F + np.eye(2)) < 1e-12
assert eig[0] > 0 and eta > 0
print("P, eigenvalues, c, decay coefficient:", P, eig, c, eta)

def dynamics(t, x):
    return F @ x + b*x[0]**3

theta = np.linspace(0, 2*np.pi, 500)
boundary = np.sqrt(c)*np.linalg.solve(np.linalg.cholesky(P).T,
                                     np.array([np.cos(theta), np.sin(theta)]))
fig, (a, d) = plt.subplots(1, 2, figsize=(7.1, 2.85), layout="constrained")
a.fill(*boundary, color="#D8F1ED", edgecolor="#006C77", lw=1.5)
for i, color in zip([0, 87, 190, 325], ["#C64F27", "#006C77", "#354F8C", "#783F73"]):
    t = np.linspace(0., 3., 301)
    traj = solve_ivp(dynamics, (0., 3.), boundary[:, i], t_eval=t,
                     rtol=1e-10, atol=1e-12)
    assert traj.success
    q, v = traj.y
    V = np.sum(traj.y*(P @ traj.y), axis=0)
    assert V.max() <= c + 1e-9 and np.diff(V).max() < 1e-9
    a.plot(q, v, color=color, lw=1.6)
    a.plot(q[0], v[0], "o", ms=4, color=color)
    d.plot(t, V/c, color=color, lw=1.6)
d.plot(t, np.exp(-eta*t/eig[-1]), "k--", lw=1, label="Analytic bound")
d.legend(fontsize=8, frameon=False)
a.set(xlabel="Scaled position", ylabel="Scaled velocity")
d.set(xlabel="Scaled time", ylabel="V(x) / c")
for ax in (a, d):
    ax.grid(alpha=.22)
fig.savefig(out / "lab10.pdf")
plt.close(fig)
