"""How often does a network lose an entire window of sensor readings?"""

import argparse
import csv
from pathlib import Path


def evaluate(loss=0.05, persistence=0.6, horizon=120, window=4):
    """Exact absorbing-state recursion for a stationary binary Markov chain."""
    if not 0 <= loss <= 1 or not 0 <= persistence <= 1:
        raise ValueError('Loss and persistence must be in [0, 1].')
    if horizon < 1 or window < 1:
        raise ValueError('Horizon and window must be positive.')
    after_ok = loss * (1 - persistence)
    after_loss = after_ok + persistence
    # State j counts trailing losses among paths that have never hit the limit.
    # Initialising the first transmission separately preserves stationarity.
    states = [0.0] * min(window, horizon + 1)
    states[0] = 1 - loss
    alarm = loss if window == 1 else 0.0
    if window > 1:
        states[1] = loss
    for _ in range(1, horizon):
        nxt = [0.0] * len(states)
        for j, mass in enumerate(states):
            p = after_loss if j else after_ok
            nxt[0] += mass * (1 - p)
            if j + 1 == window:
                alarm += mass * p
            elif j + 1 < len(nxt):
                nxt[j + 1] = mass * p
        states = nxt
    return dict(loss_probability=loss, persistence=persistence, horizon=horizon,
                window=window, expected_losses=loss * horizon,
                p_loss_after_success=after_ok, p_loss_after_loss=after_loss,
                p_any_outage=alarm)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--loss', type=float, default=0.05)
    parser.add_argument('--horizon', type=int, default=120)
    parser.add_argument('--window', type=int, default=4)
    parser.add_argument('--csv', type=Path)
    args = parser.parse_args()
    try:
        rows = [evaluate(args.loss, c, args.horizon, args.window)
                for c in (0, 0.25, 0.5, 0.6, 0.75, 0.9, 0.98, 1)]
    except ValueError as exc:
        parser.error(str(exc))
    print(f'At least one run of {args.window} missed readings in {args.horizon} transmissions')
    print('Persistence   Mean lost   Loss after OK   Loss after loss   Outage probability')
    for row in rows:
        print(f"{row['persistence']:11.2f} {row['expected_losses']:11.2f}"
              f" {row['p_loss_after_success']:15.3%} {row['p_loss_after_loss']:17.3%}"
              f" {row['p_any_outage']:20.5%}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
