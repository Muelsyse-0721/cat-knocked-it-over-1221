"""Write the cat's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I held eye contact the whole time I pushed your mug off, so it was "
    "not vandalism, it was a notified eviction: it was squatting in my "
    "4 p.m. sunbeam like it paid rent."
)

assert 1 <= len(LINE) <= 280


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
