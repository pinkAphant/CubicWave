"""Stylized low-poly circus tent aerialist trapeze rigging frame."""
import sand3d as s3d

STEEL = ("steel", "#C8CFD6")
OAK = ("oak", "#9C6C3C")
BRASS = ("brass", "#D8A84E")
ROPE = ("fabric", "#E8E2D0")


def build():
    parts = []
    # Twin A-frame steel gantry legs (2600 x 2200 x 3400)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"gantry_foot_{sx}", 120, 2200, 80), *STEEL), x=sx * 1240, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"gantry_post_{sx}", 90, 90, 3320), *STEEL), x=sx * 1240, z=80))
        parts.append(s3d.at(s3d.material(s3d.box(f"gantry_brace_{sx}", 70, 70, 1400), *STEEL), x=sx * 1240, y=420, z=80, rx=-28))
        parts.append(s3d.at(s3d.material(s3d.box(f"guy_anchor_{sx}", 160, 160, 60), *BRASS), x=sx * 1240, y=-1020, z=0))

    # Top crossbeam
    parts.append(s3d.at(s3d.material(s3d.box("crossbeam", 2600, 110, 110), *STEEL), z=3290))

    # Suspended oak trapeze bar + twin ropes
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("trapeze_bar", 44, 960), *OAK), z=1180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trapeze_rope_l", 20, 2120), *ROPE), x=-360, z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trapeze_rope_r", 20, 2120), *ROPE), x=360, z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("safety_hook_l", 36, 90), *BRASS), x=-860, z=3200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("safety_hook_r", 36, 90), *BRASS), x=860, z=3200))

    return s3d.assembly("ev_circus_tent_rig_trapeze_rigging_frame", *parts)
