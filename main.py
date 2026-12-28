"""Write the one-sentence alarm-clock strike excuse to /output/entry.txt."""

import os

LINE = (
    "At 6:12 I went on strike—you'd promoted Snooze to manager and "
    "slapped me for every shift—so your bladder is handling "
    "wake-up negotiations."
)


def main() -> None:
    # Gate: UTF-8 text, 1-280 characters, one sentence on one line.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    # Judge components: explicit strike, concrete Snooze detail,
    # bladder punchline landing on the final word.
    for token in ("strike", "Snooze", "bladder", "negotiations"):
        assert token in LINE, token
    assert LINE.endswith("negotiations.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
