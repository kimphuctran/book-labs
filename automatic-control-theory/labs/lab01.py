"""Thermal balance with and without feedback. All temperatures are rises."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
C, G, r = 10., 2., 6.
t = np.linspace(0, 20, 2001)
fig, ax = plt.subplots(figsize=(6.3, 3.05), layout='constrained')
for label, k, bias, colour in [('Fixed power', 0., G*r, '#b76023'),
                               ('P only', 8., 0., '#344866'),
                               ('Feedforward + P', 8., G*r, '#067970')]:
    tau = C / (G+k)
    final = (bias + k*r) / (G+k)
    # Superpose the response to an additional heat loss at 10 s.
    x = final * (-np.expm1(-t / tau))
    x -= 4 / (G+k) * (-np.expm1(-np.maximum(t-10, 0) / tau))
    u = bias + k*(r-x)
    print(f'{label}: tau={tau:.2f} s, peak power={u.max():.2f} W, '
          f'new equilibrium={final-4/(G+k):.3f} K, x(20)={x[-1]:.3f} K')
    assert abs((G+k)*final-(bias+k*r)) < 1e-10
    ax.plot(t, x, lw=2, label=label, color=colour)
ax.axhline(r, color='0.5', ls='--', lw=1, zorder=0)
ax.axvline(10, color='0.5', ls=':', lw=1, zorder=0)
ax.text(10.3, 6.25, 'Extra loss of 4 W', fontsize=9, color='0.25')
ax.set(xlabel='Time (s)', ylabel='Temperature rise (K)', xlim=(0, 20),
       ylim=(0, 6.9), xticks=[0, 5, 10, 15, 20])
ax.spines[['top', 'right']].set_visible(False)
ax.legend(frameon=False, loc='lower right', fontsize=9)
fig.savefig(out / 'lab01.pdf')
