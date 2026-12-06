"""One-Sentence Moon Restaurant Review — entry program.

Writes one sentence reviewing the Moon as a restaurant, as if the
diner has just eaten there, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, offline, no network.
"""
import os

VERDICT = "Five stars for the view, one for the food:"
DISHES = "the cheese course was literally the floor, the waiter floated away mid-order,"
BILL = "and the bill \u2014 $4 billion in rocket fuel \u2014 still felt like a bargain for dinner with Earthrise."

MAX_CHARS = 240


def build_entry():
    return f"{VERDICT} {DISHES} {BILL}"


def validate(text):
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert 1 <= len(text) <= MAX_CHARS, f"entry {len(text)} chars outside 1-{MAX_CHARS}"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert len(text.encode("utf-8")) <= MAX_CHARS, "entry byte length exceeds gate"
    assert "\n" not in text, "entry must be a single sentence on one line"
    text.encode("utf-8")
    return True


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    validate(entry)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
