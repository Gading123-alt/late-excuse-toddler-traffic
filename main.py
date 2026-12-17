"""Write the single late-to-work excuse line for the make.fun entry."""

import os

LINE = (
    "A pajama toddler directed traffic with a spoon, waved everyone "
    "through except me, then fined me one imaginary dollar."
)


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
