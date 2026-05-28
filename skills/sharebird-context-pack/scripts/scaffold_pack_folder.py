"""Scaffold the on-disk folder structure for one context pack.

Usage:
    python3 scaffold_pack_folder.py --root ~/Documents/context-packs/acme \
                                    --pack-slug security-compliance \
                                    --pack-name "Security & Compliance" \
                                    --owner "PMM + InfoSec lead"

Creates:
    {root}/packs/{pack-slug}/
        README.md          # interpretation layer (when-to-use / out-of-scope / speakable line)
        sources.md         # approved source link list
        interviews/
            notes.md       # rolling free-form capture
            .keep          # placeholder so empty folder stays in git

Idempotent — re-running on an existing pack overwrites README/sources only
if the user passes --force.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

README_TEMPLATE = """\
# {pack_name}

**Pack slug:** `{pack_slug}`
**Owner:** {owner}
**Last reviewed:** {today}
**Status:** Draft

## Interpretation layer

> 2-4 short sentences. When to use this pack. What's explicitly out of scope.
> The one speakable positioning sentence the rep can say out loud.

_(Fill in after first interview.)_

## When to use this pack

_(Specific deal moments / personas / segments where this pack carries the right answer.)_

## What's explicitly out of scope

_(What this pack does NOT cover. Point to other packs that do.)_

## Speakable positioning sentence

_(The one sentence the rep can say out loud in a 30-second customer moment.)_

## Maintenance cadence

Review every 2 weeks. Bump `Last reviewed` above when refreshed.
"""

SOURCES_TEMPLATE = """\
# Sources for {pack_name}

Curated list of approved source materials this pack indexes. The agent (and
reps) treat these as canonical. The pack does NOT re-author them — it
points at them.

## Approved sources

- (paste link or path)
- (paste link or path)
- (paste link or path)

## Interview notes (this pack)

- `interviews/notes.md` — rolling free-form capture
- `interviews/YYYY-MM-DD-{{persona-slug}}.md` — per-session interview files

## Notes

_Add any caveats about source freshness, gating, or access requirements._
"""

NOTES_TEMPLATE = """\
# Interview notes — {pack_name}

Free-form running capture of insights from interviews with key people
(PMs, security, sales, customer-facing teams). One session per dated
subfile in `./` (e.g., `2026-05-28-skeptical-ciso.md`); this file is
the running synthesis.

## Open questions

- (capture things you want to ask next)

## Resolved insights

- (capture decisions / facts that are settled)
"""


def write(path: Path, content: str, *, force: bool) -> str:
    if path.exists() and not force:
        return f"  skip (exists): {path}"
    path.write_text(content, encoding="utf-8")
    return f"  wrote: {path}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Path to the company-level context-packs folder")
    parser.add_argument("--pack-slug", required=True, help="kebab-case slug")
    parser.add_argument("--pack-name", required=True, help="Display name")
    parser.add_argument("--owner", default="", help="Pack owner")
    parser.add_argument("--force", action="store_true", help="Overwrite README / sources if they exist")
    args = parser.parse_args(argv)

    root = Path(args.root).expanduser().resolve()
    pack_dir = root / "packs" / args.pack_slug
    interviews_dir = pack_dir / "interviews"

    interviews_dir.mkdir(parents=True, exist_ok=True)
    (interviews_dir / ".keep").touch(exist_ok=True)

    today = date.today().isoformat()
    context = {
        "pack_name": args.pack_name,
        "pack_slug": args.pack_slug,
        "owner": args.owner or "(unassigned)",
        "today": today,
    }

    print(f"scaffolding pack at: {pack_dir}")
    print(write(pack_dir / "README.md", README_TEMPLATE.format(**context), force=args.force))
    print(write(pack_dir / "sources.md", SOURCES_TEMPLATE.format(**context), force=args.force))
    print(write(interviews_dir / "notes.md", NOTES_TEMPLATE.format(**context), force=args.force))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
