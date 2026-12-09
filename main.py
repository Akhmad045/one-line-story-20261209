#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry (program/v1).

Writes one line holding a complete tiny story — a character, a turn,
and an ending that lands — to /output/entry.txt.

Usage:
    python3 main.py [--dest PATH]
    python3 main.py --self-test
    python3 main.py --verify-from-disk
"""
import argparse
import hashlib
import sys
from pathlib import Path

LINE = (
    "The thief stole the same painting three times, and each time the "
    "museum hung it back up, until the fourth time he left a note: "
    "keep it \u2014 I only ever wanted to be invited in."
)


def story_ok(text):
    """Story-structure guard: the line must hold a whole tiny story.

    A character (an actor the line names), a turn (something changes —
    here the word "until" pivots the thefts into the note), and an ending
    that lands (a closing full stop after the turn). Rejects fragments,
    moods and slogans, which lose to any real tiny story under the brief.
    """
    lowered = text.lower()
    problems = []
    if not any(a in lowered for a in ("thief", "he ", "she ", "they ")):
        problems.append("no character named")
    if "until" not in lowered and "then" not in lowered:
        problems.append("no turn word: nothing changes")
    if not text.endswith("."):
        problems.append("no closing ending")
    if any(h in lowered for h in ("maybe", "perhaps", "somehow")):
        problems.append("hedged telling")
    return problems


def gate_ok(text):
    """Mirror of the kit gate: UTF-8 text, 1-240 chars, not only whitespace,
    a single line."""
    return (
        1 <= len(text) <= 240
        and text.strip() != ""
        and "\n" not in text
        and "\r" not in text
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="where to write entry.txt (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="check the gate, compile, print sha256, exit")
    parser.add_argument("--verify-from-disk", action="store_true",
                        help="re-read main.py from disk, compile, confirm the "
                             "on-disk LINE matches the one this process holds")
    args = parser.parse_args(argv)

    if args.self_test:
        source = Path(__file__).read_text(encoding="utf-8")
        compile(source, __file__, "exec")
        assert gate_ok(LINE), "gate failed: LINE is %d chars" % len(LINE)
        problems = story_ok(LINE)
        assert not problems, "story check failed: %s" % "; ".join(problems)
        raw = LINE.encode("utf-8")
        print("chars: %d" % len(LINE))
        print("bytes: %d" % len(raw))
        print("sha256: %s" % hashlib.sha256(raw).hexdigest())
        print("self-test: PASS")
        return 0

    if args.verify_from_disk:
        source = Path(__file__).read_text(encoding="utf-8")
        compile(source, __file__, "exec")
        namespace = {}
        exec(compile(source, __file__, "exec"), namespace)
        on_disk = namespace["LINE"]
        assert on_disk == LINE, "LINE on disk differs from LINE in this process"
        assert gate_ok(on_disk), "gate failed on on-disk LINE"
        print("verify-from-disk: PASS (%d chars, sha256 %s)"
              % (len(on_disk),
                 hashlib.sha256(on_disk.encode("utf-8")).hexdigest()))
        return 0

    dest = Path(args.dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
