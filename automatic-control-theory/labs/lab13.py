"""Cross-check a held thermal model against a time-domain simulation."""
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
from scipy.signal import cont2discrete
from scipy.integrate import solve_ivp

C, G, K, h = 10., 2., 8., 1.
t = np.linspace(0, 8, 401)
plant = ct.tf([1], [C, G])
loop = ct.feedback(K * plant, 1)
y = ct.step_response(loop, t).outputs
y_exact = K/(G+K)*(1-np.exp(-(G+K)*t/C))
ivp = solve_ivp(lambda t, y: (K-(G+K)*y)/C, (0, t[-1]), [0.],
                t_eval=t, rtol=1e-10, atol=1e-12)
assert ivp.success and np.max(abs(ivp.y[0]-y_exact)) < 1e-9
assert np.max(abs(y-y_exact)) < 1e-11
A, B, D1, D0 = [np.array([[v]]) for v in [-G/C, 1/C, 1., 0.]]
Ad, Bd, *_ = cont2discrete((A, B, D1, D0), h)
a, b = Ad.item(), Bd.item()
def simulate(K, n=8):
    x = np.zeros(n+1)
    for k in range(n):
        u = K*(1-x[k])
        x[k+1] = a*x[k] + b*u
    return x
print("a, b, closed digital pole, critical K:", a, b, a-b*K, (1+a)/b)
assert abs(a-b*K) < 1 < abs(a-b*22)
assert np.isclose(simulate(K)[1], b*K)
fig, ax = plt.subplots(1,2,**style)
ax[0].plot(t,y,color=c,label="Continuous")
ax[0].plot(simulate(K),"o--",color=d,label="Sampled")
ax[1].plot(simulate(22),"o-",color=d,label="Sampled, K = 22")
for v in ax:
    v.set(xlabel="Time (s)",ylabel="Temperature rise (K)")
    v.legend(frameon=False,fontsize=8)
for v in ax:
    v.grid(alpha=.22)
fig.savefig(out / "lab13.pdf")
plt.close(fig)
