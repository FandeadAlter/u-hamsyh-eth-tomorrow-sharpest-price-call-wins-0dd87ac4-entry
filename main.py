"""ETH tomorrow: sharpest price call.

Market context (9 Dec 2026, ~07:55 UTC): ETH $1,440.60, day range
$1,402.65-$1,467.20, prior close $1,443.10, FOMC meeting 9 Dec and
CPI 10 Dec ahead. The call commits long: price has held the $1,402
area while sitting just under the day high, so a dovish FOMC outcome
has room to squeeze shorts through resistance. Invalidation is set
at the day low, the level that would prove that read wrong.
"""

import os

ENTRY = (
    "ETH rallies 5.2% tomorrow to $1,516 as a dovish FOMC cut triggers "
    "short-covering through $1,467.20; the call is wrong on an hourly "
    "close below $1,402.65."
)


def main() -> None:
    assert len(ENTRY) <= 240, f"entry too long: {len(ENTRY)} chars"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars, written to {path}]")


if __name__ == "__main__":
    main()
