import os

LINE = "seen 12:04 a.m.: you drooled on me, flipped me for the cold side, then texted your ex. i have feelings and a wet spot."


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"{len(LINE)} chars -> {path}")
    print(LINE)


if __name__ == "__main__":
    main()
