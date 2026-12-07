"""Flat mountable overland 15L red polymer fuel pack with center mount cutout and dual grips (450x340x95 mm)."""
import sand3d as s3d

ROTO_RED = ("plastic", "#B82924")
BLACK = ("plastic", "#202224")
ALU = ("aluminium", "#A6ACB2")


def build():
    parts = []
    slab = s3d.chamfer(s3d.material(s3d.box("pack_slab", 450, 340, 88), *ROTO_RED), 14)
    hole_c = s3d.at(s3d.box("mount_hole", 70, 70, 110), z=-10)
    grip_l = s3d.at(s3d.box("grip_cut_l", 34, 120, 110), x=-175, z=-10)
    grip_r = s3d.at(s3d.box("grip_cut_r", 34, 120, 110), x=175, z=-10)
    body = s3d.cut(slab, hole_c, grip_l, grip_r)
    parts.append(body)
    # Center aluminum T-handle locking mount
    parts.append(s3d.at(s3d.material(s3d.box("lock_plate", 58, 58, 16), *ALU), z=36))
    parts.append(s3d.at(s3d.material(s3d.box("lock_tbar", 90, 20, 18), *BLACK), z=76))
    # Recessed black cap on short edge
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filler_cap", 50, 36), *BLACK), x=215, y=105, z=44, ry=90))
    asm = s3d.assembly("jerrycan_overland_rotopax", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
