"""Add or update a row in the company-level pack index XLSX.

Usage:
    # Add a row
    python3 update_pack_index.py --index ~/Documents/context-packs/acme/index.xlsx \
                                 --pack-name "Security & Compliance" \
                                 --domain "Approved security / compliance language" \
                                 --owner "PMM + InfoSec" \
                                 --approved-sources "//security/RFI-canonical.md\\n//legal/AI-governance.md" \
                                 --interpretation "Use when CISO joins; out of scope: FedRAMP."

    # Bump Last reviewed on an existing row
    python3 update_pack_index.py --index ~/Documents/context-packs/acme/index.xlsx \
                                 --pack-name "Security & Compliance" \
                                 --bump-date

If the index file doesn't exist, this script creates it with the right
chrome (eyebrow + title + Sharebird brand styling). If the row exists,
the supplied fields overwrite; missing fields stay unchanged.

Columns: Pack name | Domain / product area | Owner | Last reviewed |
Approved sources | Interpretation layer
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.worksheet import Worksheet

TEAL = "0283A9"
CYAN = "03AADB"
INK = "101828"
MUTED = "667085"
HEADER_FILL = "F2F4F7"
SUBTLE_BORDER = "E4E7EC"

COLUMNS = [
    "Pack name",
    "Domain / product area",
    "Owner",
    "Last reviewed",
    "Approved sources",
    "Interpretation layer",
]

HEADER_COMMENTS = {
    "Approved sources": (
        "Links only. The corpus already has the content. Include a free-form "
        "notes.md per pack with insights from interviews with key people."
    ),
    "Interpretation layer": (
        "Short note: when to use this pack, what's out of scope, the speakable "
        "positioning sentence the rep can say out loud."
    ),
    "Last reviewed": (
        "Maintenance is the work. Set a cadence (every 2 weeks) and stick to it."
    ),
}

WIDTHS = {"A": 26, "B": 26, "C": 22, "D": 16, "E": 60, "F": 62}
HEADER_ROW = 4
FIRST_DATA_ROW = 5


def _thin_border() -> Border:
    side = Side(style="thin", color=SUBTLE_BORDER)
    return Border(left=side, right=side, top=side, bottom=side)


def _wrap_align() -> Alignment:
    return Alignment(wrap_text=True, vertical="top", horizontal="left")


def _build_chrome(ws: Worksheet) -> None:
    """Write eyebrow + title + header row + dropdown padding rows."""
    for col, w in WIDTHS.items():
        ws.column_dimensions[col].width = w

    # Eyebrow
    eb = ws.cell(row=1, column=1, value="SHAREBIRD · PRODUCT CONTEXT PACK · INDEX")
    eb.font = Font(name="Calibri", bold=True, size=9, color=TEAL)
    eb.alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[1].height = 18

    # Title
    tt = ws.cell(row=2, column=1, value="Context Pack Index")
    tt.font = Font(name="Calibri", bold=True, size=16, color=INK)
    tt.alignment = Alignment(vertical="center", horizontal="left")
    ws.row_dimensions[2].height = 28

    # Headers
    border = _thin_border()
    fill = PatternFill("solid", fgColor=HEADER_FILL)
    for i, label in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=HEADER_ROW, column=i, value=label)
        cell.font = Font(name="Calibri", bold=True, size=11, color=INK)
        cell.fill = fill
        cell.alignment = Alignment(vertical="center", horizontal="left", wrap_text=True)
        cell.border = border
        if label in HEADER_COMMENTS:
            cell.comment = Comment(HEADER_COMMENTS[label], "Sharebird Context Pack")
    ws.row_dimensions[HEADER_ROW].height = 36

    # Padding for dropdowns
    for r in range(FIRST_DATA_ROW, FIRST_DATA_ROW + 25):
        for c in range(1, len(COLUMNS) + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = border
            cell.alignment = _wrap_align()
        ws.row_dimensions[r].height = 60

    ws.freeze_panes = f"B{FIRST_DATA_ROW}"


def load_or_create_index(path: Path) -> Workbook:
    if path.exists():
        return load_workbook(path)
    wb = Workbook()
    wb.remove(wb.active)
    ws = wb.create_sheet("Index")
    _build_chrome(ws)
    return wb


def find_row_by_name(ws: Worksheet, pack_name: str) -> int | None:
    for r in range(FIRST_DATA_ROW, ws.max_row + 1):
        cell_value = ws.cell(r, 1).value
        if cell_value and str(cell_value).strip().lower() == pack_name.strip().lower():
            return r
    return None


def first_empty_row(ws: Worksheet) -> int:
    for r in range(FIRST_DATA_ROW, ws.max_row + 1):
        if not ws.cell(r, 1).value:
            return r
    return ws.max_row + 1


def write_row(ws: Worksheet, row: int, *, pack_name: str | None = None,
              domain: str | None = None, owner: str | None = None,
              last_reviewed: str | None = None, approved_sources: str | None = None,
              interpretation: str | None = None) -> None:
    border = _thin_border()
    for col, val in [(1, pack_name), (2, domain), (3, owner), (4, last_reviewed),
                     (5, approved_sources), (6, interpretation)]:
        if val is not None:
            cell = ws.cell(row=row, column=col, value=val)
            cell.font = Font(name="Calibri", size=11, color=INK)
            cell.alignment = _wrap_align()
            cell.border = border
    ws.row_dimensions[row].height = 96


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--index", required=True, help="Path to index.xlsx (created if missing)")
    parser.add_argument("--pack-name", required=True, help="Pack name; used as row key for lookup")
    parser.add_argument("--domain", help="Domain / product area")
    parser.add_argument("--owner", help="Owner")
    parser.add_argument("--last-reviewed", help="YYYY-MM-DD; auto-set to today if --bump-date")
    parser.add_argument("--approved-sources", help="Newline-separated link list (\\n in CLI args)")
    parser.add_argument("--interpretation", help="Interpretation layer note")
    parser.add_argument("--bump-date", action="store_true", help="Set Last reviewed to today")
    args = parser.parse_args(argv)

    index_path = Path(args.index).expanduser().resolve()
    index_path.parent.mkdir(parents=True, exist_ok=True)

    wb = load_or_create_index(index_path)
    ws = wb["Index"]

    target_row = find_row_by_name(ws, args.pack_name)
    if target_row is None:
        target_row = first_empty_row(ws)
        action = "added new row"
    else:
        action = "updated existing row"

    last_reviewed = args.last_reviewed
    if args.bump_date:
        last_reviewed = date.today().isoformat()

    # Unescape \n in CLI source list
    approved = args.approved_sources.replace("\\n", "\n") if args.approved_sources else None

    write_row(
        ws, target_row,
        pack_name=args.pack_name if target_row == first_empty_row(ws) or ws.cell(target_row, 1).value is None else args.pack_name,
        domain=args.domain,
        owner=args.owner,
        last_reviewed=last_reviewed,
        approved_sources=approved,
        interpretation=args.interpretation,
    )

    wb.save(index_path)
    print(f"{action} for '{args.pack_name}' at row {target_row}")
    print(f"saved: {index_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
