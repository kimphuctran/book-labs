"""Cross-check Bode margins and a Nyquist winding with a Routh prediction."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
k = np.sqrt(8.)
def loop(w, gain=k):
    return gain/(1+1j*w)**3
wc = brentq(lambda w: abs(loop(w))-1, 0, 10)
wp = brentq(lambda w: 3*np.arctan(w)-np.pi, 0, 10)
pm = np.pi + np.angle(loop(wc))
gm = 1/abs(loop(wp))
print('Gain and phase crossings (rad/s):', wc, wp)
print('Gain margin (factor):', gm, 'Phase margin (deg):', np.degrees(pm))
print('First delay crossing (s):', pm/wc)
assert np.allclose([wc, wp, pm, gm], [1, np.sqrt(3), np.pi/4, np.sqrt(8)])
w = np.geomspace(.04, 25, 3000)
wn = np.r_[0, np.geomspace(1e-5, 1e4, 5000)]
both = np.r_[-wn[:0:-1], wn]
for gain in (k, 10):
    path = np.r_[1, 1+loop(both, gain), 1]
    turns = np.unwrap(np.angle(path))[-1]/(2*np.pi)
    print('K, signed turns (CCW positive):', gain, turns)
    assert np.isclose(turns, 0 if gain < 8 else -2)
fig = plt.figure(figsize=(6.6, 3.55), layout='constrained')
grid = fig.add_gridspec(2, 2, width_ratios=[1, 1.07])
m = fig.add_subplot(grid[0,0])
p = fig.add_subplot(grid[1,0])
n = fig.add_subplot(grid[:,1])
for ax, y, base, ylabel in [
        (m,20*np.log10(abs(loop(w))),0,'Gain (dB)'),
        (p,-3*np.degrees(np.arctan(w)),-180,'Phase (deg)')]:
    ax.semilogx(w, y, lw=2, color='#067970')
    ax.axhline(base, ls='--', lw=1, color='.5')
    for crossing in (wc, wp):
        ax.axvline(crossing, ls=':', lw=1, color='#b76023')
    ax.set(ylabel=ylabel, xlim=(.05, 20))
p.set_xlabel('Frequency (rad/s)')
m.tick_params(labelbottom=False)
n.axhline(0, color='.6', lw=.8)
n.axvline(0, color='.6', lw=.8)
for z, colour, style, text in [(loop(wn),'#067970','-','Positive'),
                               (loop(-wn),'#344866','--','Negative')]:
    n.plot(z.real, z.imag, color=colour, ls=style, lw=1.8, label=text)
n.plot(-1,0, marker='x', color='#b76023', ms=8, mew=2)
n.legend(fontsize=8, loc='upper left', frameon=False, ncol=2,
         handlelength=1, columnspacing=.8)
n.set(xlabel='Real part', ylabel='Imaginary part', ylim=(-2.45, 3.35))
for ax in (m,p,n):
    ax.spines[['top','right']].set_visible(False)
    ax.tick_params(labelsize=8)
fig.savefig(out / 'lab05.pdf')
