"""Self-incriminating bug entry: the lonely Discard button got clicked thrice."""

import os

ENTRY = "Bug: app deleted my unsaved work after I clicked 'Discard unsaved work?' three times because the button looked lonely."
CAP = 200


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
