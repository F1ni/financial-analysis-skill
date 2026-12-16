"""Calculate a batch of financial metrics from sourced, compatible inputs."""

import argparse
import json
import sys
from decimal import Decimal, DecimalException, localcontext
from pathlib import Path


USAGE = """
Pass a JSON file path or pipe a JSON array into stdin. Each item needs a unique
"id", an "op", and a "values" array. Use decimal strings to preserve precision.
Provide like units, currencies and periods where the formula requires them.
Use null for a missing input. The result stores decimal values as strings and
returns null with a reason for unavailable or invalid calculations.

Operations:
  sum         Sum one or more values.
  average     Arithmetic mean of one or more values.
  difference  First minus second. Use for FCF (cash flow minus positive capex)
              or to calculate percentage-point changes from percentages.
  product     First times second. For a 20% sensitivity, pass "0.20".
  ratio       First divided by second, e.g. price over positive forward EPS
              or enterprise value over EBIT.
  percent     First divided by second times 100, e.g. margin, ROIC, or mix share.
  growth      (Current / prior - 1) times 100. A nonpositive prior period
              produces an unavailable result. Consider an absolute change.
  cagr        ((Ending / starting) ** (1 / periods) - 1) times 100.
              Pass [ending, starting, periods]. All three inputs must be positive.

Example:
  [{"id":"gross_margin","op":"percent","values":["42.5","100"]},
   {"id":"revenue_yoy","op":"growth","values":["100","80"]},
   {"id":"revenue_cagr_3y","op":"cagr","values":["133.1","100","3"]}]
"""


def decimal_value(value):
    if value is None:
        raise ValueError("missing input")
    if isinstance(value, bool) or not isinstance(value, (int, Decimal, str)):
        raise ValueError("input must be a number or a decimal string")
    number = Decimal(value)
    if not number.is_finite():
        raise ValueError("input must be finite")
    return number


def calculate(operation, values):
    if not isinstance(values, list):
        raise ValueError("values must be an array")
    if operation == "sum":
        if not values:
            raise ValueError("sum requires at least one value")
        return sum(map(decimal_value, values), Decimal(0))
    if operation == "average":
        if not values:
            raise ValueError("average requires at least one value")
        items = list(map(decimal_value, values))
        return sum(items, Decimal(0)) / Decimal(len(items))
    if operation == "cagr":
        if len(values) != 3:
            raise ValueError("cagr requires [ending, starting, periods]")
        ending, starting, periods = map(decimal_value, values)
        if ending <= 0 or starting <= 0 or periods <= 0:
            raise ValueError("cagr requires positive ending, starting and period values")
        return (((ending / starting).ln() / periods).exp() - Decimal(1)) * Decimal(100)
    if operation not in ("difference", "product", "ratio", "percent", "growth"):
        raise ValueError("unknown operation")
    if len(values) != 2:
        raise ValueError("operation requires two values")

    first, second = map(decimal_value, values)
    if operation == "difference":
        return first - second
    if operation == "product":
        return first * second
    if operation == "growth":
        if second <= 0:
            raise ValueError("growth requires a positive prior value")
        return (first - second) * 100 / second
    if second == 0:
        raise ValueError("denominator is zero")
    if operation == "percent":
        return first * 100 / second
    return first / second


def calculate_batch(requests):
    if not isinstance(requests, list):
        raise ValueError("expected a JSON array of calculation requests")
    results = {}
    with localcontext() as context:
        context.prec = 34
        for request in requests:
            if not isinstance(request, dict):
                raise ValueError("each calculation request must be an object")
            name = request.get("id")
            if not isinstance(name, str) or not name.strip() or name in results:
                raise ValueError("each request must have a unique nonempty id")
            try:
                number = calculate(request.get("op"), request.get("values"))
                results[name] = {"value": str(number)}
            except ValueError as error:
                results[name] = {"value": None, "reason": str(error)}
            except DecimalException:
                results[name] = {"value": None, "reason": "invalid decimal input or result"}
    return results


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, epilog=USAGE, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("input", nargs="?", type=Path, help="UTF-8 JSON file (defaults to stdin)")
    args = parser.parse_args()
    try:
        payload = args.input.read_text(encoding="utf-8-sig") if args.input else sys.stdin.read()
        requests = json.loads(payload, parse_float=Decimal)
        results = calculate_batch(requests)
        print(json.dumps(results, indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f"calculate.py: {error}\n")


if __name__ == "__main__":
    main()
