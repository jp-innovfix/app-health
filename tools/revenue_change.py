"""Compare private daily aggregates for App Health GPT. No network access."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def formatted(number, places=4):
    rounded = number.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
    return format(rounded if rounded else abs(rounded), "f")


def count(row, field):
    value = row.get(field)
    if value is not None and (type(value) is not int or value < 0):
        raise ValueError(f"{field} must be a nonnegative integer or null")
    return value


def snapshot(row, day, zone, now):
    if row is None:
        return {"status": "missing"}
    if row.get("complete") is not True:
        return {"status": "incomplete"}
    stamp = datetime.fromisoformat(row["as_of"].replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("as_of needs a timezone offset")
    if stamp > now or stamp.astimezone(zone).date() <= day:
        return {"status": "unverified cutoff", "as_of": stamp.isoformat()}
    revenue = Decimal(str(row["revenue"]))
    if not revenue.is_finite() or revenue < 0:
        raise ValueError("gross revenue must be finite and nonnegative")
    payers, purchases = count(row, "payers"), count(row, "purchases")
    for metric in (payers, purchases):
        if metric is not None and (metric > 0) != (revenue > 0):
            raise ValueError("purchase and payer counts must agree with the presence of revenue")
    if purchases is not None and payers is not None and purchases < payers:
        raise ValueError("purchases cannot be fewer than payers")
    result = {"status": "complete", "as_of": stamp.isoformat(), "revenue": str(revenue)}
    if payers is not None:
        result.update(payers=payers, arppu=formatted(revenue / payers) if payers else None)
    if purchases is not None:
        result.update(purchases=purchases, average_purchase=formatted(revenue / purchases) if purchases else None)
    if payers and purchases is not None:
        result["purchases_per_payer"] = formatted(Decimal(purchases) / payers)
    return result


def compare(app, requested_day, days_back, now):
    for field in ("name", "currency", "timezone"):
        if not isinstance(app[field], str) or not app[field].strip():
            raise ValueError(f"{field} must be a nonempty string")
    if not isinstance(app["days"], list):
        raise ValueError("days must be an array")
    zone = ZoneInfo(app["timezone"])
    today = now.astimezone(zone).date()
    end = requested_day or today - timedelta(days=1)
    start = end - timedelta(days=days_back)
    days = {}
    for row in app["days"]:
        key = date.fromisoformat(row["date"])
        if key in days:
            raise ValueError(f"duplicate daily observation for {key}")
        days[key] = row
    result = {"app": app["name"], "currency": app["currency"], "timezone": zone.key,
              "date": end.isoformat(), "baseline_date": start.isoformat()}
    if end >= today:
        return dict(result, status="report date has not closed")
    before = snapshot(days.get(start), start, zone, now)
    after = snapshot(days.get(end), end, zone, now)
    result.update(baseline=before, current=after)
    if before["status"] != "complete" or after["status"] != "complete":
        return dict(result, status="comparison unavailable")

    r0, r1 = Decimal(before["revenue"]), Decimal(after["revenue"])
    delta = r1 - r0
    result.update(status="complete", revenue_change=str(delta),
                  change_percent=formatted(100 * delta / r0, 2) if r0 else None)
    p0, p1 = before.get("payers"), after.get("payers")
    if p0 and p1:
        # Midpoint attribution splits the interaction equally between the two factors.
        payer_effect = (p1 - p0) * (r0 / p0 + r1 / p1) / 2
        displayed_payer_effect = formatted(payer_effect)
        result["contributions"] = {
            "payer_count": displayed_payer_effect,
            "spend_per_payer": formatted(Decimal(formatted(delta)) - Decimal(displayed_payer_effect)),
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="private aggregate JSON file")
    parser.add_argument("--date", type=date.fromisoformat, help="report date, defaults to local yesterday per app")
    parser.add_argument("--baseline", choices=("previous-day", "same-weekday"), default="previous-day")
    args = parser.parse_args()
    days_back = 1 if args.baseline == "previous-day" else 7
    now = datetime.now(timezone.utc)
    try:
        apps = json.loads(args.input.read_text(encoding="utf-8"), parse_float=Decimal)["apps"]
        if not isinstance(apps, list) or not apps:
            raise ValueError("apps must be a nonempty list")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(2, f"Invalid input: {error}\n")
    reports = []
    failed = False
    for app in apps:
        try:
            reports.append(compare(app, args.date, days_back, now))
        except (KeyError, TypeError, AttributeError, ValueError, InvalidOperation, ZoneInfoNotFoundError) as error:
            name = app.get("name", "unnamed") if isinstance(app, dict) else "unnamed"
            reports.append({"app": name, "status": "invalid input", "detail": str(error)})
            failed = True
    print(json.dumps(reports, indent=2, ensure_ascii=False))
    return 2 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
