"""Entry for The Houseplant's Complaint, One Line.

One text from a plant on day seven without water: it has started
drinking the humidity off the shower mirror, and the fern is next.
Deadpan accusation, plant-side detail, threat in the final word.
109 characters, 18 words: inside the gate and the winning length band.
"""

import os

ENTRY_TEXT = "Day seven without water. I've started drinking the humidity off your shower mirror. Tell the fern she's next."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
