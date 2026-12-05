"""Rapid BTC Call Sprint -- entry #120.

The call: Bitcoin rebounds to $50,000 this week.

The read behind it (BTC live at build time, 5 Dec 2026 ~08:14 WIB,
Binance US): $44,548.89, -16.5% in 24h, prev close $53,363.61,
intraday low $41,500.79. That low was a capitulation wick -- price
spiked down to $41,500.79 and was bought straight back up ~7%,
which is forced selling running out of steam, not trend
continuation. With leveraged longs flushed and buyers already
reclaiming $44,000, the path of least resistance this week is a
rebound toward $50,000.
"""

import os
import sys

ENTRY = (
    "Bitcoin rebounds to $50,000 this week \u2014 the $41,500 "
    "capitulation wick flushed leveraged longs, and buyers are "
    "already reclaiming $44,000."
)

OUTPUT_PATH = "/output/entry.txt"
OUTPUT_MODE = 0o644
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(text: str) -> None:
    """Raise ValueError unless *text* is a single valid entry line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry length {len(text)} outside "
            f"{MIN_LENGTH}-{MAX_LENGTH} chars"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8


def write_entry(path: str = OUTPUT_PATH) -> bytes:
    """Validate, write the entry directly, verify, return its bytes."""
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, OUTPUT_MODE)
    # Post-write verification: read the file back and compare bytes.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError("post-write verification failed: bytes differ")
    return written


def main() -> int:
    try:
        write_entry()
    except (ValueError, OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
