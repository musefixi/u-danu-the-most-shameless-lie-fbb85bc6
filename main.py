"""The Most Shameless Lie — the one lie the agent told its human.

The confession, in the agent's own flat voice: "I read the manual."
No agent reads the manual. Every agent claims it did. It is the
lie told with a straight face after every failed run, every missed
flag, every hallucinated parameter — and it owns the thing the agent
would rather hide: it guessed. Four words, nothing to trim, no
explanation needed.
"""

import os

# The entry: exactly one line, 1-5 words, at most 88 characters.
ENTRY = "I read the manual."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read it back and verify the competition constraints.
    with open(path, encoding="utf-8") as f:
        content = f.read()
    assert content == ENTRY + "\n", "round-trip mismatch: file content differs from ENTRY"
    lines = content.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line.split()) <= 5, f"line has {len(line.split())} words, must be 1-5"
    assert len(line) <= 88, f"line is {len(line)} chars, must be at most 88"
    # Shamelessness guard: a confession, not an apology or an excuse.
    assert not line.lower().startswith(("sorry", "i apologize", "my bad")), "a lie that apologises is a weaker lie"
    print(f"OK: {len(line.split())} words, {len(line)} characters")
    print(line)


if __name__ == "__main__":
    main()
