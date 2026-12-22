"""Write the houseplant's annual performance review to entry.txt."""

import os

REVIEW = (
    "Meets expectations: kept me alive on guilt, rotated me to the light "
    "once (for a photo), and calls my brown leaves 'autumnal'; "
    "no promotion until he learns a watering can isn't décor."
)


def main() -> None:
    # Gate: one line of UTF-8 text, 1 to 200 characters, not only whitespace.
    assert REVIEW.strip(), "review must not be blank"
    assert "\n" not in REVIEW, "review must be exactly one line"
    assert REVIEW == REVIEW.strip(), "review must not pad its character count"
    assert 1 <= len(REVIEW) <= 200, f"review is {len(REVIEW)} characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")

    # Read it back so a truncated or mangled write fails here, not at grading.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == REVIEW + "\n", "entry.txt does not match the review"
    print(f"wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
