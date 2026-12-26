"""Fit joint friction and compare a raw and a damping-limited compensator."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp


def main():
    # Synthetic torque measurements in a distinct operating regime
    velocity = np.linspace(-2, 2, 201)
    load = 4.5 * velocity + 0.06 * np.cos(8 * velocity)
    gain = np.linalg.lstsq(velocity[:, None], load, rcond=None)[0].item()
    print("Estimated coefficient, rms residual", gain,
          np.sqrt(np.mean((load - gain * velocity)**2)))
    J, b, kp, kd = 1.0, 1.0, 9.0, 2.0
    limit = 0.8 + kd - 0.4
    t = np.linspace(0, 4, 501)
    fig, (a, c) = plt.subplots(1, 2, figsize=(7.1, 2.95), layout="constrained")
    for g, label, colour, style in [(0, "PD", "#143958", "-"),
                                    (gain, "Raw fit", "#BB4C26", "--"),
                                    (min(limit, gain), "Limited", "#007E76", "-.")]:
        damping = b + kd - g

        def rhs(_, state):
            q, v = state
            return v, (-kp * q - damping * v) / J

        run = solve_ivp(rhs, (t[0], t[-1]), [0.05, 0], t_eval=t,
                        rtol=1e-10, atol=1e-12)
        assert run.success
        q, v = run.y
        energy = (J*v**2 + kp*q**2)/2
        print(label, "poles", np.roots([J, damping, kp]),
              "final / initial energy", energy[-1]/energy[0])
        assert (damping < 0) == (energy[-1] > energy[0])
        a.plot(t, q, style, color=colour, label=label)
        c.semilogy(t, energy/energy[0], style, color=colour)
    a.set(ylabel="Angle error (rad)", xlabel="Time (s)")
    c.set(ylabel="Relative energy", xlabel="Time (s)")
    a.legend(fontsize=8, loc="upper left")
    for ax in [a, c]:
        ax.grid(alpha=0.23)
    folder = Path(__file__).resolve().parents[1] / "figures"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab21.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
