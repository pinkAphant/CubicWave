"""Stepped-arch gate: corbelled semicircular arch, jambs, two hinged gate leaves.

Every course is a box on the millimetre lattice; the inner edge follows a
900 mm-radius semicircle quantised to whole mm.
"""
import sand3d as s3d

OW, RISE, COURSE, MARGIN, D = 1800, 450, 75, 50, 150
LEAF_H, LEAF_T = 1650, 60


def arch(w=OW, rise=RISE):
    r = w / 2
    part = None
    for i in range(round(rise / COURSE)):
        z0, z1 = i * COURSE, (i + 1) * COURSE
        inner = round(max(0.0, (r * r - ((z0 + z1) / 2) ** 2) ** 0.5))
        span = r + MARGIN - inner
        for sign in (-1, 1):
            course = s3d.at(s3d.box("course", span, D, COURSE),
                            x=sign * (inner + span / 2), z=LEAF_H + z0)
            part = course if part is None else s3d.join(part, course)
    return part


def leaf(w=OW / 2, h=LEAF_H, t=LEAF_T):
    part = None
    n = 4
    for i in range(n):
        plank = s3d.at(s3d.box("plank", w / n, t - 8, h),
                       x=-w / 2 + (w / n) * (i + 0.5), y=(4 if i % 2 else -4))
        part = plank if part is None else s3d.join(part, plank)
    part = s3d.join(part, s3d.at(s3d.box("band", w, 74, 100), z=h / 2 - 50))
    return s3d.at(part, z=0)  # join rebases the frame; re-seat before the joint


def build(w=OW):
    r = w / 2
    outer = r + MARGIN
    jamb_l = s3d.at(s3d.box("jamb_left", MARGIN, D, LEAF_H), x=-(r + MARGIN / 2))
    jamb_r = s3d.at(s3d.box("jamb_right", MARGIN, D, LEAF_H), x=+(r + MARGIN / 2))
    head = arch(w)
    # join() rebases a part's frame to its first member's center: place joined
    # parts by named faces (anchor), never by center arithmetic.
    leaf_l = s3d.at(leaf(), x=-w / 2, anchor="-X-Z")
    leaf_r = s3d.at(leaf(), x=+w / 2, anchor="+X-Z")
    s3d.joint("hinge_left", leaf_l, on=s3d.bbox(jamb_l, "+X-Z"), axis="Z", range=(0, 90))
    s3d.joint("hinge_right", leaf_r, on=s3d.bbox(jamb_r, "-X-Z"), axis="Z", range=(0, 90))
    return s3d.assembly("gate_arch", jamb_l, jamb_r, head, leaf_l, leaf_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/gate_arch_1900x2100.glb")
