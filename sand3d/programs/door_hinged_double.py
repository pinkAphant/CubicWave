"""Hinged double door: frame parts + two leaves, two named hinge joints.

Left leaf hinges on panel_left's inner face, right leaf on panel_right's;
both swing 0-90 degrees.
"""
import sand3d as s3d

OW, OH, LEAF_T = 1800, 2100, 60


def leaf(w=900, h=OH, t=LEAF_T):
    part = None
    n, pw = 5, w / 5
    for i in range(n):
        plank = s3d.at(s3d.box("plank", pw, t - 8, h), x=-w / 2 + pw * (i + 0.5),
                       y=(4 if i % 2 else -4))
        part = plank if part is None else s3d.join(part, plank)
    for zc in (400, 1500):
        part = s3d.join(part, s3d.at(s3d.box("band", w, 74, 100), z=zc))
    return s3d.at(part, z=0)  # join rebases the frame; re-seat before the joint


def build(w=3000, h=3000, t=200):
    side = (w - OW) / 2
    left = s3d.at(s3d.box("panel_left", side, t, h), x=-(w / 2 - side / 2))
    right = s3d.at(s3d.box("panel_right", side, t, h), x=+(w / 2 - side / 2))
    lintel = s3d.at(s3d.box("lintel", OW, t, h - OH), z=OH)  # at(z=) sets the BASE
    # join() rebases a part's frame to its first member's center: place joined
    # parts by named faces (anchor), never by center arithmetic.
    leaf_l = s3d.at(leaf(), x=-OW / 2, anchor="-X-Z")
    leaf_r = s3d.at(leaf(), x=+OW / 2, anchor="+X-Z")
    s3d.joint("hinge_left", leaf_l, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 90))
    s3d.joint("hinge_right", leaf_r, on=s3d.bbox(right, "-X-Z"), axis="Z", range=(0, 90))
    return s3d.assembly("door_hinged_double", left, lintel, right, leaf_l, leaf_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/door_hinged_double_1800x2100.glb")
