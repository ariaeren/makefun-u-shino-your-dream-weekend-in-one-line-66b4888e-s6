# make.fun entry: u-shino-your-dream-weekend-in-one-line-66b4888e
# Writes the one-line dream weekend to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
import os

LINE = (
    "No alarm, no schedule but the tide, no pager but the kettle: "
    "gulls arguing on the roof, a cat who decides I'm his, and Monday only a rumor."
)


def main() -> None:
    # The sealed gate requires 1..280 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280 and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
