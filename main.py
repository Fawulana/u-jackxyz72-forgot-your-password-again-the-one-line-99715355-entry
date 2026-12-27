"""Write the one-line password excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I based it on my grandma's soup recipe \u2014 she measured "
    "by vibes, so my password is basically 'salt, probably.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # A read-only /output should not turn a valid entry into a crash.
        return


if __name__ == "__main__":
    main()
