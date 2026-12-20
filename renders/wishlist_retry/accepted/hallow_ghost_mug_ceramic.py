"""hallow_ghost_mug_ceramic — 130x105x115 mm friendly ceramic ghost coffee mug.

Wavy-hem `ceramic` (#faf7f2) mug with sculpted oval eyes, O-mouth, and a curved
ghost-arm handle. Curved solids use s3d.facets(8); every part is grounded at z=0.
"""
import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
EYE = ("glossy_plastic", "#141414")

W, D, H = 130, 105, 115


def build():
    parts = []
    with s3d.facets(8):
        # mug body with a real cavity, hollowed before the wavy hem is cut
        body = s3d.cylinder("ghost_mug_body", 84, 100)
        body = s3d.at(body, z=0)
        body = s3d.shell(body, 10, open="+Z")
        # wavy hem: three scallop cuts bite the rim down to z=86
        for i, (x, y) in enumerate(((0, 42), (36, 21), (-36, 21))):
            cutter = s3d.at(s3d.cylinder(f"hem_scallop_{i}", 30, 20), x=x, y=y, z=86)
            body = s3d.cut(body, cutter)
        parts.append(s3d.material(body, *CERAMIC))

        # sculpted face: oval eyes and an O mouth on the -Y front
        for i, x in enumerate((-16, 16)):
            eye = s3d.at(s3d.sphere(f"ghost_eye_{i}", 12), x=x, y=-38, z=62)
            parts.append(s3d.material(eye, *EYE))
        mouth = s3d.at(s3d.sphere("ghost_mouth", 14), y=-38, z=40)
        parts.append(s3d.material(mouth, *EYE))

        # curved ghost-arm handle: three linked segments on the +X side
        segs = [
            ((40, 0, 78), (62, 0, 86)),
            ((62, 0, 86), (62, 0, 30)),
            ((62, 0, 30), (40, 0, 22)),
        ]
        for i, (a, b) in enumerate(segs):
            arm = s3d.material(s3d.wire(f"ghost_arm_{i}", [a, b], 14), *CERAMIC)
            parts.append(arm)
    return s3d.assembly("hallow_ghost_mug_ceramic", *parts)
