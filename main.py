import os

FORMULA = (
    "Formula: [Name], [observed-leak] at [company] — [peer-company] "
    "cut it [result] in [timeframe]. Worth a look?"
)
EXAMPLE = (
    "Example: Maya, mobile checkout drop-off at Northwind — Loopwork "
    "cut it 18% in 6 weeks. Worth a look?"
)
ENTRY = FORMULA + "\n" + EXAMPLE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
