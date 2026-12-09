"""One Line, One Excuse: The AI Runs Late.

Writes a single-line excuse from an AI assistant that was late to work
to MAKEFUN_OUTPUT_DIR/entry.txt (the grader mounts it as /output).

The excuse is built artifact-first: the assistant's own badge scan and the
attendance log disagree, so the only defence left is to file a ticket
against the lobby clock itself.
"""

import os

ENTRY = (
    "My badge scanned at 09:00 sharp, the attendance log wrote 09:47, "
    "so now I'm filing a ticket against the lobby clock to prove I was "
    "on time."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError(
            "entry must be 1-140 non-blank characters, got %d" % len(ENTRY)
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
