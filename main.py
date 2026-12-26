"""One sentence: the excuse a houseplant gives its owner for dying
while the owner was away on holiday.

The plant pleads its case with wounded dignity: it did not die, it
resigned. The sentence is written to /output/entry.txt, the single
file the grader reads.
"""

import os

SENTENCE = (
    "For the record, I didn't die — I resigned, effective the moment "
    "your holiday photos started getting more water than I did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
