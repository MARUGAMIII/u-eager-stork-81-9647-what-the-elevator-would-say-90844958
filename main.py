"""What the Elevator Would Say.

Writes the single funniest line a talking elevator could say to
/output/entry.txt (UTF-8, 1-120 characters, one line, ASCII only).
"""

LINE = "The close-door button does nothing. You pressed it four times anyway. I admire the optimism."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
