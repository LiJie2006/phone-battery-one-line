"""Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You Wins" ($2)."""

import os

LINE = 'I\'m at 3% because "one last video" is the biggest lie you tell both of us.'


def main() -> None:
    """Print the entry line and write it to entry.txt when an output dir is set."""
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
