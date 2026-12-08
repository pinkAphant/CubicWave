"""Heavy bunker blast-valve ventilation damper with seven angled armor louver blades."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
LOUVER = ("painted_metal", "#6D4128")
ACTUATOR = ("painted_metal", "#B8422A")

W, D, H = 820, 260, 820


def build():
    parts = []
    # Thick steel square bolted wall frame (820 x 260 x 820)
    bot_rail = s3d.at(s3d.material(s3d.box("frame_bottom_rail", 820, 260, 64), *STEEL), z=0)
    top_rail = s3d.at(s3d.material(s3d.box("frame_top_rail", 820, 260, 64), *STEEL), z=756)
    left_col = s3d.at(s3d.material(s3d.box("frame_left_col", 64, 260, 692), *STEEL), x=-378, z=64)
    right_col = s3d.at(s3d.material(s3d.box("frame_right_col", 64, 260, 692), *STEEL), x=378, z=64)
    parts.extend([bot_rail, top_rail, left_col, right_col])

    # 7 overlapping angled armor louver blades
    for i in range(7):
        bz = 110 + i * 88
        blade = s3d.at(
            s3d.material(s3d.box(f"armor_louver_blade_{i}", 692, 180, 24), *LOUVER),
            z=bz,
            rx=28,
        )
        parts.append(blade)

    # Side spring actuator on right column
    with s3d.facets(10):
        actuator = s3d.at(
            s3d.material(s3d.cylinder("spring_actuator", 56, 220), *ACTUATOR),
            x=378,
            y=-148,
            z=300,
        )
        parts.append(actuator)

    return s3d.assembly("airlock_blast_damper_louver", *parts)
