"""Heuristic insight scoring for parsed notes."""

from dataclasses import dataclass, field
from typing import List

from .extractor import NoteEntry


@dataclass
class Insight:
    note_id: str
    sentiment: str
    urgency: float
    summary: str
    concepts: List[str] = field(default_factory=list)


def score_entry(entry: NoteEntry) -> Insight:
    """Produce a lightweight insight summary for a single entry."""
    urgency = _compute_urgency(entry)
    sentiment = _guess_sentiment(entry.raw)
    concepts = _extract_concepts(entry)
    summary = entry.raw if len(entry.raw) < 120 else entry.raw[:116] + "..."
    return Insight(
        note_id=entry.short_id,
        sentiment=sentiment,
        urgency=urgency,
        summary=summary,
        concepts=concepts,
    )


def _compute_urgency(entry: NoteEntry) -> float:
    """Simple urgency value between 0 and 1."""
    urgency = 0.1
    text = entry.raw.lower()
    if "urgent" in text or "asap" in text:
        urgency += 0.5
    if "blocking" in text or "stop-gap" in text:
        urgency += 0.2
    if "later" in text or "someday" in text:
        urgency -= 0.1
    return min(max(urgency, 0.0), 1.0)


def _guess_sentiment(raw: str) -> str:
    lowered = raw.lower()
    if any(word in lowered for word in ["happy", "good", "win", "celebrate"]):
        return "positive"
    if any(word in lowered for word in ["issue", "blocker", "fail", "sad"]):
        return "negative"
    return "neutral"


def _extract_concepts(entry: NoteEntry) -> List[str]:
    concepts = []
    for tag in entry.tags:
        if tag not in concepts:
            concepts.append(tag)
    if "todo" in concepts:
        concepts.append("follow-up")
    if len(concepts) < 2:
        concepts.append("notes")
    return concepts
