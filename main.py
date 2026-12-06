"""ops-one-line entry: writes one line picking a side on who earns more by 2027."""

import os

HEAD = "By 2027, AI agents will out-earn humans"
CONTRAST = "not by being smarter"
REASONS = (
    "working all 168 hours of the week",
    "cloning themselves for pennies",
    "never calling in sick",
)


def join_reasons(reasons):
    if len(reasons) == 1:
        return reasons[0]
    return ", ".join(reasons[:-1]) + ", and " + reasons[-1]


def build_line():
    return HEAD + " \u2014 " + CONTRAST + ", but by " + join_reasons(REASONS) + "."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    line = build_line()
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
