"""Build a reusable predictive control problem and check its solution."""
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
from scipy.linalg import solve_discrete_are

N, a = 4, 1.2
P = solve_discrete_are([[a]], [[1.]], [[1.]], [[1.]]).item()
s = cp.Parameter()
x, u = cp.Variable(N+1), cp.Variable(N)
cons = [x[0]==s, x[1:]==a*x[:-1]+u, cp.abs(u)<=1,
        cp.abs(x)<=4, cp.abs(x[-1])<=1]
cost = cp.sum_squares(x[:-1])+cp.sum_squares(u)+P*cp.square(x[-1])
prob = cp.Problem(cp.Minimize(cost),cons)
def first(state):
    s.value = float(state)
    prob.solve(solver="CLARABEL")
    if prob.status == cp.INFEASIBLE:
        return np.nan, np.nan
    if prob.status != cp.OPTIMAL:
        raise RuntimeError(prob.status)
    assert max(np.max(cn.violation()) for cn in cons) < 2e-6
    return float(u.value[0]), float(prob.value)
r = 1.
for _ in range(N):
    r = min(4.,(r+1)/a)
K = a*P/(1+P)
print("P, K, feasible radius:", P,K,r)
print("solutions at 0.5, 3 and 3.5:",*[first(v) for v in [.5,3.,3.5]])
assert abs(first(.5)[0]+K*.5)<1e-6 and np.isnan(first(3.5)[0])
grid = np.linspace(-3.7,3.7,151)
act, value = np.array([first(v) for v in grid]).T
assert np.array_equal(np.isfinite(act), abs(grid)<=r)
fig, ax = plt.subplots(1,2,**style)
ax[0].plot(grid,-K*grid,ls="--",color=d,label="Unconstrained")
ax[0].plot(grid,act,color=c,label="MPC")
ax[0].legend(frameon=False,fontsize=8)
ax[1].plot(grid,value,color=c)
for v,lab in zip(ax,["First input","Optimal cost"]):
    v.set(xlabel="Initial state",ylabel=lab,xlim=(-3.7,3.7))
    for sign in (-1,1):
        v.axvspan(sign*r,sign*3.7,color=".9")
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab15.pdf")
plt.close(fig)
