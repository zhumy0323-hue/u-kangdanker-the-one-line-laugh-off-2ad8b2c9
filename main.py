"""Entry generator for "The One-Line Laugh-Off" (make.fun).

Writes the line to /output/entry.txt. Deterministic: no input,
no randomness, no clock, no network.
"""

from pathlib import Path

ENTRY = (
    "My therapist said to name my feelings, so now the anxiety has a "
    "LinkedIn profile and keeps endorsing me for overthinking."
)  # the feeling took the advice literally and got a job out of it


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
