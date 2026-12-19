"""Practice schedules for a simulated four-way engineering diagnosis task."""

import argparse
import csv


CHANCE = 0.25
INITIAL = 0.32
# Probability that the trainee attempts a diagnosis before accepting a cue.
ATTEMPT = {"direct": 0.20, "guided": 0.85}


def score(knowledge):
    """Unaided accuracy if the trainee guesses when the mechanism is unknown."""
    return CHANCE + (1 - CHANCE) * knowledge


def simulate(cases=24, gap=7, advice=0.90, learning=0.11, decay=0.02, transfer=0.65):
    """Return one row per schedule. Accuracy fields are probabilities, not counts."""
    if type(cases) is not int or not 2 <= cases <= 10000:
        raise ValueError("cases must be an integer between 2 and 10000")
    if type(gap) is not int or gap < 0:
        raise ValueError("gap must be a nonnegative integer")
    for name, value in (("advice", advice), ("learning", learning),
                        ("decay", decay), ("transfer", transfer)):
        if not 0 <= value <= 1:
            raise ValueError(f"{name} must be a probability in [0, 1]")

    half = cases // 2
    schedules = {
        "Direct": ["direct"] * cases,
        "Guided": ["guided"] * cases,
        "Guided first": ["guided"] * half + ["direct"] * (cases - half),
        "Guided last": ["direct"] * (cases - half) + ["guided"] * half,
    }
    rows = []
    for label, sequence in schedules.items():
        known = INITIAL
        total = 0.0
        for mode in sequence:
            attempt = ATTEMPT[mode]
            # After an unsuccessful attempt, 45% use advice and the rest guess.
            fallback = 0.45 * advice + 0.55 * CHANCE
            after_attempt = known + (1 - known) * fallback
            total += attempt * after_attempt + (1 - attempt) * advice
            # One case per day. Active practice can teach an unknown mechanism.
            known += (1 - known) * learning * attempt
            known *= 1 - decay

        retained = known * (1 - decay) ** gap
        rows.append({
            "schedule": label, "guided_cases": sequence.count("guided"),
            "assisted": total / cases, "next_day": score(known),
            "delayed": score(retained), "transfer": score(transfer * retained),
        })
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", type=int, default=24, help="practice days (2–10000)")
    parser.add_argument("--gap", type=int, default=7, help="extra days without practice")
    parser.add_argument("--advice", type=float, default=0.90, help="accuracy of AI advice")
    parser.add_argument("--learning", type=float, default=0.11, help="learning chance per attempt")
    parser.add_argument("--decay", type=float, default=0.02, help="daily knowledge loss fraction")
    parser.add_argument("--transfer", type=float, default=0.65, help="share of knowledge applicable on a new machine")
    parser.add_argument("--csv", metavar="FILE", help="also save schedule results as probabilities")
    args = vars(parser.parse_args())
    path = args.pop("csv")
    try:
        rows = simulate(**args)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Synthetic diagnoses | {args['cases']} practice days | {args['gap']} extra days off")
    print(f"Before practice: {score(INITIAL):.1%} unaided. Last three columns use no AI.")
    print(f"{'Schedule':<15}{'Guided days':>12}{'Assisted':>12}{'Next day':>12}{'Delayed':>12}{'Transfer':>12}")
    for row in rows:
        print(f"{row['schedule']:<15}{row['guided_cases']:>12}" +
              "".join(f"{row[k]:>12.2%}" for k in ("assisted", "next_day", "delayed", "transfer")))
    if path:
        with open(path, "w", newline="", encoding="utf-8") as file:
            table = csv.DictWriter(file, fieldnames=rows[0].keys())
            table.writeheader()
            table.writerows(rows)


if __name__ == "__main__":
    main()
