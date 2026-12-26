"""Evaluate the effect of image latency on a sampled path tracker."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

L = 2.8
K = np.array([0.12, 1.0])


def plant(distance):
    A = np.array([[1., distance], [0., 1.]])
    B = np.array([distance**2 / (2*L), distance/L])
    return A, B


def dynamics(distance, lag):
    A, B = plant(distance)
    BK = np.outer(B, K)
    if lag == 0:
        return A-BK
    F = np.zeros((2*(lag+1), 2*(lag+1)))
    F[:2, :2] = A
    F[:2, -2:] = -BK
    F[2:, :-2] = np.eye(2*lag)
    return F


def simulate(distance, mode, n=28):
    A, B = plant(distance)
    x = np.array([.02, .0])
    old, applied = x.copy(), 0.0
    y = [x[0]]
    for _ in range(n):
        estimate = {"Current": x, "Delayed": old,
                    "Predicted": A@old + B*applied}[mode]
        applied = -K@estimate
        old, x = x, A@x + B*applied
        y.append(x[0])
    return y


def main():
    fig, (a, c) = plt.subplots(1, 2, figsize=(7.15, 3.05), layout="constrained")
    D = np.linspace(0.1, 4., 200)
    for lag, colour, style in [(0, "#143958", "-"), (1, "#BB4C26", "--"),
                               (2, "#007E76", "-.")]:
        F = dynamics(3, lag)
        print("Delay, poles, radius", lag, np.linalg.eigvals(F),
              max(abs(np.linalg.eigvals(F))))
        radii = [max(abs(np.linalg.eigvals(dynamics(d, lag)))) for d in D]
        a.plot(D, radii, style, color=colour, label=f"{lag} sample(s)")
    a.axhline(1, lw=0.9, color="gray")
    a.set(xlabel="Distance per sample (m)", ylabel="Spectral radius")
    for mode, style, colour in [("Delayed", "--", "#BB4C26"),
                                ("Predicted", "-", "#007E76")]:
        c.plot(simulate(3, mode), style, color=colour, label=mode)
    assert np.allclose(simulate(3, "Predicted"), simulate(3, "Current"))
    c.set(xlabel="Sample", ylabel="Lateral error (m)")
    for ax in (a, c):
        ax.legend(fontsize=8, loc="upper left")
        ax.grid(alpha=0.23)
    folder = Path(__file__).resolve().parents[1] / "figures"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab23.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
