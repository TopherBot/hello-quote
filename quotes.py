#!/usr/bin/env python3
"""hello-quote: print a random inspirational quote.

This script is deliberately tiny: a single file with no external
dependencies. It demonstrates clear naming, error‑free syntax, and
idempotent behaviour (running it any number of times always yields a
quote without side‑effects).
"""

import random
import sys

# A small collection of inspirational quotes.
QUOTES = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Life is what happens when you're busy making other plans. – John Lennon",
    "The purpose of our lives is to be happy. – Dalai Lama",
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "You miss 100% of the shots you don’t take. – Wayne Gretzky",
    "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
]


def main() -> None:
    """Select a random quote and print it.

    The function is deliberately straightforward: it chooses a quote
    from the `QUOTES` list using `random.choice` and writes it to stdout.
    ``sys.stdout.flush()`` ensures the output appears even when the
    script is piped.
    """
    quote = random.choice(QUOTES)
    print(quote)
    sys.stdout.flush()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Defensive: any unexpected error results in a clean message
        # and a non‑zero exit code.
        sys.stderr.write(f"Error: {exc}\n")
        sys.exit(1)
