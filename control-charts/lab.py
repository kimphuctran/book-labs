"""Upper Shewhart and CUSUM charts for a synthetic, standardised process."""

import argparse
import csv
import math
import random
from statistics import mean, stdev


def run_lengths(samples, limit=2.78, allowance=0.5, boundary=4.08):
    """First upper signals on the same path, or None for a censored chart."""
    shewhart = cusum = None
    statistic = 0.0
    for t, value in enumerate(samples, 1):
        if shewhart is None and value >= limit:
            shewhart = t
        statistic = max(0.0, statistic + value - allowance)
        if cusum is None and statistic >= boundary:
            cusum = t
        if shewhart is not None and cusum is not None:
            break
    return shewhart, cusum


def simulate(shift, trials=1000, horizon=2000, seed=1729):
    """Estimate E[min(T, horizon)] from independent zero-state starts."""
    if trials < 2 or horizon < 1 or not math.isfinite(shift):
        raise ValueError("Use a finite shift, at least two trials and a positive horizon.")
    records = {"Shewhart": [], "CUSUM": []}
    for i in range(trials):
        # A separate stream per trial preserves pairing across shifts even
        # when both charts stop early and consume different numbers of draws.
        rng = random.Random(seed + i)
        path = (rng.gauss(shift, 1.0) for _ in range(horizon))
        for values, time in zip(records.values(), run_lengths(path)):
            values.append(time)

    rows = []
    for chart, times in records.items():
        capped = [horizon if t is None else t for t in times]
        rows.append(dict(chart=chart, shift=shift, trials=trials, horizon=horizon,
                         mean_capped=mean(capped), mc_se=stdev(capped) / math.sqrt(trials),
                         censored=times.count(None), seed=seed))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shift", type=float, default=0.75, help="Positive shift in sigma units")
    parser.add_argument("--trials", type=int, default=1000)
    parser.add_argument("--horizon", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=1729)
    parser.add_argument("--csv", metavar="FILE")
    args = parser.parse_args()
    if not math.isfinite(args.shift) or args.shift <= 0 or args.trials < 2 or args.horizon < 1:
        parser.error("Use a positive finite shift, at least two trials and a positive horizon.")
    rows = [r for s in (0.0, args.shift)
            for r in simulate(s, args.trials, args.horizon, args.seed)]
    print(f"Zero-state trials: {args.trials}   Horizon: {args.horizon}   Seed: {args.seed}")
    print("Chart        Shift   Capped mean    MC SE  Censored")
    for r in rows:
        print(f"{r['chart']:<11} {r['shift']:6.2f} {r['mean_capped']:13.2f}"
              f" {r['mc_se']:8.2f} {r['censored']:9}")
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
