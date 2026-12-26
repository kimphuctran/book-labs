"""Check the block equations, including signs, at complex frequencies."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle
import numpy as np

out = Path(__file__).resolve().parents[1] / 'figures'
out.mkdir(exist_ok=True)
w = np.geomspace(.01, 100, 500)
P, K = 1/(2+10j*w), 8.
S = 1/(1+P*K)
T = 1-S
for name, (r, d, n) in zip(('r','d','n'), np.eye(3)):
    y = T*r + P*S*d - T*n
    u = K*S*(r-n) - T*d
    assert np.allclose(y, P*(u+d))
    assert np.allclose(u, K*(r-y-n))
    print(name, 'maximum balance error:', np.max(np.abs(y-P*(u+d))))
print('Hidden mode at 10 seconds for x(0)=0.001:', .001*np.exp(10))
fig, ax = plt.subplots(figsize=(6.3, 2.45), layout='constrained')
navy, teal, amber = '#243b56', '#067970', '#b76023'
def arrow(p, q):
    ax.annotate('', xy=q, xytext=p,
                arrowprops=dict(arrowstyle='->', color=navy,
                                shrinkA=0, shrinkB=0, lw=1.3))
def label(x, y, text, c=navy):
    ax.text(x, y, text, color=c, fontsize=11, ha='center', va='center')
for x in (1, 4.45, 7.15):
    y = 0 if x == 7.15 else 1.65
    ax.add_patch(Circle((x, y), .19, fc='white', ec=navy, lw=1.3))
    label(x, y, '+')
for x, name in [(2.1, '$K(s)$'), (5.2, '$P(s)$')]:
    ax.add_patch(Rectangle((x, 1.24), 1.32, .82,
                           fc='#eef8f7', ec=teal, lw=1.4))
    label(x+.66, 1.65, name, teal)
for left, right in [(0, .81), (1.19, 2.1), (3.42, 4.26),
                    (4.64, 5.2), (6.52, 8.25)]:
    arrow((left, 1.65), (right, 1.65))
for x, name in [(.2, '$R$'), (1.55, '$E$'), (3.8, '$U$'), (8., '$Y$')]:
    label(x, 2., name)
ax.plot([7.15], [1.65], 'o', ms=4, c=navy)
arrow((7.15, 1.65), (7.15, .19))
arrow((4.45, 2.65), (4.45, 1.84))
label(4.45, 2.91, '$D$', amber)
arrow((8.25, 0), (7.34, 0))
label(8.06, .33, '$N$', amber)
ax.plot([6.96, 1], [0, 0], color=navy, lw=1.3)
arrow((1, 0), (1, 1.46))
label(.73, 1.22, '$-$', amber)
label(4, .31, '$Y+N$')
ax.set(xlim=(-.05, 8.38), ylim=(-.22, 3.2), aspect='equal')
ax.axis('off')
fig.savefig(out / 'lab02.pdf')
