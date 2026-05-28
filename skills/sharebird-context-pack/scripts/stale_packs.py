"""Scan an index.xlsx for packs that haven't been reviewed recently.

Usage:
    python3 stale_packs.py --index ~/Documents/context-packs/acme/index.xlsx [--days 14]

Prints one line per stale pack to stdout:
    {pack_name}\\t{last_reviewed}\\t{days_since}\\t{owner}

Exit code 0 even if stale packs exist (this is a report, not a check).
"""

from __future__ import annotations

import argparse
from datetime import date, datetime
from pathlib import Path

from openpyxl import load_workbook


def parse_date(s: str | None) -> date | None:
    if not s:
        return None
    text = str(s).strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    # openpyxl can return a datetime object directly
    if isinstance(s, datetime):
        return s.date()
    if isinstance(s, date):
        return s
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", required=True, help="Path to index.xlsx")
    parser.add_argument("--days", type=int, default=14, help="Pack is stale after this many days (default 14)")
    args = parser.parse_args(argv)

    index_path = Path(args.index).expanduser().resolve()
    if not index_path.exists():
        print(f"index not found: {index_path}")
        return 1

    wb = load_workbook(index_path)
    ws = wb["Index"]

    today = date.today()
    stale_rows: list[tuple[str, str, int, str]] = []
    no_date_rows: list[tuple[str, str]] = []
    fresh_count = 0

    for r in range(5, ws.max_row + 1):
        name = ws.cell(r, 1).value
        if not name:
            continue
        last_reviewed_raw = ws.cell(r, 4).value
        owner = str(ws.cell(r, 3).value or "(unassigned)")
        last_reviewed = parse_date(last_reviewed_raw)
        if last_reviewed is None:
            no_date_rows.append((str(name), owner))
            continue
        days_since = (today - last_reviewed).days
        if days_since > args.days:
            stale_rows.append((str(name), last_reviewed.isoformat(), days_since, owner))
        else:
            fresh_count += 1

    print(f"Scanned {fresh_count + len(stale_rows) + len(no_date_rows)} packs in {index_path.name}")
    print(f"Stale threshold: {args.days} days\n")

    if stale_rows:
        print(f"STALE ({len(stale_rows)} packs):")
        for name, date_str, days, owner in sorted(stale_rows, key=lambda x: -x[2]):
            print(f"  {name}\t{date_str}\t{days}d\t{owner}")
    else:
        print("STALE: none — all packs fresh.")

    if no_date_rows:
        print(f"\nNO DATE ({len(no_date_rows)} packs — never marked reviewed):")
        for name, owner in no_date_rows:
            print(f"  {name}\t-\t-\t{owner}")

    print(f"\nFRESH: {fresh_count} packs")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
