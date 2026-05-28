#!/usr/bin/env python3
"""Smoke test for the Sharebird Context Pack skill.

Exercises scaffold_pack_folder.py, update_pack_index.py, and stale_packs.py
against a temp directory. Asserts the on-disk structure + the index XLSX
contents are correct.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import date, timedelta
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "skills" / "sharebird-context-pack"
SCRIPTS = SKILL_DIR / "scripts"


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess[str]:
    return subprocess.run(cmd, capture_output=True, text=True, check=False, **kwargs)


def main() -> int:
    for script in ["scaffold_pack_folder.py", "update_pack_index.py", "stale_packs.py"]:
        if not (SCRIPTS / script).exists():
            print(f"FAIL: missing {script}")
            return 1

    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir) / "acme-context-packs"
        index_path = root / "index.xlsx"
        pack_slug = "security-compliance"
        pack_name = "Security & Compliance"

        # 1) scaffold a pack folder
        r = run([sys.executable, str(SCRIPTS / "scaffold_pack_folder.py"),
                 "--root", str(root), "--pack-slug", pack_slug,
                 "--pack-name", pack_name, "--owner", "PMM + InfoSec"])
        if r.returncode != 0:
            print(f"FAIL: scaffold_pack_folder.py exited {r.returncode}")
            print(r.stdout); print(r.stderr); return 1

        pack_dir = root / "packs" / pack_slug
        for expected in [pack_dir / "README.md", pack_dir / "sources.md",
                         pack_dir / "interviews" / "notes.md",
                         pack_dir / "interviews" / ".keep"]:
            if not expected.exists():
                print(f"FAIL: expected file not created: {expected}")
                return 1

        readme = (pack_dir / "README.md").read_text()
        if pack_name not in readme:
            print(f"FAIL: README does not contain pack name '{pack_name}'")
            return 1

        # 2) add a row to the index
        r = run([sys.executable, str(SCRIPTS / "update_pack_index.py"),
                 "--index", str(index_path),
                 "--pack-name", pack_name,
                 "--domain", "Approved security / compliance language",
                 "--owner", "PMM + InfoSec",
                 "--approved-sources", "//security/RFI.md\\n//legal/AI-governance.md",
                 "--interpretation", "Use when CISO joins. Out of scope: FedRAMP.",
                 "--bump-date"])
        if r.returncode != 0:
            print(f"FAIL: update_pack_index.py exited {r.returncode}")
            print(r.stdout); print(r.stderr); return 1

        if not index_path.exists():
            print(f"FAIL: index XLSX not created at {index_path}")
            return 1

        # 3) verify index XLSX structure
        try:
            from openpyxl import load_workbook
        except ImportError:
            print("OK (skipped XLSX structural checks — openpyxl not in test env)")
            return 0

        wb = load_workbook(index_path)
        if "Index" not in wb.sheetnames:
            print(f"FAIL: 'Index' tab missing. Got {wb.sheetnames}")
            return 1
        ws = wb["Index"]
        if ws.cell(5, 1).value != pack_name:
            print(f"FAIL: row 5 col 1 expected '{pack_name}', got {ws.cell(5,1).value!r}")
            return 1
        if str(ws.cell(5, 4).value) != date.today().isoformat():
            print(f"FAIL: Last reviewed expected today, got {ws.cell(5,4).value!r}")
            return 1
        if "FedRAMP" not in str(ws.cell(5, 6).value or ""):
            print(f"FAIL: interpretation layer not set")
            return 1

        # 4) add a second, stale pack manually to test stale_packs
        ws.cell(6, 1).value = "Stale Pack"
        ws.cell(6, 3).value = "Old Owner"
        ws.cell(6, 4).value = (date.today() - timedelta(days=30)).isoformat()
        wb.save(index_path)

        r = run([sys.executable, str(SCRIPTS / "stale_packs.py"),
                 "--index", str(index_path), "--days", "14"])
        if r.returncode != 0:
            print(f"FAIL: stale_packs.py exited {r.returncode}")
            print(r.stdout); print(r.stderr); return 1
        if "Stale Pack" not in r.stdout:
            print(f"FAIL: stale_packs.py did not flag the stale row")
            print(r.stdout); return 1
        if "STALE (1 packs):" not in r.stdout:
            print(f"FAIL: stale count incorrect")
            print(r.stdout); return 1

        # 5) bump the date — pack should no longer be stale
        r = run([sys.executable, str(SCRIPTS / "update_pack_index.py"),
                 "--index", str(index_path),
                 "--pack-name", "Stale Pack",
                 "--bump-date"])
        if r.returncode != 0:
            print(f"FAIL: bump-date exited {r.returncode}")
            print(r.stdout); print(r.stderr); return 1

        r = run([sys.executable, str(SCRIPTS / "stale_packs.py"),
                 "--index", str(index_path), "--days", "14"])
        if "STALE: none" not in r.stdout:
            print(f"FAIL: bumped pack should not be stale")
            print(r.stdout); return 1

        print("OK: scaffold_pack_folder + update_pack_index + stale_packs all green")
        print(f"  scaffolded pack at {pack_dir}")
        print(f"  index XLSX at {index_path}")
        print(f"  stale → bump → fresh round-trip verified")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
