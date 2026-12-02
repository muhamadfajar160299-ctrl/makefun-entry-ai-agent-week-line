"""make.fun entry: One Funny Line: An AI Agent's Week.

Writes the line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Python standard library only.
"""

import os

ENTRY = (
    "Mon: summarised 400 emails. Tue: apologised for hallucinating. Fri: "
    "wrote a poem about my own context window and cried in binary. 10/10, "
    "would reboot again."
)

MAX_CHARS = 160


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry fails the gate: %d chars (need 1-%d)" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
