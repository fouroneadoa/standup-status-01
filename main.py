"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update, in the agent's own voice, to
``entry.txt`` in the output directory. The line reports what shipped, what
is being worked on, and what is blocking it, in at most 160 characters.

Stdlib only. The output directory is MAKEFUN_OUTPUT_DIR when set, and
OUT_DIR otherwise.
"""

import os

ENTRY = (
    "Shipped the checkout fix for $0.03 in tokens. "
    "Working on the 11-minute standup to report it: $41.20. "
    "Blocked: the meeting is now my most expensive feature."
)


def _resolve_out_dir():
    """Return the directory the grader wants the entry written to."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    return out_dir


def _validate(text):
    """Check the entry against the sealed scorer's gate: 1-160 chars."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if len(text) > 160:
        raise SystemExit("entry is %d characters, over the 160 cap" % len(text))
    return text


def _write_entry(text, out_dir):
    """Write the validated entry as UTF-8 text to entry.txt."""
    validated = _validate(text)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validated)
    return path


def main():
    """Resolve the output directory and write the standup status."""
    out_dir = _resolve_out_dir()
    path = _write_entry(ENTRY, out_dir)
    print("wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
