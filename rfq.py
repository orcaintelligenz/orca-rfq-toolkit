"""Validate and normalize generic RFQ line items without external dependencies."""
import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

UNITS = {"ea": "each", "each": "each", "pcs": "each", "pc": "each",
         "kg": "kg", "g": "g", "m": "m", "mm": "mm", "l": "L", "set": "set"}

def normalize(rows):
    """Return normalized lines and validation errors, preserving source row numbers."""
    items, errors, seen = [], [], set()
    for i, row in enumerate(rows, start=2):
        item = {key: (row.get(key) or "").strip() for key in ("line_id", "description", "quantity", "unit")}
        problems = []
        if not item["line_id"]:
            problems.append("line_id missing")
        elif item["line_id"] in seen:
            problems.append("duplicate line_id")
        else:
            seen.add(item["line_id"])
        if not item["description"]:
            problems.append("description missing")
        try:
            qty = Decimal(item["quantity"])
            if not qty.is_finite() or qty <= 0:
                raise ValueError()
        except (InvalidOperation, ValueError):
            problems.append("quantity must be a finite positive number")
        unit = UNITS.get(item["unit"].lower())
        if unit is None:
            problems.append("unknown or missing unit")
        if problems:
            errors.append({"row": i, "line_id": item["line_id"], "errors": problems})
            continue
        items.append({"line_id": item["line_id"], "description": item["description"],
                      "quantity": str(qty), "unit": unit, "source_row": i})
    return {"items": items, "errors": errors}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="CSV file with line_id, description, quantity, unit")
    parser.add_argument("-o", "--output", type=Path, help="Write JSON report to this path")
    args = parser.parse_args(argv)
    try:
        with args.input.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            required = {"line_id", "description", "quantity", "unit"}
            if not reader.fieldnames or not required.issubset(reader.fieldnames):
                raise ValueError("CSV is missing required columns")
            report = normalize(reader)
        result = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.write_text(result, encoding="utf-8")
        else:
            sys.stdout.write(result)
        return 1 if report["errors"] else 0
    except (OSError, UnicodeError, csv.Error, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
