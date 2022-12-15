"""Minimal note extraction utilities."""

from dataclasses import dataclass, field
from typing import Iterable, List


@dataclass
class NoteEntry:
    short_id: str
    raw: str
    subject: str
    tags: List[str] = field(default_factory=list)


def extract_notes(lines: Iterable[str]) -> List[NoteEntry]:
    """Turn a raw stream of lines into structured note entries."""
    results: List[NoteEntry] = []
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if "|" in stripped:
            subject, body = stripped.split("|", 1)
        else:
            subject, body = stripped[:40], stripped
        entry = NoteEntry(
            short_id=f"note-{index}",
            raw=stripped,
            subject=subject.strip(),
            tags=_guess_tags(body),
        )
        results.append(entry)
    return results


def _guess_tags(body: str) -> List[str]:
    """Rudimentary tag heuristics based on keywords."""
    lowered = body.lower()
    candidates = []
    if "idea" in lowered:
        candidates.append("idea")
    if "todo" in lowered or "need" in lowered:
        candidates.append("todo")
    if "urgent" in lowered or "pressing" in lowered:
        candidates.append("urgent")
    if "research" in lowered or "learn" in lowered:
        candidates.append("research")
    if not candidates:
        candidates.append("note")
    return candidates
