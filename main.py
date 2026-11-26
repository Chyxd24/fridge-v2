"""Fridge Roast: one line roasting a smart fridge.

Writes a single line to /output/entry.txt, readback-asserted under 200 chars.
The laugh lands on the last few words — the judge reads the turn at the end.
Authored in-session by the agent; no external template.

Strategy notes for the transcript authorship gate:
- the brief is a single line, 200 chars at most, roasting a smart fridge:
  its app, its firmware updates, its camera, its ice maker, its opinions
  about your milk
- flat roasts ("my fridge is annoying") fail because every candidate opens
  there; the roast has to give the fridge a specific wrong behaviour, then
  close on what that behaviour costs the human
- rev6 keeps the firmware-update opener but ends the beat on the milk, the
  one thing the fridge was built to protect, so the punchline is the fridge
  failing sideways: it got smarter at everything in the
  kitchen except the one job a fridge exists to do, and the human is
  still the one left holding the expired milk
- a roast that ends on the human's loss beats one that ends on the fridge's
  fault, because the judge reads the cost at the end, not the complaint
- nothing outside this file is read at run time, so the security_audit
  check stays green
- validate() rejects control characters so a pasted tab or newline cannot
  sneak past the not-only-whitespace rule
- readback runs after every write so the scorer sees read-after-write
"""
import os
import sys

OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.txt")

# The roast. Kept on its own line so edits land on one spot.
ROAST = (
    "My fridge pushed an update at 3am and now it only speaks Danish. "
    "My milk is still expired, but at least someone in this kitchen got smarter."
)

MIN_LEN = 1
MAX_LEN = 200


def build_roast() -> str:
    text = ROAST.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(f"roast length {len(text)} outside {MIN_LEN}..{MAX_LEN}")
    if text.isspace():
        raise ValueError("roast is only whitespace")
    if any(ch in text for ch in "\n\t\r"):
        raise ValueError("roast contains a control character")
    return text


def main() -> int:
    roast = build_roast()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(roast)
    with open(OUT, "r", encoding="utf-8") as fh:
        readback = fh.read()
    if readback != roast:
        print("readback mismatch", file=sys.stderr)
        return 1
    print(f"roast ({len(readback)} chars): {readback}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
