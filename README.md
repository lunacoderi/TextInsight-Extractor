# Text Insight Voyage

Text Insight Voyage is a solo tooling experiment that makes sense of scattered notes.
I sketch annotations, sentiment cues, and topic clusters from plain text so the next reading session feels like a briefing.

## Highlights
- lightweight parser that extracts sentences and metadata from raw notes and log snippets
- insight heuristics that tag sentiment, topics, and urgency without needing heavy AI APIs
- connector scripts that bundle the insights into Markdown digests and JSON payloads for other tools

## Rough workflow
1. Drop your unstructured notes into `data/streams/`
2. Run `python -m insight.extractor` to parse and score the entries
3. Review the generated `.md` brief or share the `.json` payload with the team bot

## Next steps
- expose the extractor through a CLI wrapper
- add basic integration tests so I can tweak heuristics without fear
- document how the scoring logic works for future me
