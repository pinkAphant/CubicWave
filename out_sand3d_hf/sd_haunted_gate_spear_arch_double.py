"""Haunted wrought-iron double estate gate with stone gateposts and arched crest (2200x180x2100mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#52555A")
STEEL = ("steel", "#1F2226")
BRASS = ("brass", "#B88A38")

W_TOTAL = 2200
D_TOTAL = 180
H_TOTAL = 2100


def build():
    # Twin stone gateposts (220x180x1980) with pyramidal caps (z=1980..2100)
    post_l = s3d.at(s3d.material(s3d.box("gatepost_left", 220, D_TOTAL, 1980), *CONCRETE), x=-990, z=0)
    post_r = s3d.at(s3d.material(s3d.box("gatepost_right", 220, D_TOTAL, 1980), *CONCRETE), x=990, z=0)
    cap_l = s3d.at(s3d.material(s3d.wedge("post_cap_left", 220, D_TOTAL, 120, top=40), *CONCRETE), x=-990, z=1980)
    cap_r = s3d.at(s3d.material(s3d.wedge("post_cap_right", 220, D_TOTAL, 120, top=40), *CONCRETE), x=990, z=1980)

    # Overhead arched wrought-iron crest spanning between posts
    arch_beam = s3d.at(s3d.material(s3d.box("arch_crest_beam", 1760, 44, 48), *STEEL), x=0, z=1920)
    arch_top = s3d.at(s3d.material(s3d.box("arch_crest_top", 1200, 28, 40), *STEEL), x=0, z=2020)
    arch_strut_l = s3d.at(s3d.material(s3d.box("arch_strut_left", 40, 36, 100), *STEEL), x=-580, z=1940, ry=35)
    arch_strut_r = s3d.at(s3d.material(s3d.box("arch_strut_right", 40, 36, 100), *STEEL), x=580, z=1940, ry=-35)

    # Left hinged picket leaf
    left_parts = [
        s3d.at(s3d.material(s3d.box("left_rail_bot", 780, 28, 40), *STEEL), x=-440, z=180),
        s3d.at(s3d.material(s3d.box("left_rail_top", 780, 28, 40), *STEEL), x=-440, z=1480),
        s3d.at(s3d.material(s3d.box("left_stile_out", 40, 40, 1480), *STEEL), x=-850, z=120),
        s3d.at(s3d.material(s3d.box("left_stile_in", 40, 40, 1480), *STEEL), x=-30, z=120),
        s3d.at(s3d.material(s3d.box("left_latch_plate", 32, 48, 120), *BRASS), x=-30, z=860),
    ]
    with s3d.facets(6):
        for i in range(5):
            px = -710 + i * 135
            left_parts.append(s3d.at(s3d.material(s3d.cylinder(f"left_picket_{i}", 22, 1380), *STEEL), x=px, z=220))
            left_parts.append(s3d.at(s3d.material(s3d.cone(f"left_spear_{i}", 34, 90), *STEEL), x=px, z=1600))
    left_leaf = s3d.group("gate_left_leaf", *left_parts)
    s3d.joint("gate_left_hinge", left_leaf, on=s3d.bbox(post_l, "+X-Z"), kind="revolute", axis="Z", range=(0, 95))

    # Right hinged picket leaf
    right_parts = [
        s3d.at(s3d.material(s3d.box("right_rail_bot", 780, 28, 40), *STEEL), x=440, z=180),
        s3d.at(s3d.material(s3d.box("right_rail_top", 780, 28, 40), *STEEL), x=440, z=1480),
        s3d.at(s3d.material(s3d.box("right_stile_out", 40, 40, 1480), *STEEL), x=850, z=120),
        s3d.at(s3d.material(s3d.box("right_stile_in", 40, 40, 1480), *STEEL), x=30, z=120),
        s3d.at(s3d.material(s3d.box("right_latch_plate", 32, 48, 120), *BRASS), x=30, z=860),
    ]
    with s3d.facets(6):
        for i in range(5):
            px = 170 + i * 135
            right_parts.append(s3d.at(s3d.material(s3d.cylinder(f"right_picket_{i}", 22, 1380), *STEEL), x=px, z=220))
            right_parts.append(s3d.at(s3d.material(s3d.cone(f"right_spear_{i}", 34, 90), *STEEL), x=px, z=1600))
    right_leaf = s3d.group("gate_right_leaf", *right_parts)
    s3d.joint("gate_right_hinge", right_leaf, on=s3d.bbox(post_r, "-X-Z"), kind="revolute", axis="Z", range=(-95, 0))

    return s3d.assembly(
        "sd_haunted_gate_spear_arch_double",
        post_l, post_r, cap_l, cap_r,
        arch_beam, arch_top, arch_strut_l, arch_strut_r,
        left_leaf, right_leaf,
    )
