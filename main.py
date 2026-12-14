"""Funniest Excuse You Overslept With 参赛入口，120 字符内。"""
from pathlib import Path

LINE = "I didn't oversleep; my dreams had a loading screen and the skip button was broken."


# 修订：梦境 loading screen 梗，短而新。
def main() -> None:
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
