"""Audit a pooled risk score using two synthetic production sites."""

import argparse
import csv
from pathlib import Path


def audit(rows):
    """Compute calibration and squared error from (score, count, events) bins."""
    if not rows or any(n <= 0 or not 0 <= k <= n or not 0 <= s <= 1
                       for s, n, k in rows):
        raise ValueError('Provide nonempty bins with valid scores and event counts.')
    if len({s for s, n, k in rows}) != len(rows):
        raise ValueError('Combine equal scores before computing calibration.')
    count = sum(n for _, n, _ in rows)
    # Error for an event is (1 - s)^2, and for a non-event it is s^2.
    brier = sum(k * (1 - s)**2 + (n - k) * s**2 for s, n, k in rows) / count
    return dict(count=count, events=sum(k for _, _, k in rows),
                mean_score=sum(s * n for s, n, k in rows) / count,
                signed_gap=sum(k - n * s for s, n, k in rows) / count,
                ece=sum(abs(k - n * s) for s, n, k in rows) / count,
                brier=brier)


def evaluate(share_a=50, gap=8):
    """Generate exact counts with equal bin frequencies within each site.

    share_a is in percent. gap is in percentage points on either side of
    the score, with site A above and B below the forecast.
    """
    if not (isinstance(share_a, int) and 1 <= share_a <= 99
            and isinstance(gap, int) and 0 <= gap <= 10):
        raise ValueError('Use integer share 1–99 and gap 0–10.')
    bins = {'A': [], 'B': [], 'Pooled': []}
    for score in (10, 30, 50, 70, 90):
        a = share_a * (score + gap)
        b = (100 - share_a) * (score - gap)
        bins['A'].append((score / 100, share_a * 100, a))
        bins['B'].append((score / 100, (100 - share_a) * 100, b))
        bins['Pooled'].append((score / 100, 10000, a + b))
    return [dict(site=site, share_a_pct=share_a, offset_pp=gap, **audit(data))
            for site, data in bins.items()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--share-a', type=int, default=50, help='percent of lots at A')
    parser.add_argument('--gap', type=int, default=8, help='offset in percentage points')
    parser.add_argument('--csv', type=Path)
    args = parser.parse_args()
    try:
        rows = evaluate(args.share_a, args.gap)
    except ValueError as exc:
        parser.error(str(exc))
    print('Site       Lots   Events   Mean score    Event rate   Signed gap       ECE     Brier')
    for r in rows:
        print(f"{r['site']:<8} {r['count']:6} {r['events']:8}"
              f" {r['mean_score']:12.1%} {r['events']/r['count']:13.1%}"
              f" {r['signed_gap']:+12.1%} {r['ece']:9.1%} {r['brier']:9.4f}")
    if args.csv:
        with args.csv.open('w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == '__main__':
    main()
