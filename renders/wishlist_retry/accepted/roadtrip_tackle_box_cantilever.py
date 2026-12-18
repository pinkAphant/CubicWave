"""roadtrip_tackle_box_cantilever — 460x260x240 mm 3-tray fishing tackle box.

Seated at z=0: `plastic` (#2e6b42) base with `plastic` (#eae8e0) translucent lid,
twin front latches, and top carry handle (`s3d.facets(8)`).
"""
import sand3d as s3d

GREEN = ("plastic", "#2e6b42")
LID = ("plastic", "#eae8e0")
LATCH = ("plastic", "#d8d4c8")
STEEL = ("brushed_steel", "#a8abb0")

W, D, H = 460, 260, 240


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.box("tackle_base", W, D, 150), *GREEN), z=0)
        parts.append(base)
        lid = s3d.at(s3d.material(s3d.box("tackle_lid", W, D, 90), *LID), z=150)
        handle = s3d.at(s3d.material(s3d.box("carry_handle", 140, 24, 30), *GREEN), z=210)
        lid = s3d.join(lid, handle)
        s3d.joint("lid_hinge", lid, on=s3d.bbox(base, "+Y+Z"),
                  kind="revolute", axis="X", range=(0, 105))
        parts.append(lid)
        for i, x in enumerate((-150, 150)):
            latch = s3d.at(s3d.material(s3d.box(f"front_latch_{i}", 30, 16, 40), *LATCH),
                           x=x, y=-D // 2 - 8, z=120)
            parts.append(latch)
    return s3d.assembly("roadtrip_tackle_box_cantilever", *parts)
