#!/usr/bin/env python3
"""Build and query a private, local SQLite index for a user-owned EPUB."""

from __future__ import annotations

import argparse
import re
import sqlite3
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path

CHAPTER_RE = re.compile(r"(?:^|/)chapter(\d+)\.xhtml$", re.IGNORECASE)
DEFAULT_DB = Path("data/private/fang-yuan.sqlite3")


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() in {"title", "h1"}:
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in {"title", "h1"}:
            self._in_title = False

    def handle_data(self, data: str) -> None:
        value = " ".join(data.split())
        if value:
            self.parts.append(value)
            if self._in_title and not self.title:
                self.title = value

    @property
    def text(self) -> str:
        return " ".join(self.parts)


def iter_chapters(epub: Path):
    with zipfile.ZipFile(epub) as archive:
        items = []
        for name in archive.namelist():
            match = CHAPTER_RE.search(name)
            if match:
                items.append((int(match.group(1)), name))
        for number, name in sorted(items):
            parser = TextExtractor()
            parser.feed(archive.read(name).decode("utf-8", errors="replace"))
            yield number, parser.title or f"Chapter {number}", parser.text


def audit(epub: Path) -> dict[str, object]:
    count = 0
    first_number = None
    last_number = None
    last_text = ""
    for number, _title, body in iter_chapters(epub):
        count += 1
        if first_number is None:
            first_number = number
        last_number = number
        last_text = body
    if count == 0:
        raise ValueError("No chapterNNNN.xhtml documents found in the EPUB.")
    return {
        "chapter_count": count,
        "first_chapter": first_number,
        "last_chapter": last_number,
        "last_chapter_unfinished": "未完待续" in last_text,
    }


def build(epub: Path, database: Path, replace: bool = False) -> dict[str, object]:
    report = audit(epub)
    database.parent.mkdir(parents=True, exist_ok=True)
    if database.exists() and not replace:
        raise FileExistsError(f"{database} already exists. Use --replace to rebuild.")
    if replace and database.exists():
        database.unlink()
    with sqlite3.connect(database) as conn:
        conn.execute(
            "CREATE TABLE chapters ("
            "number INTEGER PRIMARY KEY, title TEXT NOT NULL, body TEXT NOT NULL)"
        )
        conn.executemany(
            "INSERT INTO chapters(number, title, body) VALUES (?, ?, ?)",
            iter_chapters(epub),
        )
        conn.execute("CREATE INDEX chapters_title ON chapters(title)")
    return report


def search(database: Path, query: str, limit: int = 20) -> list[tuple[int, str, str]]:
    terms = [term for term in query.split() if term]
    if not terms:
        raise ValueError("Provide at least one search term.")
    clauses = " AND ".join("instr(body, ?) > 0" for _ in terms)
    sql = f"SELECT number, title, body FROM chapters WHERE {clauses} ORDER BY number LIMIT ?"
    with sqlite3.connect(database) as conn:
        rows = conn.execute(sql, [*terms, limit]).fetchall()
    results = []
    for number, title, body in rows:
        positions = [body.find(term) for term in terms]
        pos = max(0, min(p for p in positions if p >= 0) - 70)
        results.append((number, title, body[pos : pos + 220]))
    return results


def get_chapter(database: Path, number: int) -> tuple[str, str] | None:
    with sqlite3.connect(database) as conn:
        row = conn.execute(
            "SELECT title, body FROM chapters WHERE number = ?", (number,)
        ).fetchone()
    return row


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    sub = parser.add_subparsers(dest="command", required=True)

    audit_parser = sub.add_parser("audit", help="Inspect chapter structure without exporting text.")
    audit_parser.add_argument("epub", type=Path)

    build_parser = sub.add_parser("build", help="Build a private local chapter index.")
    build_parser.add_argument("epub", type=Path)
    build_parser.add_argument("--replace", action="store_true")

    search_parser = sub.add_parser(
        "search",
        help="Search literal phrases; space-separated terms use AND.",
    )
    search_parser.add_argument("query")

    chapter_parser = sub.add_parser("chapter", help="Print one chapter from the local database.")
    chapter_parser.add_argument("number", type=int)

    args = parser.parse_args()
    try:
        if args.command == "audit":
            print(audit(args.epub))
        elif args.command == "build":
            print(build(args.epub, args.db, args.replace))
            print(f"Private local index written to: {args.db}")
        elif args.command == "search":
            for number, title, snippet in search(args.db, args.query):
                print(f"\n[{number:04d}] {title}\n{snippet}\n")
        elif args.command == "chapter":
            row = get_chapter(args.db, args.number)
            if row is None:
                print(f"Chapter {args.number} not found.", file=sys.stderr)
                return 1
            print(f"# {row[0]}\n\n{row[1]}")
    except (OSError, ValueError, zipfile.BadZipFile, sqlite3.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
