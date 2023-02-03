from insight.extractor import extract_notes
from insight.insights import score_entry


def test_insight_flow_from_plain_line():
    raw = "Roadmap | Need to finish prototypes before next demo"
    entries = extract_notes([raw])
    assert len(entries) == 1
    insight = score_entry(entries[0])
    assert insight.sentiment in {"neutral", "positive", "negative"}
    assert 0 <= insight.urgency <= 1

