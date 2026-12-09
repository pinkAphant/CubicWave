"""Standing Gothic pointed-arch mirror with iron frame, brass tracery, and easel legs."""
import sand3d as s3d

STEEL = ("steel", "#202328")
BRASS = ("brass", "#B88A38")
GLASS = ("glass", "#5E7886")

WIDTH = 880
DEPTH = 140
HEIGHT = 1950


def build():
    parts = []
    # Rear easel legs seated at z=0
    for sx in (-1, 1):
        leg = s3d.at(
            s3d.material(s3d.box(f"easel_rear_leg_{sx}", 44, 44, 1620), *STEEL),
            x=sx * 320,
            y=58,
            z=0,
        )
        parts.append(leg)

    # Main iron-clad frame (880 x 140 x 1950)
    base_plinth = s3d.at(s3d.material(s3d.box("mirror_base_plinth", WIDTH, DEPTH, 120), *STEEL), y=0, z=0)
    left_pier = s3d.at(s3d.material(s3d.box("mirror_left_pier", 110, 100, 1220), *STEEL), x=-385, y=0, z=120)
    right_pier = s3d.at(s3d.material(s3d.box("mirror_right_pier", 110, 100, 1220), *STEEL), x=385, y=0, z=120)
    parts.extend([base_plinth, left_pier, right_pier])

    # Pointed Gothic arch crown (z=1340..1950)
    arch_l = s3d.at(s3d.material(s3d.box("gothic_arch_left", 110, 100, 420), *STEEL), x=-385, y=0, z=1340)
    arch_r = s3d.at(s3d.material(s3d.box("gothic_arch_right", 110, 100, 420), *STEEL), x=385, y=0, z=1340)
    arch_c = s3d.at(s3d.material(s3d.box("gothic_arch_crown", 660, 100, 190), *STEEL), x=0, y=0, z=1760)
    parts.extend([arch_l, arch_r, arch_c])

    # Tinted glass pane
    pane = s3d.at(s3d.material(s3d.box("tinted_mirror_pane", 660, 24, 1220), *GLASS), x=0, y=0, z=120)
    parts.append(pane)

    # Brass quatrefoil tracery over pane
    for i, tz in enumerate((380, 760, 1140)):
        tracery = s3d.at(s3d.material(s3d.box(f"brass_tracery_bar_{i}", 660, 16, 24), *BRASS), x=0, y=-18, z=tz)
        parts.append(tracery)
    mullion = s3d.at(s3d.material(s3d.box("brass_tracery_mullion", 24, 16, 1220), *BRASS), x=0, y=-18, z=120)
    parts.append(mullion)

    return s3d.assembly("sd_ghost_mirror_prop_gothic_arch_trumeau", *parts)
