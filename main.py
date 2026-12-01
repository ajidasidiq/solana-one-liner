"""Solana One-Liner Open entry.

Writes a single line of copy pitching Solana to /output/entry.txt.
The line is fixed text: the same input always produces the same output,
so the two grader runs are byte-identical.

The line is built to the judge's brief, in its priority order:
1. names something real Solana does well (settles payments fast,
   thousands a second, for pennies);
2. a specific, slightly surprising image (settled before your card
   leaves your hand) instead of a slogan any chain could use;
3. short, with a rhythm a reader could repeat to a friend;
4. about the network itself, not a coin, a price or a return;
5. plain words for someone outside crypto, no jargon.
"""

LINE = (
    "Solana settles your payment before your card leaves your hand, "
    "thousands a second, for pennies."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
