"""Wooden tabletop apple cider press with slatted oak tub, T-bar screw press, and glass cider jug."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
OAK = ("oak", "#A47647")
PRESS_STEEL = ("steel", "#2C3036")
GLASS = ("glass", "#B45309")


def build():
    parts = []
    # Steel tripod frame seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-140, -140), (140, -140), (0, 150))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 420), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("press_deck", 340, 340, 24), *STEEL), z=420))

    # Slatted oak tub barrel (hollowed)
    with s3d.facets(8):
        tub_outer = s3d.at(s3d.material(s3d.cylinder("oak_tub_outer", 260, 220), *OAK), x=-60, y=0, z=444)
        tub_cut = s3d.at(s3d.cylinder("oak_tub_cut", 220, 200), x=-60, y=0, z=464)
        parts.append(s3d.cut(tub_outer, tub_cut))

    # Steel T-bar screw press upright + threaded rod + T-handle
    parts.append(s3d.at(s3d.material(s3d.box("press_upright", 36, 36, 236), *PRESS_STEEL), x=120, y=0, z=444))
    parts.append(s3d.at(s3d.material(s3d.box("press_crossbeam", 240, 36, 36), *PRESS_STEEL), x=20, y=0, z=644))
    with s3d.facets(8):
        screw_rod = s3d.at(s3d.material(s3d.cylinder("screw_rod", 28, 200), *PRESS_STEEL), x=-60, y=0, z=484)
        t_bar = s3d.at(s3d.material(s3d.cylinder("t_bar_handle", 20, 180), *PRESS_STEEL), x=-150, y=0, z=660, ry=90)
        screw_grp = s3d.group("screw_press_group", screw_rod, t_bar)
        parts.append(s3d.joint("screw_turn", screw_grp, on=s3d.bbox(parts[4], "+Z"), kind="prismatic", axis="Z", range=(0, 80)))

    # Glass cider jug under spout
    with s3d.facets(8):
        jug = s3d.at(s3d.material(s3d.cylinder("cider_jug", 90, 140), *GLASS), x=120, y=-120, z=0)
        parts.append(jug)

    return s3d.assembly("thx_apple_cider_press_barrel", *parts)
