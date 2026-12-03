from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from fang_yuan_corpus import build, get_chapter, search  # noqa: E402


def _write_epub(path: Path) -> None:
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(
            "OEBPS/chapter0001.xhtml",
            "<html><head><title>第一章</title></head><body><p>春秋蝉 重生 记忆</p></body></html>",
        )
        archive.writestr(
            "OEBPS/chapter0002.xhtml",
            "<html><head><title>第二章</title></head><body><p>资源与计划。</p></body></html>",
        )


def test_private_index_build_search_and_chapter(tmp_path: Path) -> None:
    epub = tmp_path / "sample.epub"
    database = tmp_path / "private.sqlite3"
    _write_epub(epub)

    report = build(epub, database)
    assert report["chapter_count"] == 2
    assert report["last_chapter"] == 2

    matches = search(database, "春秋蝉 重生")
    assert len(matches) == 1
    assert matches[0][0] == 1

    chapter = get_chapter(database, 2)
    assert chapter is not None
    assert chapter[0] == "第二章"
    assert "资源与计划" in chapter[1]
