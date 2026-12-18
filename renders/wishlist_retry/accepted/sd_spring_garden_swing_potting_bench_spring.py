"""Cedar spring potting bench with sliding tool drawer and pegboard (1280x580x1420 mm)."""
import sand3d as s3d

PINE = ("pine", "#B87C48")
STEEL = ("steel", "#B0B8C0")
TERRA = ("ceramic", "#C4643B")


def build():
    parts = []
    for sx in (-610, 610):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 880), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1220, 520, 30), *PINE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1280, 580, 40), *STEEL), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("drawer_box", 420, 480, 160), *PINE), x=340, z=690))
    drawer = s3d.at(s3d.material(s3d.box("drawer_front", 440, 24, 180), *PINE), x=340, y=-252, z=680)
    parts.append(s3d.joint("drawer_slide", drawer, on=s3d.bbox(parts[-2], "-Y-Z"), kind="prismatic", axis="-Y", range=(0, 300)))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1220, 24, 500), *PINE), y=278, z=920))
    with s3d.facets(8):
        for i, px in enumerate((-420, -220, 0)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pot_{i}", 140, 160, d2=180), *TERRA), x=px, y=120, z=920))
    return s3d.assembly("sd_spring_garden_swing_potting_bench_spring", *parts)
