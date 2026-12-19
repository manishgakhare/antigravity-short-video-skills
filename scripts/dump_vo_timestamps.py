"""
Convert a word-level alignment JSON file into timestamped sentence beats.

Usage:
    python scripts/dump_vo_timestamps.py path/to/word_alignment.json

Expected input format (list of word objects):
    [{"word": "Hello", "start": 0.0, "end": 0.24}, ...]
"""

import json
import sys
from pathlib import Path


def dump_beats(alignment_path: Path, max_words_per_line: int = 14) -> None:
    words = json.loads(alignment_path.read_text(encoding="utf-8"))
    if isinstance(words, dict):
        words = words.get("words", [])

    buf = []
    start_time = None
    for w in words:
        if start_time is None:
            start_time = float(w.get("start", 0.0))
        token = str(w.get("word", w.get("text", ""))).strip()
        if not token:
            continue
        buf.append(token)
        if token.endswith((".", "?", "!", "।")) or len(buf) >= max_words_per_line:
            end_time = float(w.get("end", start_time))
            print(f"[{start_time:6.2f} -> {end_time:6.2f}] {' '.join(buf)}")
            buf = []
            start_time = None

    if buf and words:
        end_time = float(words[-1].get("end", start_time or 0.0))
        print(f"[{start_time:6.2f} -> {end_time:6.2f}] {' '.join(buf)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scripts/dump_vo_timestamps.py <word_alignment.json>")
        sys.exit(1)
    dump_beats(Path(sys.argv[1]))
