"""Cedar spring potting bench with galvanized worktop, sliding tool drawer, and pegboard."""
import sand3d as s3d

CEDAR = ("pine", "#B87C48")
GALV = ("steel", "#B0B8C0")
TERRA = ("ceramic", "#C4643B")
SOIL = ("soil", "#4A3526")


def build():
    parts = []
    # Four cedar legs at z=0..860
    for lx in (-600, 600):
        for ly in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{lx}_{ly}", 60, 60, 860), *CEDAR), x=lx, y=ly, z=0))

    # Slatted lower shelf at z=220..260
    for sy in (-180, -60, 60, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"lower_slat_{sy}", 1140, 80, 24), *CEDAR), y=sy, z=220))

    # Galvanized worktop at z=860..900
    parts.append(s3d.at(s3d.material(s3d.box("galv_worktop", 1280, 580, 40), *GALV), z=860))

    # Sliding tool drawer on front (-Y)
    drawer_box = s3d.at(s3d.material(s3d.box("tool_drawer_box", 420, 420, 120), *CEDAR), y=-60, z=720)
    drawer_pull = s3d.at(s3d.material(s3d.box("drawer_pull", 120, 24, 30), *GALV), y=-278, z=765)
    drawer_grp = s3d.group("drawer_slide_group", drawer_box, drawer_pull)
    parts.append(s3d.joint("drawer_slide", drawer_grp, on=s3d.bbox(parts[1], "-Y-Z"), kind="prismatic", axis="-Y", range=(0, 280)))

    # Upper pegboard at z=900..1420
    parts.append(s3d.at(s3d.material(s3d.box("pegboard_back", 1280, 24, 520), *CEDAR), y=270, z=900))
    for px in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"pegboard_post_{px}", 40, 40, 520), *CEDAR), x=px, y=250, z=900))

    # Three terracotta flowerpots on worktop
    with s3d.facets(8):
        for i, px in enumerate((-380, 0, 380)):
            pot = s3d.at(s3d.material(s3d.cone(f"flowerpot_{i}", 140, 160, d2=200), *TERRA), x=px, y=40, z=900)
            soil = s3d.at(s3d.material(s3d.cylinder(f"pot_soil_{i}", 170, 20), *SOIL), x=px, y=40, z=1040)
            parts.extend([pot, soil])

    return s3d.assembly("sd_spring_garden_swing_potting_bench_spring", *parts)
