"""Learn plant coefficients with and without independent excitation."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
def run(probe,n=601):
    x, u = np.zeros(n), np.zeros(n-1)
    x[0] = 1.
    for k in range(n-1):
        u[k] = -.7*x[k]+probe*rng.normal()
        x[k+1] = 1.2*x[k]+u[k]+.02*rng.normal()
    return np.c_[x[:-1],u], x[1:]
def fit(X,y):
    return LinearRegression(fit_intercept=False).fit(X,y).coef_
Xval, yval = run(.3)
fig, ax = plt.subplots(1,2,**style)
grid = np.linspace(-.9,1.3,100)
for j,(probe,color) in enumerate([(0,d),(.3,c)]):
    X,y = run(probe)
    th = fit(X,y)
    loss = np.sqrt(np.mean((yval-Xval@th)**2))
    print("probe, rank, coefficients, validation RMSE:",probe,
          np.linalg.matrix_rank(X),th,loss)
    assert np.linalg.matrix_rank(X)==j+1
    assert (loss>.2 if j==0 else loss<.03)
    ax[0].scatter(*X.T,color=color,alpha=.45,s=5,label=f"probe {probe:g}")
    ax[1].plot(grid,th[0]-grid*th[1],color=color,lw=2)
ax[0].legend(frameon=False,fontsize=8)
ax[0].set(xlabel="State",ylabel="Input")
ax[1].plot(grid,1.2-grid,"k--",label="True plant")
ax[1].axhline(1.,ls=":",color=".45")
ax[1].set(xlabel="New gain",ylabel="Predicted pole")
ax[1].legend(frameon=False,fontsize=8)
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab16.pdf")
plt.close(fig)
