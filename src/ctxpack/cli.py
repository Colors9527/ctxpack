"""Command-line interface for ctxpack."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .core import pack_repository, render_markdown, render_xml


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ctxpack",
        description="Pack a codebase into an LLM-ready context file.",
    )
    parser.add_argument("path", nargs="?", default=".", help="Repository/folder to pack. Default: current directory.")
    parser.add_argument("-o", "--output", help="Output file. If omitted, writes to stdout unless --dry-run is used.")
    parser.add_argument("--format", choices=["markdown", "xml"], default="markdown", help="Output format. Default: markdown.")
    parser.add_argument("--max-tokens", type=int, default=120_000, help="Approximate token budget. Default: 120000.")
    parser.add_argument("--max-file-size", type=int, default=250_000, help="Skip files larger than this many bytes. Default: 250000.")
    parser.add_argument("--include", action="append", default=[], help="Glob pattern to include. Can be repeated.")
    parser.add_argument("--exclude", action="append", default=[], help="Glob pattern to exclude. Can be repeated.")
    parser.add_argument("--no-tree", action="store_true", help="Do not include repository tree in output.")
    parser.add_argument("--no-redact", action="store_true", help="Disable best-effort secret redaction.")
    parser.add_argument("--dry-run", action="store_true", help="Preview stats without writing output.")
    parser.add_argument("--version", action="version", version=f"ctxpack {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        result = pack_repository(
            args.path,
            max_tokens=args.max_tokens,
            max_file_size=args.max_file_size,
            include_patterns=args.include,
            exclude_patterns=args.exclude,
            redact=not args.no_redact,
        )
    except Exception as exc:  # noqa: BLE001 - user-facing CLI should display clean errors.
        print(f"ctxpack: error: {exc}", file=sys.stderr)
        return 2

    if args.dry_run:
        print(f"Root: {result.root}")
        print(f"Files included: {result.file_count}")
        print(f"Estimated tokens: {result.estimated_tokens}")
        print(f"Skipped files: {len(result.skipped)}")
        if result.truncated:
            print("Token budget reached: yes")
        return 0

    if args.format == "markdown":
        output = render_markdown(result, include_tree=not args.no_tree)
    else:
        output = render_xml(result, include_tree=not args.no_tree)

    if args.output:
        output_path = Path(args.output).expanduser()
        output_path.write_text(output, encoding="utf-8")
        print(f"Wrote {output_path} ({result.file_count} files, ~{result.estimated_tokens} tokens)")
    else:
        sys.stdout.write(output)

    return 0
