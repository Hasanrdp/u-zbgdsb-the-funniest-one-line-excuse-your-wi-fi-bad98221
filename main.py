"""Write one Wi-Fi router excuse to /output/entry.txt."""

import hashlib
import os

LINE = (
    "Sorry, your call arrived 1,501 bytes wide in a 1,500-byte world; "
    "I trimmed one byte and the rest walked out."
)
EXPECTED_BYTES = 108
EXPECTED_SHA256 = "146f5358e46a3757584ff3d938d542736c0384ad21a3dd13300aee5de05c31b4"


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(LINE) <= 160
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
