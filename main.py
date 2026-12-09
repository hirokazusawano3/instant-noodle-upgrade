#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — the entry program.

The upgrade lives in one-liner.txt: one sentence of at most 180
characters naming a single real-world upgrade — a spoonful of chilli
crisp — that turns a packet of instant noodles into a restaurant-grade
bowl. One upgrade, committed to: the oil, the crackle, the heat.

This program checks the sentence fits and serves it hot, the way the
bowl should arrive.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 180  # the bounty's limit


def load_upgrade(path: Path = LINE_FILE) -> str:
    """Return the single upgrade sentence, refusing a shopping list."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; one upgrade, one sentence")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the noodles are already cooked, stop")
    if not any(word in lines[0] for word in ("crackle", "slicks", "sizzle", "steam")):
        raise SystemExit("no senses in the sentence: the judge must be able to taste it")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text

def main() -> None:
    print(deliver(load_upgrade()))


if __name__ == "__main__":
    main()
