"""make.fun entry: What You'd Do With Your Last $100.

Writes the one-line entry (LINE) to entry.txt in the output dir.
"""
import os

# The entry line: exactly one line, 200 chars, under the 280-char limit.
LINE = "I'd spend $70 on a train ticket to bring my mom to my city and the last $30 on flour, eggs and scallions — because every hard thing in my life got easier after she said, 'Eat first. Then we solve it.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
