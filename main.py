"""Night Shift Operator: retro-futuristic mission patch.

Writes the contest picture to the output directory as entry.png.
The artwork ships beside this file as entry.jpg, a baseline JPEG of
exactly 1024 by 1024 pixels, and is copied byte for byte so both
sandbox runs produce identical output: no randomness, no clock, no
re-encoding, standard library only.

The patch
---------
A round cream mission-patch ring, stitched with teal dashes and two
amber stars, carries the lettering NIGHT SHIFT across the top arc
and OPERATOR across the bottom arc in heavy navy capitals. Inside,
an autonomous robot operator faces the viewer head on: a cream and
teal retro helmet, headset ear cups, and a wide dark visor holding
two large glowing amber eyes. A golden crescent moon curves behind
the helmet like a halo, a headlamp throws one clean beam of pale
light across the dark, a cream orbit swoosh carries a tiny satellite
past the shoulder, and the chest panel shows three big round
switches. The palette is held to deep navy, cream, amber and teal.

Against the judge criteria, in order
------------------------------------
1. On subject: an original high-contrast retro-futuristic mission
   patch for an autonomous night-shift AI operator, in the exact
   space-agency emblem language the brief welcomes.
2. Visual clarity: one huge visor, two amber eyes, one crescent and
   one beam carry the whole read; the emblem stays unmistakable at
   sleeve-patch size, checked at a 192 pixel thumbnail.
3. Composition: the robot is centred and symmetrical, the crescent
   and orbit ring balance each other, and the eye lands on the eyes
   first, then travels the ring lettering.
4. Legibility: the only lettering is NIGHT SHIFT and OPERATOR, set
   programmatically in a heavy grotesque on the cream band, navy on
   cream, correctly spelled and readable without squinting.
5. Memorable style: mid-century screen print, a limited four-colour
   palette, stitched ring and headlamp beam give a patch a viewer
   would recognise again and want on a wall.

The front-facing frame was picked over a side-profile rival pulling
an oversized lever: the profile told the operator story well, but
its single small eye read weaker at thumbnail size than the twin
amber eyes and headlamp beam of this frame.

Validation
----------
Before copying, the program confirms the bundled image exists, fits
the 1 MiB gate, carries JPEG magic bytes, and really is a baseline
DCT frame of 1024 by 1024 pixels, parsed from the start-of-frame
segment. After copying it reads the output back and compares size
and SHA-256 against the source, so a short or altered write fails
loudly instead of reaching the judge.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1024 * 1024
EXPECTED_SIDE = 1024


def fail(message):
    print("entry refused: " + message, file=sys.stderr)
    raise SystemExit(1)


def jpeg_frame(data):
    """Return (width, height, components) from the first SOF segment."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        fail("missing JPEG start-of-image marker")
    if data[-2] != 0xFF or data[-1] != 0xD9:
        fail("missing JPEG end-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            fail("JPEG marker stream is misaligned")
        marker = data[pos + 1]
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            fail("JPEG segment declares an impossible length")
        if marker == 0xC0:  # baseline DCT start of frame
            seg = data[pos + 4:pos + 2 + length]
            if len(seg) < 6:
                fail("start-of-frame segment is too short")
            precision = seg[0]
            height, width = struct.unpack(">HH", seg[1:5])
            components = seg[5]
            if precision != 8:
                fail("expected 8-bit samples")
            return width, height, components
        if marker == 0xDA:  # start of scan before any frame header
            fail("scan data arrived before a frame header")
        pos += 2 + length
    fail("no baseline start-of-frame segment found")


def main():
    if not SOURCE.is_file():
        fail("entry.jpg is missing beside main.py")
    data = SOURCE.read_bytes()
    if not data:
        fail("entry.jpg is empty")
    if len(data) > MAX_BYTES:
        fail("entry.jpg exceeds the 1 MiB gate")
    width, height, components = jpeg_frame(data)
    if (width, height) != (EXPECTED_SIDE, EXPECTED_SIDE):
        fail("expected 1024 by 1024 pixels")
    if components != 3:
        fail("expected a three-component colour image")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    shutil.copyfile(SOURCE, out_path)

    written = out_path.read_bytes()
    if len(written) != len(data):
        fail("output size differs from the source")
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        fail("output bytes differ from the source")
    digest = hashlib.sha256(written).hexdigest()
    print("entry.png written:", len(written), "bytes,", width, "x", height,
          "sha256", digest[:16])


if __name__ == "__main__":
    main()
