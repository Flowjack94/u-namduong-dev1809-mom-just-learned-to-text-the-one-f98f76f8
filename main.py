import os
from pathlib import Path

# One text from a mom who just learned to text: all caps, an autocorrect
# ambush, a secret sent to the family group, and the classic sign-off.
# Gate: 1-120 characters (this line is 111), one line, written
# verbatim to entry.txt with a trailing newline.

ENTRY = (
    "DO NOT TELL DAD ABOUT HIS SURPRISE PANTY SATURDAY. THIS IS MOM. "
    "WAIT, WHY PANTY? IS DAD IN THIS GROUP? LOVE MOM"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
