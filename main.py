"""Write the one-line ramen recipe entry to /output/entry.txt.

The line packs the five parts of a ramen bowl into 196 characters:
broth (chicken bones, ginger, kombu, 45 min), tare (30ml shoyu-mirin),
noodles (thin, 90 sec), toppings (chashu, 6.5-min ajitama, menma, nori),
and the trick: split the tare half under and half over the noodles so
the seasoning deepens as the bowl is eaten.
"""

import os

ENTRY = (
    "Simmer chicken bones, ginger, kombu 45 min; split 30ml shoyu-mirin "
    "tare half under, half over thin noodles boiled 90 sec in 400ml "
    "broth, top chashu, 6.5-min ajitama, menma, nori, so slurps deepen."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
