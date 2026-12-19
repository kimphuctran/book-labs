"""Explain synthetic equipment alerts after allowing for the applied load."""

import argparse
import csv
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Reading:
    label: str
    load: float  # Fraction of rated load
    temperature: float  # degrees C
    vibration: float  # mm/s


READINGS = (
    Reading("normal", .50, 56, 1.65),
    Reading("high-load", .95, 69, 2.45),
    Reading("warm", .50, 63, 1.60),
    Reading("shaking", .55, 57, 2.90),
    Reading("mixed", .40, 57, 1.90),
    Reading("cold", .60, 51, 1.70),
)


def baseline(load):
    if not 0 <= load <= 1:
        raise ValueError("Load must be a fraction from zero to one.")
    return 40 + 30 * load, 0.6 + 2 * load


def explain(reading, threshold=9.0, adjusted=True):
    """Return additive contributions and a deterministic alert decision."""
    if not 0 < threshold < math.inf:
        raise ValueError("Use a positive finite threshold.")
    if not all(map(math.isfinite, (reading.temperature, reading.vibration))):
        raise ValueError("Use finite sensor readings.")
    if not 0 <= reading.load <= 1:
        raise ValueError("Load must be a fraction from zero to one.")
    temp_ref, vib_ref = baseline(reading.load if adjusted else 0.5)
    z_t = (reading.temperature - temp_ref) / 2.0
    z_v = (reading.vibration - vib_ref) / 0.25
    score = z_t**2 + z_v**2
    if math.isclose(abs(z_t), abs(z_v)):
        largest = "tie"
    else:
        largest = "temperature" if abs(z_t) > abs(z_v) else "vibration"
    return dict(case=reading.label, reference="load" if adjusted else "fixed",
                threshold=threshold, load=reading.load, temp_z=z_t, vib_z=z_v,
                temp_points=z_t**2, vib_points=z_v**2, score=score,
                alert=score >= threshold, largest=largest)


def compare(threshold=9.0):
    return [explain(r, threshold, adjusted)
            for r in READINGS for adjusted in (False, True)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=float, default=9, help="Squared distance for review")
    parser.add_argument("--csv", metavar="FILE")
    args = parser.parse_args()
    try:
        rows = compare(args.threshold)
    except ValueError as exc:
        parser.error(str(exc))
    print("Case       Reference  Temp pts   Vib pts    Total  Alert  Largest term")
    for r in rows:
        print(f"{r['case']:<11}{r['reference']:<9} {r['temp_points']:9.2f}"
              f" {r['vib_points']:9.2f} {r['score']:8.2f}  "
              f"{'yes' if r['alert'] else 'no':<7}{r['largest']}")
    if args.csv:
        with open(args.csv, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)


if __name__ == "__main__":
    main()
