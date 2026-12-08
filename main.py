"""One-line entry for the make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours".

Writes a single predicted lowest SOL price for the next 24 hours,
plus a short reason, to /output/entry.txt.

Deterministic, standard library only, no network access.
The entry line is 118 characters, within the 1-180 gate.
"""

import os

ENTRY = "SOL bottoms at $52.40: $58.68 support broke on a -17% weekly slide, and the liquidation cascade flushes it under $55."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
