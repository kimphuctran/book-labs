"""Compare two bounded PI loops using the exact held input thermal update."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
h = .01
a = np.exp(-.2*h)
t = np.arange(0, 24+h/2, h)
r = np.where(t < 12, 6., 2.)
fig, axes = plt.subplots(3,1, figsize=(6.3, 4.65), sharex=True, layout='constrained')
axes[0].step(t, r, where='post', ls='--', lw=1., color='.45')
for kt, colour, label in [(0,'#b76023','Ordinary PI'), (1,'#067970','Back-calculation')]:
    x = np.zeros_like(t)
    integral = np.zeros_like(t)
    power = np.zeros_like(t)
    for i, ref in enumerate(r):
        e = ref-x[i]
        v = 18*e + integral[i]
        power[i] = min(15.,max(0.,v))
        if i+1 < len(t):
            x[i+1] = a*x[i] + (1-a)*power[i]/2
            integral[i+1] = integral[i] + h*(10*e + kt*(power[i]-v))
    j = np.searchsorted(t,12.)
    print(label, 'x(12), integral(12), u(12):', x[j], integral[j], power[j])
    print('peak x, x(24):', x.max(), x[-1])
    assert np.all((power>=0)&(power<=15)) and x.max()<=7.5
    for ax, y in zip(axes, (x, power, integral)):
        ax.plot(t, y, lw=1.8, color=colour, label=label)
for ax, name in zip(axes, ('Rise (K)', 'Power (W)', 'I term (W)')):
    ax.axvline(12, ls=':', lw=1, color='.5')
    ax.set(ylabel=name, xlim=(0, 24), xticks=np.arange(0,25,4))
    ax.spines[['top','right']].set_visible(False)
axes[2].legend(frameon=False, fontsize=8, loc='upper right')
axes[2].set_xlabel('Time (s)')
fig.savefig(out / 'lab06.pdf')
