"""Compare voting architectures at fixed marginal channel error rates."""

import argparse
import csv
from math import comb
from pathlib import Path


def tail(n, k, error, common):
    """Probability that at least k channels err on the same demand.

    A shared shock has probability common * error. Given no shock, each
    channel errs independently with a residual probability chosen so the
    unconditional channel error remains exactly error.
    """
    if not 1 <= k <= n or not 0 <= error <= 1 or not 0 <= common <= 1:
        raise ValueError('Require 1 <= k <= n and probabilities in [0, 1].')
    shock = error * common
    if shock == 1:
        return 1.0
    q = (error - shock) / (1 - shock)
    independent = sum(comb(n, j) * q**j * (1 - q)**(n - j)
                      for j in range(k, n + 1))
    return shock + (1 - shock) * independent


def evaluate(n, k, common=0.1, demand=0.01, miss_cost=100.0):
    """Trip when at least k of n channels report a hazardous condition."""
    if not 0 <= demand <= 1 or not 0 <= miss_cost < float('inf'):
        raise ValueError('Invalid demand probability or miss cost.')
    miss = tail(n, n - k + 1, 0.03, common)
    nuisance = tail(n, k, 0.005, common)
    loss = demand * miss_cost * miss + (1 - demand) * nuisance
    return dict(channels=n, votes_required=k, common_fraction=common,
                demand_probability=demand, miss_cost=miss_cost,
                miss_given_demand=miss, trip_given_normal=nuisance,
                loss_per_10000=loss * 10000)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demand', type=float, default=0.01,
                        help='probability of a hazardous condition per interval')
    parser.add_argument('--miss-cost', type=float, default=100.0,
                        help='miss cost in units of one unnecessary trip')
    parser.add_argument('--csv', type=Path)
    args = parser.parse_args()
    try:
        rows = [evaluate(n, k, c, args.demand, args.miss_cost)
                for c in (0, 0.1, 0.5, 1) for n, k in ((1, 1), (2, 1), (3, 2), (3, 3))]
    except ValueError as exc:
        parser.error(str(exc))
    print('Shared fraction   Vote   Miss | hazard   Trip | normal   Loss / 10k')
    for row in rows:
        print(f"{row['common_fraction']:15.0%}    {row['votes_required']}/{row['channels']}"
              f" {row['miss_given_demand']:15.5%} {row['trip_given_normal']:15.5%}"
              f" {row['loss_per_10000']:12.3f}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
