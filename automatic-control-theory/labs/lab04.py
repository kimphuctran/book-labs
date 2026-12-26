"""Trace the roots of a cubic and check both sides of the Routh boundary."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
def roots(k):
    return np.roots([1., 3., 2., k])
for k in (.2, 1, 5.9, 6, 6.1, 12):
    r = roots(k)
    count = np.count_nonzero(r.real > 1e-8)
    print(f'K={k}: {r}, open RHP count={count}')
    assert count == (2 if k>6 else 0)
gains = np.r_[np.linspace(0, .6, 1300), np.linspace(.6, 18, 2900)]
fig, ax = plt.subplots(figsize=(6.3, 3.95), layout='constrained')
ax.axvspan(0, 1.3, color='#fdf0e3')
ax.axhline(0, lw=.8, color='.6')
ax.axvline(0, lw=.8, color='.6')
r = np.array([roots(k) for k in gains]).ravel()
ax.scatter(r.real, r.imag, color='#067970', s=2, rasterized=True)
for k, marker, colour, key in [(0,'x','#243b56','Open-loop poles'),
                               (6,'o','#b76023','At K = 6')]:
    p = roots(k)
    ax.scatter(p.real, p.imag, marker=marker, s=48, c=colour, label=key, zorder=5)
ax.legend(frameon=False, loc='upper left', fontsize=9)
ax.spines[['top', 'right']].set_visible(False)
ax.set(xlabel='Real part (1/s)', ylabel='Imaginary part (rad/s)',
       xlim=(-4, 1.15), ylim=(-2.45, 2.45))
fig.savefig(out / 'lab04.pdf')
