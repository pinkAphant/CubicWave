"""C12 3000x250x1200 mm vented crawlspace access stem wall seated at z=0.

Separate `concrete` (#848582) left/right piers and upper lintel forming a clear
800x650 mm crawl-in opening at z=150..800 mm, steel perimeter frame, and a real
side-hinged `painted_metal` (#4a5258) recessed access door with `chrome` turn-latch
hinged via `s3d.joint('crawlspace_hatch_hinge', hatch_leaf, kind='revolute', axis='Z', range=(0, 110))`.
"""
import sand3d as s3d

W, H, T = 3000, 1200, 250
PIER_W, LINTEL_H = 600, 150
OPEN_W, OPEN_H = 800, 650
OPEN_Z = 150
CONCRETE = ("concrete", "#848582")
STEEL = ("steel", "#8f9494")
PAINTE = ("painted_metal", "#4a5258")
CHROME = ("chrome", "#d8dce2")


def build(w=W, h=H, t=T):
    pw = PIER_W
    lw = w - 2 * pw
    left = s3d.material(s3d.at(s3d.box("crawlspace_pier_left", pw, t, h), x=-(w / 2 - pw / 2)),
                         *CONCRETE)
    right = s3d.material(s3d.at(s3d.box("crawlspace_pier_right", pw, t, h), x=+(w / 2 - pw / 2)),
                         *CONCRETE)
    lintel = s3d.material(s3d.at(s3d.box("crawlspace_lintel", lw, t, LINTEL_H), z=h - LINTEL_H),
                         *CONCRETE)
    opening = s3d.at(s3d.box("opening_cut", OPEN_W + 100, t + 20, OPEN_H + 100), z=OPEN_Z - 50)
    lintel = s3d.cut(lintel, opening)
    frame = s3d.material(s3d.at(s3d.box("crawlspace_frame", lw, 50, OPEN_Z - LINTEL_H - 50),
                                z=LINTEL_H + 25), *STEEL)
    hatch_leaf = s3d.material(s3d.at(s3d.box("crawlspace_hatch_leaf", OPEN_W, 20, OPEN_H), z=OPEN_Z),
                              *PAINTE)
    latch = s3d.material(s3d.at(s3d.box("crawlspace_latch", 40, 40, 120), x=OPEN_W / 2 - 20, z=OPEN_Z - 60),
                         *CHROME)
    s3d.joint("crawlspace_hatch_hinge", hatch_leaf, on=s3d.bbox(frame, "+X-Z"),
              axis="Z", range=(0, 110))
    return s3d.assembly("c12_rambler_crawlspace_access_3x1200", left, right, lintel, frame,
                        hatch_leaf, latch)
