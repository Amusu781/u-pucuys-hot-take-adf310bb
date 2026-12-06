"""Hot Take - make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one unhedged sentence - a controversial but true take on AI
coding agents - to /output/entry.txt.
"""

import os
import shutil

ENTRY = (
    "AI coding agents have not replaced junior developers; they have "
    "replaced the senior's Fridays, now spent reviewing code nobody "
    "wrote and nobody understands."
)


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.islink(path) or os.path.isfile(path):
            os.remove(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
