"""One more reading? Exact inference in a three-node diagnostic network."""

import argparse
import csv
from pathlib import Path

# P(alarm | normal), P(alarm | defect) for two equally sensitive sensors.
ALARM = (0.08, 0.90)
INSPECT = 4.0
MISS = 50.0


def loss(probability):
    """Minimum conditional expected loss given a posterior defect probability."""
    return min(INSPECT, MISS * probability)


def evaluate(prior=0.02, copy=0.5):
    """Buy sensor B only if it can improve decisions after an alarm from A.

    B repeats A with probability copy. Otherwise B draws a fresh reading
    independently of A given the true condition. All losses are in cost units.
    """
    if not 0 <= prior <= 1 or not 0 <= copy <= 1:
        raise ValueError("Both probabilities must be in [0, 1].")
    mass = [(1 - prior) * ALARM[0], prior * ALARM[1]]
    alarm_rate = sum(mass)
    post_a = mass[1] / alarm_rate
    after = 0.0
    results = {}
    for value, key in [(1, 'positive'), (0, 'negative')]:
        joint = []
        for state, base in enumerate(mass):
            p = copy + (1 - copy) * ALARM[state]
            joint.append(base * (p if value else 1 - p))
        total = sum(joint)
        results[key] = joint[1] / total if total else None
        # Unnormalised Bayes loss remains zero for impossible observations.
        after += min(INSPECT * total, MISS * joint[1]) / alarm_rate
    gain = loss(post_a) - after
    return dict(copy=copy, alarm_rate=alarm_rate, post_a=post_a,
                post_b_alarm=results['positive'], post_b_clear=results['negative'],
                cost_now=loss(post_a), cost_with_b=after,
                break_even_fee=max(0.0, gain))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prior', type=float, default=0.02, help='defect probability')
    parser.add_argument('--csv', type=Path, help='export unrounded values')
    args = parser.parse_args()
    if not 0 <= args.prior <= 1:
        parser.error('--prior must be in [0, 1]')
    rows = [evaluate(args.prior, i / 10) for i in range(11)]
    print('Given an alarm from A. Inspect at a defect probability of at least 8%.')
    print('Copy rate   P(D|A+)  P(D|A+,B+)  P(D|A+,B-)   Act now   With B   Max fee')
    for r in rows:
        clear = '—' if r['post_b_clear'] is None else f"{r['post_b_clear']:.3%}"
        print(f"{r['copy']:9.0%} {r['post_a']:9.3%} {r['post_b_alarm']:11.3%}"
              f" {clear:>11} {r['cost_now']:9.3f} {r['cost_with_b']:8.3f}"
              f" {r['break_even_fee']:9.3f}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
