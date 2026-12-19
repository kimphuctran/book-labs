"""Allocate a limited number of expert reviews in a synthetic inspection queue."""

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Batch:
    name: str
    count: int
    machine_error: float
    expert_error: float
    loss: float

    def benefit(self, fee):
        return self.loss * (self.machine_error - self.expert_error) - fee


# Estimated error probabilities for the same cases under two alternative routes.
QUEUE = (
    Batch('label', 24, 0.42, 0.18, 1.0),
    Batch('seam', 18, 0.23, 0.08, 6.0),
    Batch('alignment', 20, 0.09, 0.03, 30.0),
    Batch('shade', 12, 0.36, 0.41, 2.0),
)


def allocate(batches, budget, fee, rule):
    """Choose cases under a review ceiling. Each case takes one slot."""
    if not isinstance(budget, int) or budget < 0 or not 0 <= fee < float('inf'):
        raise ValueError('Use a nonnegative integer budget and a nonnegative fee.')
    if rule == 'uncertainty':
        order = sorted(batches, key=lambda x: -x.machine_error)
    elif rule == 'benefit':
        order = sorted((x for x in batches if x.benefit(fee) > 0),
                       key=lambda x: -x.benefit(fee))
    elif rule == 'automatic':
        order = []
    else:
        raise ValueError('Unknown policy.')
    review = {x.name: 0 for x in batches}
    for batch in order:
        assigned = min(budget, batch.count)
        review[batch.name] = assigned
        budget -= assigned
    return review


def evaluate(budget=30, fee=0.1):
    rows = []
    baseline = sum(x.count * x.machine_error * x.loss for x in QUEUE)
    for rule in ('automatic', 'uncertainty', 'benefit'):
        plan = allocate(QUEUE, budget, fee, rule)
        loss = errors = 0.0
        for batch in QUEUE:
            reviewed = plan[batch.name]
            count = ((batch.count - reviewed) * batch.machine_error
                     + reviewed * batch.expert_error)
            errors += count
            loss += count * batch.loss + reviewed * fee
        rows.append(dict(rule=rule, budget=budget, fee=fee, used=sum(plan.values()),
                         **plan, expected_errors=errors, expected_cost=loss,
                         saving=baseline - loss))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget', type=int, default=30, help='available review slots')
    parser.add_argument('--fee', type=float, default=0.1, help='cost per review')
    parser.add_argument('--csv', type=Path)
    args = parser.parse_args()
    try:
        rows = evaluate(args.budget, args.fee)
    except ValueError as exc:
        parser.error(str(exc))
    print('Policy          Used   Label   Seam   Align   Shade   Errors     Cost    Saving')
    for r in rows:
        print(f"{r['rule']:<14} {r['used']:5} {r['label']:7} {r['seam']:6}"
              f" {r['alignment']:7} {r['shade']:7} {r['expected_errors']:8.2f}"
              f" {r['expected_cost']:8.2f} {r['saving']:9.2f}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
