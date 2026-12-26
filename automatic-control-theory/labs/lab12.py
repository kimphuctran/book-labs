"""Solve a constrained scalar MPC problem and audit the shifted plans."""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, LinearConstraint
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
a, N = 1.2, 4
P = (a*a+np.sqrt(a**4+4.))/2
K = a*P/(1.+P)
f = a-K
tol = 1.e-7
limits = np.r_[4.*np.ones(N-1), 1.]
powers = a**np.arange(1, N+1)
row, col = np.indices((N, N))
G = np.tril(a**(row-col))
weights = np.r_[np.ones(N-1), P]
radii = [1.]
for _ in range(N):
    radii.append(min(4., (radii[-1]+1.)/a))
print("Feasible initial radii for horizons 0 to N:", radii)

def plan(x, start):
    if abs(x) > radii[-1]+tol:
        raise ValueError("Initial state outside the feasible interval")
    free = powers*x
    def objective(U):
        X = free+G @ U
        return x*x + U @ U + X @ (weights*X)
    def gradient(U):
        return 2*(U+G.T @ (weights*(free+G @ U)))
    bound = LinearConstraint(G, -limits-free, limits-free)
    opt = minimize(objective, start, jac=gradient, method="SLSQP",
                   bounds=[(-1., 1.)]*N, constraints=[bound],
                   options={"ftol": 1.e-11, "maxiter": 300})
    if not opt.success:
        raise RuntimeError(opt.message)
    U = opt.x
    X = free+G @ U
    assert (abs(X) <= limits+tol).all() and (abs(U) <= 1.+tol).all()
    return U, X, opt.fun

states, inputs, values = [3.], [], []
start = -np.ones(N)
for k in range(12):
    x = states[-1]
    U, X, cost = plan(x, start)
    if k == 0:
        print("First plan, predicted states and cost:", U, X, cost)
        assert np.allclose(U, -np.ones(N), atol=tol)
    if k:
        assert cost <= values[-1] - states[-2]**2 - inputs[-1]**2 + tol
    inputs.append(U[0])
    states.append(a*x+U[0])
    values.append(cost)
    start = np.r_[U[1:], -K*X[-1]]
    assert (abs(start) <= 1.+tol).all()
    assert (abs(powers*states[-1]+G @ start) <= limits+tol).all()
print("First five commands:", inputs[:5])
print("Last state:", states[-1])
fig, (b, d) = plt.subplots(1, 2, figsize=(7.1, 2.65), layout="constrained")
b.axhspan(-1., 1., color="#D8F1ED", label="Terminal set")
b.plot(states, "o-", color="#006C77", lw=1.6, ms=3.5)
b.set(xlabel="Sample", ylabel="State")
b.legend(frameon=False, fontsize=8)
d.step(np.arange(len(inputs)+1), inputs + [inputs[-1]], where="post",
       color="#C64F27", lw=1.9)
d.axhline(-1., ls="--", lw=1, color="0.35")
d.set(xlabel="Sample", ylabel="Applied input", ylim=(-1.12, .15))
for ax in (b, d):
    ax.grid(alpha=.22)
fig.savefig(out / "lab12.pdf")
plt.close(fig)
