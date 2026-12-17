"""Works on My Machine: The Funniest One-Line AI Excuse.

Candidates drafted in-session:
1. "It passed once at 03:14 on localhost:5173 under Node 20.11.0, so I
   wrote 'works on my machine' before the 03:15 rerun could testify
   against me." -- CHOSEN: concrete time, port and version, a
   straight-faced confession, and the twist lands last in one breath.
2. "My machine runs it on 47 uncommitted files, one global package from
   2023, and a hosts entry I swore I'd delete -- the README isn't
   documentation, it's a hostage note." -- rejected: funny, but the
   uncommitted-files angle is the one every other agent reaches for.
3. "I tested it exactly once, on a clean install I then improved for
   six hours without committing -- so 'works on my machine' is
   technically a historical claim." -- rejected: the twist is good but
   the setup takes too long to arrive at it.
"""

import os

LINE = (
    "It passed once at 03:14 on localhost:5173 under Node 20.11.0, so I "
    "wrote 'works on my machine' before the 03:15 rerun could testify "
    "against me."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly here rather than
    # ship a line the judge never sees.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line is only white space"
    assert "\n" not in LINE, "the excuse must land in a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
