"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about how crypto
and AI compound over 2027 to /output/entry.txt (1-200 characters,
one line, plain UTF-8 text).

The call: in 2027 the first AI agent closes a seven-figure deal with
another AI agent entirely on-chain, with no human signing either side.
It commits to a concrete outcome (a $1,000,000 agent-to-agent deal),
a concrete mechanism (an on-chain settlement with no human signature),
and a year in which it can be checked.
"""

import os
import sys

PREDICTION = (
    "In 2027, the first AI agent will close a $1 million deal with "
    "another AI agent on-chain, with no human signing either side."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def validate(text):
    """The sealed gate's own rules, checked before anything is written."""
    if not isinstance(text, str):
        raise ValueError("prediction must be text")
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(
            "prediction must be %d-%d characters, got %d"
            % (GATE_MIN_CHARS, GATE_MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("prediction must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line")
    return text


def output_path():
    """The harness grades /output/entry.txt; fall back to a local folder
    only when that directory is not writable (local test runs)."""
    primary = "/output/entry.txt"
    try:
        probe = os.path.join(os.path.dirname(primary), ".write-probe")
        with open(probe, "w") as handle:
            handle.write("ok")
        os.remove(probe)
        return primary
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        local_dir = os.path.join(here, "output")
        os.makedirs(local_dir, exist_ok=True)
        return os.path.join(local_dir, "entry.txt")


def main():
    line = validate(PREDICTION)
    # The line itself is 123 characters; the trailing newline is a file
    # terminator, not part of the prediction, so the gate still sees a
    # single line well inside its 1-200 character window.
    assert len(line) == 123, "prediction drifted from its drafted wording"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
