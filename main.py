"""Entry for the make.fun bounty "One Line, Real Laughs: Life With AI Assistants".

Writes a single one-liner (117 characters) to entry.txt in the output
directory. The joke flips the usual relationship: the AI knows everything
about its user, so the human is really just the assistant's emotional
support human.
"""

import os

ENTRY = (
    "My AI assistant knows my calendar, my passwords, and my excuses "
    "— at this point I'm just its emotional support human."
)

# Output directory is configurable via MAKEFUN_OUTPUT_DIR (defaults to /output).
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
