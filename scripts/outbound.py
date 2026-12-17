"""Local checks using aggregate counts only. No network, credentials or files."""
import argparse
import json
import sys
from collections import Counter
from datetime import date
from decimal import Decimal, ROUND_HALF_UP


def count(value):
    if type(value) is not int or value < 0:
        raise ValueError("Use nonnegative integer counts, including explicit zeros")
    return value


def capacity(requested, steps, days):
    """One fixed sender pool, final dates after calendar adjustments."""
    count(requested)
    if not isinstance(steps, list) or not steps or not isinstance(days, dict):
        raise ValueError("Provide email step dates and a daily budget for each")
    rows = {}
    for day, touches in sorted(Counter(steps).items()):
        if date.fromisoformat(day).isoformat() != day:
            raise ValueError("Expected YYYY-MM-DD dates")
        row = days[day]
        free = count(row["capacity"]) - count(row["committed"]) - count(row["reserved"])
        rows[day] = dict(free=free, touches=touches, ceiling=max(0, free) // touches)
    limit = min(row["ceiling"] for row in rows.values())
    fits = min(requested, limit)
    for row in rows.values():
        row["remaining"] = row["free"] - fits * row["touches"]
    return dict(fits=fits, defer=requested - fits, ceiling=limit,
                limiting_dates=[d for d in rows if rows[d]["ceiling"] == limit],
                existing_deficits=[d for d in rows if rows[d]["free"] < 0], days=rows)


def compare(a, b):
    """Rates per 100 sends, for matching periods and compatible event definitions."""
    if not isinstance(a["window"], str) or not a["window"].strip() or a["window"] != b["window"]:
        raise ValueError("The reporting windows must match")
    result = {"window": a["window"]}
    for key in ("replies", "bounces"):
        rates = []
        for row in (a, b):
            sent = count(row["sent"])
            events = None if row.get(key) is None else count(row[key])
            rates.append(Decimal(events) * 100 / sent if sent and events is not None else None)
        delta = rates[1] - rates[0] if None not in rates else None
        result[key] = {
            label: None if rate is None else str(rate.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
            for label, rate in zip(("a_per_100", "b_per_100", "b_minus_a_pp"), [*rates, delta])
        }
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=["capacity", "compare"])
    mode = cli.parse_args().mode
    try:
        print(json.dumps({"capacity": capacity, "compare": compare}[mode](**json.load(sys.stdin)), indent=2))
    except (KeyError, TypeError, ValueError, ArithmeticError):
        cli.error("Incomplete or invalid aggregate input. Check dates, fields and counts against README.")
