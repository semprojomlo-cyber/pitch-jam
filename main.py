"""The Hundred-Play Pitch Jam entry for make.fun.

Running this program writes my four-line pitch for an original
game built to be replayed into /output/entry.txt.
"""

import os

TEXT = """GRAVEYARD SHIFT — you are the night guard of a museum where every exhibit wakes at midnight and must be back on its plinth by dawn.
Your only tool is a flashlight whose battery is also your health: light reveals the exhibits, darkness keeps you hidden.
Every night, the exhibits study how you played and learn to counter one of your habits, so no two shifts ever unfold the same way.
Ten minutes a night, endless escalation — the museum remembers you, and it is learning faster than you are."""


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
