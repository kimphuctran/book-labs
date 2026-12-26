"""Separate zero effects from pole effects for a family of servo loops."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy import signal

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
wn, z = 4., .5
t = np.linspace(0, 5, 5001)
den = [1., 2*z*wn, wn**2]
fig, ax = plt.subplots(figsize=(6.3, 3.2), layout='constrained')
for a, name, colour in [(0, 'No zero', '#243b56'),
                        (.25, 'Zero at -4', '#067970'),
                        (-.25, 'Zero at +4', '#b76023')]:
    num = [a*wn**2, wn**2] if a else [wn**2]
    _, y = signal.step((num, den), T=t)
    outside = np.flatnonzero(abs(y-1) > .02)
    # The last visible violation alone cannot establish future behaviour.
    ts = t[outside[-1]+1] if outside.size and outside[-1]+1 < len(t) else np.nan
    print(f'{name}: peak at {t[y.argmax()]:.3f} s; '
          f'overshoot={100*(y.max()-1):.2f}%; min={y.min():.3f}; '
          f'observed settling={ts:.3f} s')
    if a == 0:
        assert abs(y.max()-1-np.exp(-np.pi*z/np.sqrt(1-z*z))) < 1e-5
    ax.plot(t, y, color=colour, lw=1.9, label=name)
ax.axhspan(.98, 1.02, color='0.9', zorder=0)
ax.axhline(0, color='0.5', lw=.8, zorder=0)
ax.spines[['top','right']].set_visible(False)
ax.set(xlabel='Time (s)', ylabel='Position / commanded step', xlim=(0, 4))
ax.legend(ncol=1, frameon=False, fontsize=9, loc='lower right')
fig.savefig(out / 'lab03.pdf')
