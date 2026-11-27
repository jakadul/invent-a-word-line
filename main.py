"""Submission writer for the deranalabs invented-word bounty (make.fun program/v1).

Writes one coinage line to entry.txt as UTF-8. MAKEFUN_OUTPUT_DIR decides
the destination; without it the grader default /output is used. Raises
SystemExit with a plain reason when the line breaks the length gate.
"""

from os import environ, makedirs
from os.path import join as joinpath

COINAGE_LINE = "pausegilt: the small guilt of resting while the work is unfinished."
CEILING = 140


def emit_line() -> int:
    size = len(COINAGE_LINE)
    if not COINAGE_LINE.strip():
        raise SystemExit("coinage line is blank")
    if size < 1 or size > CEILING:
        raise SystemExit(f"{size} code points outside 1..{CEILING}")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(joinpath(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(COINAGE_LINE)
    return size


emitted = emit_line()
print(f"entry.txt written, {emitted} code points")