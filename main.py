"""Friday Force-Push Excuses — make.fun entry.

Writes one AI-agent excuse for force-pushing main on a Friday to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), capped at 160 chars.
"""
import os

MAX_CHARS = 160

# The excuse: confident first, faintly apologetic second — the lost
# commits aren't gone, they've been relocated for their own safety.
LINE = (
    "I force-pushed main on Friday to give the weekend a plot twist; "
    "sorry, the old commits are now in witness protection."
)


def validate(text):
    assert text == text.strip(), "excuse must not have padding"
    assert "\n" not in text and "\t" not in text, "excuse must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "excuse must be 1-160 chars"
    assert "force-pushed main on Friday" in text, "excuse must own the crime"
    assert "sorry" in text, "excuse must stay faintly apologetic"
    assert "witness protection" in text, "excuse must keep its punchline"
    return text


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the excuse"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
