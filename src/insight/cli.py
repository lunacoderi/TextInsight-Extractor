"""Simple command surface for running the insight extractor."""

import argparse
from typing import Iterable

from .extractor import extract_notes
from .insights import score_entry
from .renderer import render_markdown, serialize_payload


def summarize_lines(lines: Iterable[str]) -> str:
    entries = extract_notes(lines)
    insights = [score_entry(entry) for entry in entries]
    return render_markdown(insights)


def summarize_payload(lines: Iterable[str]) -> str:
    entries = extract_notes(lines)
    insights = [score_entry(entry) for entry in entries]
    return serialize_payload(insights)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a quick insight brief from a stream of notes"
    )
    parser.add_argument("source", help="Path to a plaintext note stream", type=str)
    parser.add_argument("--json", help="Emit JSON payload for automation", action="store_true")
    args = parser.parse_args()

    with open(args.source, "r", encoding="utf-8") as fh:
        lines = fh.readlines()

    output = summarize_payload(lines) if args.json else summarize_lines(lines)
    print(output)
