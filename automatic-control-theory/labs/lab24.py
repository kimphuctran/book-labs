"""Explore balance recovery under learned foot placement and limited reach."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

omega, reach, T = 3.0, 0.30, 0.30
gain = 3.1


def step(z, period=T):
    return np.exp(omega*period)*z - np.clip(gain*z, -reach, reach)


def main():
    a = np.exp(omega*T)
    bound = reach/(a-1)
    print("Multiplier, linear radius, one-step limit, basin radius",
          a-gain, reach/gain, reach/a, bound)
    assert abs(a-gain) < 1 and np.isclose(step(bound), bound)
    z = np.linspace(-.25, .25, 501)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.15, 3.15), layout="constrained")
    ax.axvspan(-bound, bound, alpha=0.1, color="#007E76")
    ax.plot(z, z, "--", color="#6C7376", label="Identity")
    ax.plot(z, step(z), color="#143958", label="Step map")
    ax.plot([-bound, bound], [-bound, bound], "o", color="#BB4C26", ms=5)
    ax.set(xlabel="Current offset (m)", ylabel="Next offset (m)")
    for start, colour, style in [(0.08, "#143958", "-"), (0.20, "#007E76", "-."),
                                  (0.21, "#BB4C26", "--")]:
        trace = [start]
        for _ in range(12):
            trace.append(step(trace[-1]))
            if abs(trace[-1]) > .45:
                break
        print("Start, final offset, steps", start, trace[-1], len(trace)-1)
        bx.plot(trace, style, color=colour, marker=".", label=f"{start:.2f} m")
    bx.set(xlabel="Step index", ylabel="Offset (m)")
    for axis in [ax, bx]:
        axis.grid(alpha=0.23)
        axis.legend(fontsize=8)
    folder = Path(__file__).resolve().parents[1] / "figures"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab24.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
