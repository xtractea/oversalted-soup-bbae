"""Rescuing an oversalted soup, in one line."""

RESCUE = [
    "drop in a peeled raw potato for ten minutes",
    "add unsalted stock plus a squeeze of lemon",
    "finish with a spoon of cream",
]


def line() -> str:
    steps = ", ".join(RESCUE[:-1]) + f", then {RESCUE[-1]}"
    return f"Save the soup: {steps} — salt backs off, flavor stays."


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line() + "\n")
