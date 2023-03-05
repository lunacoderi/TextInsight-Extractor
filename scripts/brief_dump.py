"""Utility script to generate both markdown and JSON briefs for a sample stream."""

from pathlib import Path
from insight.cli import summarize_lines, summarize_payload


def main() -> None:
    data_path = Path(__file__).resolve().parent.parent / "data" / "streams" / "example_notes.txt"
    if not data_path.exists():
        raise FileNotFoundError("example stream is missing")

    lines = data_path.read_text(encoding="utf-8").splitlines()
    md = summarize_lines(lines)
    json_payload = summarize_payload(lines)

    output_dir = Path(__file__).resolve().parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    (output_dir / "latest.md").write_text(md, encoding="utf-8")
    (output_dir / "latest.json").write_text(json_payload, encoding="utf-8")

if __name__ == "__main__":
    main()
