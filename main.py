"""Mom Just Learned to Text: The One-Liner.

Writes a single 1-120 character text, supposedly from a mother who
has just discovered texting, to entry.txt in the output directory.
"""

import os
from pathlib import Path

# The joke layers four mom-texting tells into one breath: shouting
# in all caps, autocorrect turning PARTY into PANTY, the secret
# landing in the family group chat with Dad in it, and signing a
# text she has already signed once. Kept at 111 characters so it
# stays comfortably inside the 120-character gate.
MOM_TEXT = (
    "DO NOT TELL DAD ABOUT HIS SURPRISE PANTY SATURDAY. THIS IS MOM. "
    "WAIT, WHY PANTY? IS DAD IN THIS GROUP? LOVE MOM"
)


def write_entry() -> Path:
    """Validate the one-liner and write it, newline-terminated."""
    if not 1 <= len(MOM_TEXT) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(MOM_TEXT)}")
    if "\n" in MOM_TEXT or "\r" in MOM_TEXT:
        raise ValueError("entry must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Exactly one trailing newline: the gate reads the line itself,
    # and a missing newline can make the last line invisible to
    # line-based readers.
    target.write_text(MOM_TEXT + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
