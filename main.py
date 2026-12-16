"""2 A.M. bank text entry: one line in the account's own voice.

Pure standard library, no network. Writes exactly one line to
/output/entry.txt (falling back to ./entry.txt outside the sandbox).
"""

import os

ENTRY = (
    "Your account here: $64.99 at 2:14 a.m. for "
    "'Tactical Crocs — Night Ops.' Balance: $3.08. "
    "They're now officially your most liquid asset."
)


def main() -> None:
    # Gate guard: 1-179 UTF-8 characters, one line, not only
    # white space, and no stray padding around the text.
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY and ENTRY.strip()
    # One clean text-message line: no double spaces, ends as a
    # sentence, and the 2 A.M. timestamp stays in the message.
    assert "  " not in ENTRY and ENTRY.endswith(".") and "2:14 a.m." in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
