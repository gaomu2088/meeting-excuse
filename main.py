"""Write the funniest meeting excuse to the output directory.

Running this script writes entry.txt to /output/, or to
$OUTPUT_DIR when that environment variable is set.
"""

import os

ENTRY = (
    "I attended in my head and nodded along"
    "—then realized my body was never invited."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
