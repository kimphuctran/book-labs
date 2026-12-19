"""Allocate scarce inspection slots using synthetic quality predictions."""

import argparse
import csv
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Lot:
    name: str
    risk: float  # Probability that the entire lot needs rework
    loss: float  # Cost of releasing such a lot
    review: float  # All-in inspection and containment cost

    def __post_init__(self):
        if not (0 <= self.risk <= 1 and 0 <= self.loss < math.inf and 0 <= self.review < math.inf):
            raise ValueError("Check probability and cost ranges.")

    @property
    def benefit(self):
        return self.risk * self.loss - self.review


LOTS = (
    Lot("A", .82, 45, 10), Lot("B", .64, 32, 12), Lot("C", .48, 80, 14),
    Lot("D", .30, 600, 22), Lot("E", .24, 500, 35), Lot("F", .15, 150, 18),
    Lot("G", .07, 900, 20), Lot("H", .03, 140, 16), Lot("I", .01, 130, 12),
)


def select(lots, capacity, policy):
    """Return the chosen lot names. All inspections occupy one slot."""
    if capacity < 0:
        raise ValueError("Capacity must be nonnegative.")
    if policy == "release":
        return ()
    if policy == "risk":
        ordered = sorted(lots, key=lambda a: (-a.risk, a.name))
    elif policy == "value":
        ordered = sorted((a for a in lots if a.benefit > 0),
                         key=lambda a: (-a.benefit, a.name))
    else:
        raise ValueError("Unknown policy.")
    return tuple(a.name for a in ordered[:capacity])


def evaluate(lots, chosen, risk_factor=1.0):
    """Expected loss under a stress scenario, keeping the decision fixed."""
    if not 0 <= risk_factor < math.inf:
        raise ValueError("The risk factor must be finite and nonnegative.")
    missed = [a for a in lots if a.name not in chosen]
    risks = [min(1.0, a.risk * risk_factor) for a in missed]
    review_cost = sum(a.review for a in lots if a.name in chosen)
    escape_cost = sum(a.loss * p for a, p in zip(missed, risks))
    return dict(review_cost=review_cost, escape_cost=escape_cost,
                expected_escapes=sum(risks), total_cost=review_cost + escape_cost)


def compare(capacity=3, risk_factor=1.0, lots=LOTS):
    if len({a.name for a in lots}) != len(lots):
        raise ValueError("Each lot requires a unique name.")
    rows = []
    for policy in ("release", "risk", "value"):
        chosen = select(lots, capacity, policy)
        rows.append(dict(policy=policy, capacity=capacity, risk_factor=risk_factor,
                         inspected=" ".join(chosen), **evaluate(lots, chosen, risk_factor)))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capacity", type=int, default=3, help="Available inspection slots")
    parser.add_argument("--risk-factor", type=float, default=1.0,
                        help="Multiplier applied after the inspection decision to assess residual risk")
    parser.add_argument("--csv", metavar="FILE")
    args = parser.parse_args()
    try:
        rows = compare(args.capacity, args.risk_factor)
    except ValueError as exc:
        parser.error(str(exc))
    print("Policy   Inspected             Escaped lots   Review cost  Escape cost    Total")
    for r in rows:
        print(f"{r['policy']:<9}{r['inspected'] or '-':<22} {r['expected_escapes']:10.2f}"
              f" {r['review_cost']:13.2f} {r['escape_cost']:12.2f} {r['total_cost']:8.2f}")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
