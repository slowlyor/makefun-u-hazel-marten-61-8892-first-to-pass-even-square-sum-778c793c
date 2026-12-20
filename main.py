#!/usr/bin/env python3
"""Sum of squares of the even integers on one input line.

The grader mounts a single test file in the input directory and expects
the answer in the output directory under the same stem.  Local grading
hands those directories over through MAKEFUN_INPUT_DIR and
MAKEFUN_OUTPUT_DIR instead, so both are honoured with /input and
/output as fallbacks.
"""

import os


# Byte values of the even decimal digits '0', '2', '4', '6', '8'.
_EVEN_LAST_BYTE = frozenset((48, 50, 52, 54, 56))


def solve(data):
    """Return the sum of squares of even integers in *data* (bytes)."""
    total = 0
    # Repeated values are common in some tests, so remember each even
    # token's square; the sign is part of the token, and squaring makes
    # the cached value correct for both spellings separately anyway.
    squares = {}
    for token in data.split():
        # Parity is decided by the final decimal digit alone, so odd
        # values (including huge ones) never need converting at all.
        if token[-1] in _EVEN_LAST_BYTE:
            if len(token) > 19:
                # Only long tokens are worth caching: converting a
                # short one is cheaper than hashing it into the dict,
                # which matters when half a million distinct small
                # values arrive.
                square = squares.get(token)
                if square is None:
                    value = int(token)
                    square = value * value
                    squares[token] = square
                total += square
            else:
                value = int(token)
                total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    names.sort()

    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = solve(data)
        stem = name[:-3] if name.endswith(".in") else name
        out_path = os.path.join(output_dir, stem + ".out")
        with open(out_path, "w", encoding="ascii", newline="\n") as handle:
            handle.write(str(answer))
            handle.write("\n")


if __name__ == "__main__":
    main()
