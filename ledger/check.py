#!/usr/bin/env python3
"""Validate ledger/works.csv and ledger/articles.csv (UTF-8 no BOM, LF, schema, uniqueness, refs)."""
import csv
import datetime as dt
from pathlib import Path
import sys

LEDGER_DIR = Path(__file__).resolve().parent
REPO_ROOT = LEDGER_DIR.parent
WORKS_CSV = LEDGER_DIR / "works.csv"
ARTICLES_CSV = LEDGER_DIR / "articles.csv"

EXPECTED_WORKS = [
    "work_id", "status", "owner", "locked_at", "title_ja", "title_orig",
    "aliases", "author", "aliases_author", "parent_id", "contains",
    "volumes", "existing_ja", "source", "license", "folder", "note", "region", "era",
]
EXPECTED_ARTICLES = [
    "note_key", "url", "work_id", "part", "title", "published_at", "model", "role",
]
VALID_STATUSES = {"candidate", "reserved", "in_progress", "drafted", "published", "skipped"}


def check_encoding_and_lf(path: Path, errors: list[str]) -> None:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"BOM detected in {path.name}")
    if b"\r" in raw:
        errors.append(f"CRLF detected in {path.name}")


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    for p in (WORKS_CSV, ARTICLES_CSV):
        check_encoding_and_lf(p, errors)

    work_ids: set[str] = set()
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=9)))

    with WORKS_CSV.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED_WORKS:
            errors.append(f"works.csv header mismatch: {reader.fieldnames}")
        works_count = 0
        for row in reader:
            works_count += 1
            wid = (row.get("work_id") or "").strip()
            if not wid:
                errors.append("Empty work_id in works.csv")
                continue
            if wid in work_ids:
                errors.append(f"Duplicate work_id: {wid}")
            work_ids.add(wid)

            status = (row.get("status") or "").strip()
            if status not in VALID_STATUSES:
                errors.append(f"Invalid status '{status}' for {wid}")
            if status in {"reserved", "in_progress"} and not (row.get("owner") or "").strip():
                errors.append(f"Missing owner for {status} work: {wid}")
            if status == "reserved" and (row.get("locked_at") or "").strip():
                try:
                    locked = dt.datetime.fromisoformat(row["locked_at"].strip())
                    if (now - locked).days > 7:
                        warnings.append(f"Expired reservation (>7 days): {wid}")
                except ValueError:
                    warnings.append(f"Unparseable locked_at for {wid}: {row['locked_at']}")

            folder = (row.get("folder") or "").strip()
            if folder and not (REPO_ROOT / folder).is_dir():
                errors.append(f"Folder not found for {wid}: {folder}")

    note_keys: set[str] = set()
    with ARTICLES_CSV.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != EXPECTED_ARTICLES:
            errors.append(f"articles.csv header mismatch: {reader.fieldnames}")
        articles_count = 0
        for row in reader:
            articles_count += 1
            nk = (row.get("note_key") or "").strip()
            if not nk:
                errors.append("Empty note_key in articles.csv")
                continue
            if nk in note_keys:
                errors.append(f"Duplicate note_key: {nk}")
            note_keys.add(nk)

            wid = (row.get("work_id") or "").strip()
            if wid != "non-translation" and wid not in work_ids:
                errors.append(f"Unknown work_id '{wid}' in articles.csv for {nk}")

    print(f"Checked works.csv ({works_count} rows) and articles.csv ({articles_count} rows).")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[ERROR] {e}", file=sys.stderr)
    if errors:
        return 1
    print("OK: All ledger checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
