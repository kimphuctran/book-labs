"""Fit an odd neural correction and certify a bound by rescaling its output."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

from sklearn.neural_network import MLPRegressor

X = np.linspace(-2,2,201)[:,None]
target = -.9*np.tanh(2*X[:,0])
net = MLPRegressor(hidden_layer_sizes=(6,), activation="tanh",
                   solver="lbfgs", max_iter=3000, random_state=4,
                   alpha=0.001,tol=1.e-10).fit(X,target)
W,V = net.coefs_
L = np.linalg.norm(W,2)*np.linalg.norm(V,2)
scale = min(1., .35/L)
def odd(x):
    z = np.asarray(x).reshape(-1,1)
    return (net.predict(z)-net.predict(-z))/2
slope = (W.ravel()*V.ravel()/
         np.cosh(net.intercepts_[0])**2).sum()
print("L, scale, raw and scaled local poles:",L,scale,.4+slope,.4+scale*slope)
assert abs(.4+slope)>1 and .4+scale*L<=.7500000001
fig, ax = plt.subplots(1,2,**style)
for factor,color,label in [(1.,d,"Raw"),(scale,c,"Scaled")]:
    y = factor*odd(X)
    ax[0].plot(X[:,0],y,color=color,label=label)
    path=[.1]
    for k in range(24):
        path.append(.4*path[-1]+factor*odd(path[-1]).item())
    ax[1].plot(path,".-",color=color)
    if factor==scale:
        assert np.all(abs(np.array(path[1:]))<=.75*abs(np.array(path[:-1]))+1e-12)
ax[0].set(xlabel="State",ylabel="Learned correction")
ax[0].legend(frameon=False)
ax[1].set(xlabel="Sample",ylabel="State")
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab17.pdf")
plt.close(fig)
