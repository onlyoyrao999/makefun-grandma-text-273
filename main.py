"""Write a funny one-line text a grandma would send."""

import os

LINE = (
    "SWEETIE, MY PHONE SAYS 1% SO I PUT IT IN THE SOUP TO CHARGE — "
    "COME EAT QUICK BEFORE IT TEXTS THE NOODLES."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
