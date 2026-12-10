"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line to /output/entry.txt: the sentence Mom repeats
every phone call, word for word the way she says it.
"""

import os

LINE = (
    "Udah makan belum? Mama telepon cuma mau nanya itu, "
    "jangan bohong \u2014 Mama dengar perutmu bunyi dari sini."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of real text.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
