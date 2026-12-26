"""Check stability margins against exact delay and sampled frequency grids."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "figures"
out.mkdir(exist_ok=True)
style = dict(figsize=(7.1,2.7),layout="constrained")
c,d = "#006C77","#C64F27"

import control as ct
from scipy.optimize import brentq

def L(w):
    s = 1j*w
    return 3/(s*(1+s))
wc = brentq(lambda w: abs(L(w))-1, 0.01, 100.)
pm = np.pi+np.angle(L(wc))
gm, pm_deg, wpc, wgc = ct.margin(ct.tf([3],[1,1,0]))
assert np.isinf(gm) and np.allclose([wc, np.degrees(pm)], [wgc,pm_deg])
print("crossover, margin (degrees), first delay (s):",wc,pm_deg,pm/wc)
w = np.logspace(-1,1,2001)
fig, ax = plt.subplots(1,2,**style)
for delay,color in [(0,c),(.45,d)]:
    z = L(w)*np.exp(-1j*w*delay)
    phase = np.degrees(np.unwrap(np.angle(z)))
    ax[0].semilogx(w,phase,color=color,label=f"{delay:g} s")
    ax[1].loglog(w,abs(1/(1+z)),color=color)
    print("sampled peak sensitivity",delay,np.max(abs(1/(1+z))))
ax[0].set(xlabel="Frequency (rad/s)",ylabel="Phase (degrees)",ylim=(-290,-85))
ax[0].axhline(-180,color='0.5',ls='--')
ax[0].legend(frameon=False)
ax[1].set(xlabel="Frequency (rad/s)",ylabel="Sensitivity magnitude")
for v in ax:
    v.axvline(wc, color='0.5',ls=':')
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab14.pdf")
plt.close(fig)
