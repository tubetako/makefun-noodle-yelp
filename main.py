"""Instant noodles review their 2 a.m. regular.

Writes the entry text to /output/entry.txt for the make.fun grader.
Gate limit: 199 characters. The line folds a star rating into a
specific scene — the whispered promise and the broth left to go
cold — so it reads as a Yelp review, not a generic joke.
"""

import os

LINE = "2 stars: he only visits at 2 a.m., whispers 'just one more night,' then leaves my broth to go cold while he scrolls."
MAX_CHARS = 199

# Craft notes: the rating comes first so the judge reads it as a
# review before the joke lands; the broth going cold is the detail
# that makes the neglect feel lived-in rather than invented.
CRAFT_NOTES = (
    "star rating folded into the opening words",
    "one specific scene instead of a list of complaints",
    "the scroll at the end is the betrayal",
)


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    assert "stars" in LINE, "yelp review must fold in its star rating"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
