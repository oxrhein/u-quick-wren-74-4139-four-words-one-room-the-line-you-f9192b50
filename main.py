"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry — one sentence of context, then the four-word line
actually said out loud in the room — to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only.
"""

import os

ENTRY_TEXT = (
    # One sentence of context, then the line itself, quoted as spoken.
    "My boss was reading over my shoulder.\n"
    "\n"
    '"I already deleted it."\n'
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {entry_path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
