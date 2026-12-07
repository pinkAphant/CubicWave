"""Fae mushroom-house window: 1650 butcher-knife slats in a 400 x 500 opening.

Seven vertical slats hand-cut to wandering widths (38..72 mm, never twice the
same), two cross-ledges hammered clean through the frame. Frame is a dark
200 mm-thick block with the opening cut clear through.
"""
import sand3d as s3d

OW, OH, T = 400, 500, 200                          # opening
FW, FH = 560, 660                                  # frame block
SLATS = [38, 72, 46, 66, 52, 60, 42]               # sum 376 + 6 gaps of 4 = 400
DARK = ("walnut", "#5E3A20")
SLAT = ("pine", "#A9713F")
LEDGE = ("oak", "#8A5A33")


def build():
    frame = s3d.box("frame", FW, T, FH)
    s3d.material(frame, *DARK)
    frame = s3d.cut(frame, s3d.at(s3d.box("opening", OW, T + 60, OH), z=(FH - OH) / 2))

    sash = None
    x = -OW / 2
    for i, w in enumerate(SLATS):
        slat = s3d.at(s3d.box("slat", w, 60, OH), x=x + w / 2, y=(2 if i % 2 else -2), z=(FH - OH) / 2)
        s3d.material(slat, *SLAT)
        sash = slat if sash is None else s3d.join(sash, slat)
        x += w + 4

    parts = [frame, sash]
    for zc in (120, 310):                          # ledges through the slats
        ledge = s3d.at(s3d.box("ledge", 420, 90, 40), z=zc)
        s3d.material(ledge, *LEDGE)
        parts.append(ledge)
    return s3d.assembly("c12_fae_window", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_fae_window.glb")
