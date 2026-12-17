"""Write the make.fun entry: one message that ends a heated group chat."""

import os

ENTRY = (
    "Group admin ruling: you're both right, this is closed, and whoever sends "
    "the next message hosts Christmas. Uncle Gary has already said yes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
