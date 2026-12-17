"""Write the make.fun entry: one message that ends a heated group chat."""

import os

ENTRY = (
    "Nobody panic, but Mum's just renamed the group 'Family (for now)'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
