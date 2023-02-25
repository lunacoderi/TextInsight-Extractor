# Architecture

Text Insight Voyage is built as a small Python package under `src/insight`. It keeps the parsing layer, heuristics, and renderers separate so I can upgrade scoring logic without touching the CLI.

Key layers:
- extractor: turns free-form lines into `NoteEntry` instances
- insights: scores each entry with a crude sentiment and urgency value
- renderer: formats insight bundles into Markdown or JSON payloads, which keeps serialization portable

The `data/streams` folder is optional but useful for tossing in new note dumps for manual iteration.
