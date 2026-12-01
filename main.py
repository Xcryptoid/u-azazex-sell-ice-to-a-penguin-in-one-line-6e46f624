"""Entrypoint: write the one-line ice pitch to /output/entry.txt.

Stdlib only. The pitch is a fixed text composed for this competition; the
program enforces the 1-199 character gate before writing.
"""

import os

# The sales angle, in one line: penguins offer pebbles as courtship gifts,
# so the ice is priced in the penguin's own currency, and its selling point
# is romance, not refrigeration — ice that glitters after dark, bought to
# impress a mate. The turn at the end ("you never have to correct her")
# is where the laugh lands, and the line spends its 199 characters on a
# clean setup plus that sharp turn, with no snow, cold or fish in sight.
PITCH = (
    "One pebble buys the only ice in Antarctica that glitters after dark "
    "— your mate will think you planned a romantic evening, and you never "
    "have to correct her."
)


def main():
    text = PITCH
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-199")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
