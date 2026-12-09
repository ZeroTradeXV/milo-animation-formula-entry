#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Scene-Locked: The Milo Animation Formula".

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), the deliverable the program/v1
harness reads. Python standard library only.
"""
import os
import sys

TEXT = "LOCK: one character sheet, one set, one light source, one camera — frozen before the first frame is generated. VARY: exactly one thing per shot (a gesture, a prop, an expression) — never the face, the palette, or the room. CUT: always on motion, matched to the previous shot's last frame, so Milo never teleports between scenes. Lock everything the audience recognises; move only what the story needs — that is the whole formula."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"entry.txt written: {len(TEXT)} characters")
    if "--verify" in sys.argv[1:]:
        with open(path, "rb") as f:
            written = f.read()
        if written != TEXT.encode("utf-8"):
            print(
                f"verify failed: {path} bytes do not match the embedded entry text",
                file=sys.stderr,
            )
            sys.exit(1)


if __name__ == "__main__":
    main()
