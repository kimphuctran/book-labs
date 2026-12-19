"""Enumerate six-job schedules with a penalty for consecutive heavy tasks."""

import argparse
import csv
from dataclasses import dataclass
from itertools import permutations
import math


@dataclass(frozen=True)
class Job:
    name: str
    family: str
    duration: int
    due: int
    heavy: bool


# All jobs are available at time zero. Times are in 10-minute units.
JOBS = (
    Job("A", "red", 2, 2, True), Job("B", "red", 3, 5, True),
    Job("C", "blue", 2, 8, True), Job("D", "red", 1, 10, False),
    Job("E", "blue", 2, 13, False), Job("F", "blue", 3, 16, False),
)


def score(order, penalty=6.0, setup=1):
    """Minimise summed tardiness plus a weight per consecutive heavy pair."""
    if not (0 <= penalty < math.inf and 0 <= setup < math.inf):
        raise ValueError("Use finite, nonnegative penalty and setup values.")
    elapsed = tardiness = switches = pairs = 0
    previous = None
    for job in order:
        if previous is not None:
            if job.family != previous.family:
                switches += 1
                elapsed += setup
            if previous.heavy and job.heavy:
                pairs += 1
        elapsed += job.duration
        tardiness += max(0, elapsed - job.due)
        previous = job
    return dict(order="".join(j.name for j in order), tardiness=tardiness,
                switches=switches, heavy_pairs=pairs, finish=elapsed,
                objective=tardiness + penalty * pairs)


def frontier(jobs=JOBS, penalty=6.0, setup=1):
    """Keep the least tardy schedule for each attainable pair count."""
    if not 1 <= len(jobs) <= 8:
        raise ValueError("Enumeration is intended for one to eight jobs.")
    best = {}
    for order in permutations(jobs):
        r = score(order, penalty, setup)
        count = r["heavy_pairs"]
        rank = (r["tardiness"], r["finish"], r["order"])
        if count not in best or rank < best[count][0]:
            best[count] = (rank, r)
    return sorted((entry[1] for entry in best.values()),
                  key=lambda r: (r["objective"], r["heavy_pairs"], r["finish"], r["order"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--penalty", type=float, default=6, help="Tardiness units per heavy pair")
    parser.add_argument("--setup", type=int, default=1, help="Time lost on a family change")
    parser.add_argument("--csv", metavar="FILE")
    args = parser.parse_args()
    try:
        frontier_rows = frontier(penalty=args.penalty, setup=args.setup)
    except ValueError as exc:
        parser.error(str(exc))
    rows = [dict(rank=i, penalty=args.penalty, setup=args.setup, **r)
            for i, r in enumerate(frontier_rows, 1)]
    print("Rank  Order   Tardiness   Changes  Heavy pairs   Finish  Objective")
    for r in rows:
        print(f"{r['rank']:4}  {r['order']} {r['tardiness']:10} {r['switches']:9}"
              f" {r['heavy_pairs']:12} {r['finish']:8} {r['objective']:10.2f}")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
