"""Project a candidate action onto a robust one-step interval."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

a, D, B, U = 1.2, .08, 1., .45
def filt(x,v,contract):
    r = .8*abs(x) if contract else B-D
    lo, hi = max(-U,-r-a*x), min(U,r-a*x)
    if lo > hi+1e-13:
        raise ValueError("No admissible action")
    return np.clip(v,lo,hi)
for x in np.linspace(-1.,1.,2001):
    for v in [-1,0,1]:
        y = a*x+filt(x,v,True)
        assert abs(y)<=.8*abs(x)+1e-12 and abs(y)+D<=1.
fig,ax = plt.subplots(1,2,**style)
for contract,color in [(False,d),(True,c)]:
    xs,us=[.85],[]
    for k in range(32):
        x=xs[-1]
        v=-.8*x+.65*np.cos(k*.4)
        u=filt(x,v,contract)
        us.append(u)
        xs.append(a*x+u+D*np.sign(a*x+u))
    assert np.max(abs(np.array(xs)))<=1+1e-12
    print("contract, peak state, last magnitude:",contract,max(map(abs,xs)),abs(xs[-1]))
    ax[0].plot(xs,color=color,label="Contraction" if contract else "Invariant only")
    ax[1].step(range(len(us)),us,color=color)
ax[0].set(xlabel="Sample",ylabel="State")
ax[0].legend(frameon=False,fontsize=8,loc='lower left')
ax[1].set(xlabel="Sample",ylabel="Applied command")
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab20.pdf")
plt.close(fig)
