"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about how crypto
and AI compound over 2027 to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only; deterministic.
"""

import os

PREDICTION = (
    "By December 2027, an AI agent will autonomously move over $1 billion "
    "of on-chain funds in a single day without a human signing a transaction."
)


def main() -> None:
    # Gate: the scorer requires 1 to 200 characters, not only whitespace.
    assert 1 <= len(PREDICTION) <= 200, len(PREDICTION)
    assert PREDICTION.strip(), "prediction must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(PREDICTION)


if __name__ == "__main__":
    main()
