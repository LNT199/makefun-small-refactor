"""Write the one-line commit-message entry to /output/entry.txt."""

import os


ENTRY = "small refactor: one line changed; 214 files changed, 47 minutes of CI, and the pipeline sent me a condolence card."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
