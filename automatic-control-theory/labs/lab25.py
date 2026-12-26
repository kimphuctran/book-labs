"""Fit an autoregression, then compare forecast and replenishment objectives."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    r = 0.65
    rng = np.random.default_rng(25)
    innovations = rng.normal(size=30000)
    d = np.zeros_like(innovations)
    for k in range(1, len(d)):
        d[k] = r*d[k-1] + innovations[k]
    train = d[100:10100]
    fit = np.linalg.lstsq(train[:-1, None], train[1:], rcond=None)[0].item()
    test = d[10100:]
    print("Training slope", fit)
    fig, (a, c) = plt.subplots(1, 2, figsize=(7.15, 3.2), layout="constrained")
    x = np.linspace(0, 1.25, 240)
    a.plot(x, 1+x**2-2*r*x, color="#143958", label="Forecast error")
    a.plot(x, 1+2*x*(1+x)*(1-r), "--", color="#BB4C26", label="Orders")
    a.plot(x, 2+2*r+x**2-2*x*(r+r**2), "-.", color="#007E76", label="Net stock")
    a.axvline(fit, lw=.9, color="gray")
    a.set(xlabel="Forecast coefficient", ylabel="Variance / demand variance")
    c.plot(test[:30], color="#143958", lw=1, label="Demand")
    for theta, colour, style in [(0, "#007E76", "-."), (fit, "#BB4C26", "--")]:
        y, due_now, due_next = 0., 0., 0.
        orders, stock = [], []
        for value in test:
            y += due_now - value
            position = y + due_next
            order = theta*value - position
            due_now, due_next = due_next, order
            orders.append(order)
            stock.append(y)
        orders, stock = np.asarray(orders), np.asarray(stock)
        err = test[1:]-theta*test[:-1]
        assert np.allclose(orders[1:], (1+theta)*test[1:] - theta*test[:-1])
        assert np.allclose(stock[2:], theta*test[:-2]-test[1:-1]-test[2:])
        print("Slope, normalized forecast, orders, stock", theta,
              np.array([np.var(err), np.var(orders), np.var(stock)])/np.var(test))
        if theta:
            c.plot(orders[:30], style, color=colour, label="Orders with fit")
    c.set(xlabel="Test period", ylabel="Deviation (units)")
    for ax in (a, c):
        ax.legend(fontsize=8)
        ax.grid(alpha=0.23)
    folder = Path(__file__).resolve().parents[1] / "figures"
    folder.mkdir(exist_ok=True)
    fig.savefig(folder / "lab25.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
