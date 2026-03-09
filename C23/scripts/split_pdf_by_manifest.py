#!/usr/bin/env python3
"""Split a PDF using logical-page ranges from a JSON manifest.

Typical workflow:
1) Validate manifest:
   python C23/scripts/split_pdf_by_manifest.py --check-manifest
2) Dry-run with guessed offset:
   python C23/scripts/split_pdf_by_manifest.py --dry-run
3) If ranges look right, write files:
   python C23/scripts/split_pdf_by_manifest.py --offset <N>
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Chunk:
    order: int
    chunk_id: str
    title: str
    logical_start: int | None
    logical_end: int | None
    pdf_start: int | None
    pdf_end: int | None


def _load_manifest(manifest_path: Path) -> tuple[dict[str, Any], list[Chunk]]:
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"Manifest not found: {manifest_path}")
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Manifest JSON parse error at {exc.lineno}:{exc.colno}: {exc.msg}")

    raw_chunks = data.get("chunks")
    if not isinstance(raw_chunks, list) or not raw_chunks:
        raise SystemExit("Manifest must contain a non-empty 'chunks' array.")

    chunks: list[Chunk] = []
    for i, raw in enumerate(raw_chunks, start=1):
        if not isinstance(raw, dict):
            raise SystemExit(f"Chunk #{i} must be a JSON object.")

        chunk_id = str(raw.get("id", "")).strip()
        title = str(raw.get("title", "")).strip()
        if not chunk_id:
            raise SystemExit(f"Chunk #{i} is missing a valid 'id'.")
        if not title:
            raise SystemExit(f"Chunk '{chunk_id}' is missing a valid 'title'.")

        logical_start = raw.get("logical_start")
        logical_end = raw.get("logical_end")
        pdf_start = raw.get("pdf_start")
        pdf_end = raw.get("pdf_end")

        has_logical = logical_start is not None or logical_end is not None
        has_pdf = pdf_start is not None or pdf_end is not None
        if has_logical == has_pdf:
            raise SystemExit(
                f"Chunk '{chunk_id}' must define either logical_start/logical_end "
                f"or pdf_start/pdf_end."
            )

        if has_logical:
            if not isinstance(logical_start, int) or not isinstance(logical_end, int):
                raise SystemExit(f"Chunk '{chunk_id}' logical range must be integers.")
            if logical_start < 1 or logical_end < logical_start:
                raise SystemExit(f"Chunk '{chunk_id}' has invalid logical range.")
            chunk = Chunk(i, chunk_id, title, logical_start, logical_end, None, None)
        else:
            if not isinstance(pdf_start, int) or not isinstance(pdf_end, int):
                raise SystemExit(f"Chunk '{chunk_id}' PDF range must be integers.")
            if pdf_start < 1 or pdf_end < pdf_start:
                raise SystemExit(f"Chunk '{chunk_id}' has invalid PDF range.")
            chunk = Chunk(i, chunk_id, title, None, None, pdf_start, pdf_end)

        chunks.append(chunk)

    return data, chunks


def _sanitize_filename(name: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._-]+", "_", name.strip())
    return name.strip("._") or "chunk"


def _resolve_offset(
    cli_offset: int | None,
    manifest_default_offset: Any,
    total_pdf_pages: int | None,
    max_logical_end: int | None,
) -> int:
    if cli_offset is not None:
        return cli_offset

    if isinstance(manifest_default_offset, int):
        return manifest_default_offset

    if total_pdf_pages is None or max_logical_end is None:
        raise SystemExit(
            "Offset is required. Pass --offset or set 'default_offset' in manifest."
        )

    guessed = total_pdf_pages - max_logical_end
    if guessed < 0:
        raise SystemExit(
            "Auto offset guess is negative. Provide --offset explicitly."
        )
    return guessed


def _materialize_ranges(
    chunks: list[Chunk],
    offset: int,
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for chunk in chunks:
        if chunk.logical_start is not None:
            pdf_start = chunk.logical_start + offset
            pdf_end = chunk.logical_end + offset  # type: ignore[arg-type]
            logical_start = chunk.logical_start
            logical_end = chunk.logical_end
        else:
            pdf_start = chunk.pdf_start  # type: ignore[assignment]
            pdf_end = chunk.pdf_end  # type: ignore[assignment]
            logical_start = None
            logical_end = None

        if pdf_start < 1 or pdf_end < pdf_start:
            raise SystemExit(
                f"Chunk '{chunk.chunk_id}' maps to invalid PDF range "
                f"{pdf_start}-{pdf_end}. Check --offset."
            )

        out.append(
            {
                "order": chunk.order,
                "id": chunk.chunk_id,
                "title": chunk.title,
                "logical_start": logical_start,
                "logical_end": logical_end,
                "pdf_start": pdf_start,
                "pdf_end": pdf_end,
                "pages": pdf_end - pdf_start + 1,
            }
        )
    return out


def _split_large_ranges(
    ranges: list[dict[str, Any]],
    split_large: int | None,
) -> list[dict[str, Any]]:
    if split_large is None:
        return ranges
    if split_large < 1:
        raise SystemExit("--split-large must be >= 1")

    expanded: list[dict[str, Any]] = []
    for item in ranges:
        pages = item["pages"]
        if pages <= split_large:
            expanded.append(item)
            continue

        part = 1
        start = item["pdf_start"]
        while start <= item["pdf_end"]:
            end = min(start + split_large - 1, item["pdf_end"])
            sub = dict(item)
            sub["id"] = f"{item['id']}_part{part:02d}"
            sub["title"] = f"{item['title']} (part {part})"
            sub["pdf_start"] = start
            sub["pdf_end"] = end
            sub["pages"] = end - start + 1
            sub["logical_start"] = None
            sub["logical_end"] = None
            expanded.append(sub)
            part += 1
            start = end + 1
    return expanded


def _print_plan(
    ranges: list[dict[str, Any]],
    offset: int,
    total_pdf_pages: int | None,
) -> None:
    print(f"Resolved offset: {offset}")
    if total_pdf_pages is not None:
        print(f"Source PDF pages: {total_pdf_pages}")
    print(f"Chunks: {len(ranges)}")
    for item in ranges:
        logical = (
            f"logical {item['logical_start']}-{item['logical_end']}"
            if item["logical_start"] is not None
            else "logical n/a"
        )
        print(
            f"- {item['order']:02d} {item['id']}: {logical} -> "
            f"pdf {item['pdf_start']}-{item['pdf_end']} ({item['pages']}p)"
        )


def _write_index_csv(rows: list[dict[str, Any]], csv_path: Path) -> None:
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "order",
                "id",
                "title",
                "logical_start",
                "logical_end",
                "pdf_start",
                "pdf_end",
                "pages",
                "file",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)


def _import_pypdf():
    try:
        import pypdf  # type: ignore
        return pypdf
    except ImportError as exc:
        try:
            import PyPDF2 as pypdf  # type: ignore
            return pypdf
        except ImportError:
            raise SystemExit(
                "Missing dependency: pypdf (or PyPDF2)\n"
                "Install with: python -m pip install pypdf"
            ) from exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path("C23/splits/n3054_clause_manifest.json"),
        help="Path to chunk manifest JSON.",
    )
    parser.add_argument(
        "--source-pdf",
        type=Path,
        default=None,
        help="Override source PDF path from manifest.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("C23/splits/out"),
        help="Output directory for split PDFs.",
    )
    parser.add_argument(
        "--offset",
        type=int,
        default=None,
        help="Logical-to-PDF page offset. PDF page = logical page + offset.",
    )
    parser.add_argument(
        "--split-large",
        type=int,
        default=None,
        help="If set, split any output chunk larger than N pages into part files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print resolved ranges only; do not write files.",
    )
    parser.add_argument(
        "--check-manifest",
        action="store_true",
        help="Validate manifest schema only (does not require pypdf).",
    )

    args = parser.parse_args()
    manifest_data, chunks = _load_manifest(args.manifest)

    if args.check_manifest:
        max_logical = max(
            (c.logical_end for c in chunks if c.logical_end is not None),
            default=None,
        )
        print(f"Manifest OK: {args.manifest}")
        print(f"Chunks: {len(chunks)}")
        if max_logical is not None:
            print(f"Highest logical page in chunks: {max_logical}")
        return 0

    source_pdf_value = (
        args.source_pdf
        if args.source_pdf is not None
        else Path(str(manifest_data.get("source_pdf", "")).strip())
    )
    if not str(source_pdf_value):
        raise SystemExit("Source PDF is missing. Use --source-pdf or set source_pdf in manifest.")
    source_pdf = source_pdf_value
    if not source_pdf.exists():
        raise SystemExit(f"Source PDF not found: {source_pdf}")

    pypdf = _import_pypdf()
    reader = pypdf.PdfReader(str(source_pdf))
    total_pdf_pages = len(reader.pages)

    manifest_max_logical = manifest_data.get("max_logical_page")
    if not isinstance(manifest_max_logical, int):
        manifest_max_logical = max(
            (c.logical_end for c in chunks if c.logical_end is not None),
            default=None,
        )

    offset = _resolve_offset(
        args.offset,
        manifest_data.get("default_offset"),
        total_pdf_pages,
        manifest_max_logical,
    )
    ranges = _materialize_ranges(chunks, offset)
    ranges = _split_large_ranges(ranges, args.split_large)

    for item in ranges:
        if item["pdf_end"] > total_pdf_pages:
            raise SystemExit(
                f"Chunk '{item['id']}' exceeds source PDF pages: "
                f"{item['pdf_end']} > {total_pdf_pages}. Check --offset."
            )

    _print_plan(ranges, offset, total_pdf_pages)
    if args.dry_run:
        return 0

    args.output_dir.mkdir(parents=True, exist_ok=True)
    index_rows: list[dict[str, Any]] = []
    for seq, item in enumerate(ranges, start=1):
        out_name = f"{seq:02d}_{_sanitize_filename(item['id'])}.pdf"
        out_path = args.output_dir / out_name

        writer = pypdf.PdfWriter()
        for page_num in range(item["pdf_start"] - 1, item["pdf_end"]):
            writer.add_page(reader.pages[page_num])
        with out_path.open("wb") as f:
            writer.write(f)

        row = dict(item)
        row["file"] = str(out_path)
        index_rows.append(row)

    index_path = args.output_dir / "index.csv"
    _write_index_csv(index_rows, index_path)
    print(f"\nWrote {len(index_rows)} files to: {args.output_dir}")
    print(f"Wrote index: {index_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
