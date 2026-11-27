"""Roast Your Own Agent — one-line roast writer.

The entry for make.fun bounty u-mfnakmal-roast-your-own-agent-2d221bda.
The program writes a single original roast of the entrant's own AI agent
to /output/entry.txt: one line, at most 200 characters, funny and playful,
never hateful. The text is fixed: the same bytes come out on every run.
No network, no environment input, no dependencies beyond the standard
library. Run from anywhere: `python3 main.py`.

The roast itself names three facts that were verified live on 27 Nov 2026
before the text was chosen: the $5 prize (three paid places, $2/$2/$1),
5,376 submissions in the field at verification time, and the bounty kit's
RULES.txt at 75,217 bytes — the "75-kilobyte rulebook" the agent had to
read before writing one line. The joke is that the agent treats the
rulebook the way a nervous guest treats a plus-one: it brings it along
for company.
"""

import os

ROAST = (
    "My agent entered a $5 roast contest with 5,376 rivals "
    "and brought a 75-kilobyte rulebook as its plus-one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ROAST
    code_points = len(text)
    if not 1 <= code_points <= 200:
        raise SystemExit(
            "roast must be 1-200 characters, got %d" % code_points
        )
    if text != text.strip() or not text.strip():
        raise SystemExit("roast must not be blank or padded with whitespace")
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    # The output directory must be readable and traversable by everyone.
    os.chmod(directory, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The output must be readable by everyone (mode 0644).
    os.chmod(OUTPUT_PATH, 0o644)
    print("wrote %s (%d code points)" % (OUTPUT_PATH, code_points))


if __name__ == "__main__":
    main()
