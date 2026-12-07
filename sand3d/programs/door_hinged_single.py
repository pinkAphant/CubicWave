"""Hinged single door: frame parts + one leaf, joint read on the hinge panel.

The hinge is named, not computed: the leaf swings on panel_left's inner face
(+X), bottom edge (-Z), 0-90 degrees, quarter turns only in use.
"""
import sand3d as s3d

OW, OH, LEAF_T = 900, 2100, 60


def leaf(w=OW, h=OH, t=LEAF_T):
    """Planks with alternating depth, two iron bands, one handle; one named part."""
    part = None
    n, pw = 5, w / 5
    for i in range(n):
        plank = s3d.at(s3d.box("plank", pw, t - 8, h), x=-w / 2 + pw * (i + 0.5),
                       y=(4 if i % 2 else -4))
        part = plank if part is None else s3d.join(part, plank)
    for zc in (400, 1500):
        band = s3d.at(s3d.box("band", w, 74, 100), z=zc)
        part = s3d.join(part, band)
    handle = s3d.at(s3d.box("handle", 40, 68, 40), x=w / 2 - 150, z=1030)
    part = s3d.join(part, handle)
    return s3d.at(part, z=0)  # join rebases the frame; re-seat before the joint


def build(w=3000, h=3000, t=200):
    side = (w - OW) / 2
    left = s3d.at(s3d.box("panel_left", side, t, h), x=-(w / 2 - side / 2))
    right = s3d.at(s3d.box("panel_right", side, t, h), x=+(w / 2 - side / 2))
    lintel = s3d.at(s3d.box("lintel", OW, t, h - OH), z=OH)  # at(z=) sets the BASE
    door = leaf()
    s3d.joint("leaf_hinge", door, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 90))
    return s3d.assembly("door_hinged_single", left, lintel, right, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/door_hinged_single_900x2100.glb")
