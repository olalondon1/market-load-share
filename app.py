"""Split a market truck's whole-naira fares by cargo weight on each leg."""
import argparse
import csv
from fractions import Fraction


def shares(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, []) != ["leg", "fare_ngn", "lot", "kg"]:
        raise ValueError("expected leg,fare_ngn,lot,kg")
    legs = {}
    for row in reader:
        try:
            leg, fare, lot, weight = (s.strip() for s in row)
            fare, weight = int(fare), int(weight)
            if not leg or not lot or weight <= 0 or fare < 0:
                raise ValueError("check IDs, positive kg and nonnegative fare")
            price, loads = legs.setdefault(leg, (fare, {}))
            if price != fare:
                raise ValueError("conflicting prices for the same leg")
            if lot in loads:
                raise ValueError("duplicate lot on this leg")
            loads[lot] = weight
        except ValueError as exc:
            raise ValueError(f"line {reader.line_num}: {exc}") from exc
    if not legs:
        raise ValueError("no loads")

    # Round only once per trip so small fractions survive across legs.
    exact = {}
    total = 0
    for price, loads in legs.values():
        total += price
        mass = sum(loads.values())
        for lot, kg in loads.items():
            exact[lot] = exact.get(lot, 0) + Fraction(price * kg, mass)
    due = {k: int(v) for k, v in exact.items()}
    rank = sorted(due, key=lambda k: (due[k] - exact[k], k))
    for lot in rank[:total - sum(due.values())]:
        due[lot] += 1
    return dict(sorted(due.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    args = parser.parse_args()
    try:
        with open(args.manifest, encoding="utf-8-sig", newline="") as f:
            amounts = shares(f)
        for lot, amount in amounts.items():
            print(f"{lot}  NGN {amount:,}")
        print(f"Trip total  NGN {sum(amounts.values()):,}")
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
