"""Replay conflicting dispatch recommendations with and without a dwell rule."""
from pathlib import Path
import itertools
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


A = np.array([[0.6, 0.8], [0.0, 0.6]])
modes = (A, A.T)


def replay(requests, hold):
    x = np.array([0.0, 1.0])
    path = [x.copy()]
    log = []
    for k, request in enumerate(requests):
        if k % hold == 0:
            action = request
        x = modes[action] @ x
        path.append(x.copy())
        log.append(action)
    return np.array(path), np.array(log)


def main():
    print("Alternating product poles", np.linalg.eigvals(A.T @ A))
    for j in range(1, 6):
        M = np.linalg.matrix_power(A, j)
        print("Dwell, two-norm, infinity norm", j, np.linalg.norm(M, 2),
              np.linalg.norm(M, np.inf))
    worst = max(np.linalg.norm(np.linalg.matrix_power(M, 3), 2) for M in modes)
    assert worst < 1 and np.linalg.norm(A, 2) > 1
    # Finite check only. The induced-norm proof handles all block strings.
    for seq in itertools.product((0, 1), repeat=5):
        path, _ = replay(np.repeat(seq, 3), 3)
        assert np.linalg.norm(path[-1]) <= worst**5 + 1e-12
    fig, (a, c) = plt.subplots(2, 1, figsize=(6.8, 3.65), layout="constrained",
                               gridspec_kw={"height_ratios": [2, 1]})
    for dwell, label, colour, style in [(1, "Ungated", "#BB4C26", "--"),
                                        (3, "Three-period hold", "#007E76", "-")]:
        path, log = replay(np.arange(36) % 2, dwell)
        print(label, "last norm", np.linalg.norm(path[-1]))
        a.semilogy(np.linalg.norm(path, axis=1), style, color=colour, label=label)
        c.step(np.arange(len(log)+1), np.r_[log,log[-1]], where="post",
               color=colour, ls=style, lw=2 if dwell == 3 else 1)
    a.set(ylabel="Error norm", xlim=(0, 36))
    c.set(ylabel="Mode", xlabel="Dispatch period", xlim=(0, 36), ylim=(-.2, 1.2))
    c.set_yticks([0, 1], ["A", "B"])
    a.legend(fontsize=8)
    for ax in [a, c]:
        ax.grid(alpha=0.23)
    folder = Path(__file__).resolve().parents[1] / "figures"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab22.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
