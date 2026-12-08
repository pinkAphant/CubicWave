"""Three weathered cemetery tombstones with iron fence at z=0 (1100x280x640 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#71717A")
STEEL = ("steel", "#1E2226")
TURF = ("grass", "#3E6B35")


def build():
    parts = []
    with s3d.facets(8):
        # Turf plinth (1100 x 280 x 40)
        parts.append(s3d.at(s3d.material(s3d.box("turf_plinth", 1100, 280, 40), *TURF), z=0))

        # Left: arched headstone (x=-360, y=+30)
        parts.append(s3d.at(s3d.material(s3d.box("arched_base", 260, 90, 240), *CONCRETE), x=-360, y=30, z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("arched_crown", 260, 90), *CONCRETE), x=-360, y=75, z=280, rx=90))

        # Center: cross headstone (x=0, y=+30)
        parts.append(s3d.at(s3d.material(s3d.box("cross_stem", 110, 90, 420), *CONCRETE), x=0, y=30, z=40))
        parts.append(s3d.at(s3d.material(s3d.box("cross_arm", 300, 90, 100), *CONCRETE), x=0, y=30, z=300))

        # Right: obelisk headstone (x=+360, y=+30)
        parts.append(s3d.at(s3d.material(s3d.box("obelisk_base", 220, 90, 120), *CONCRETE), x=360, y=30, z=40))
        parts.append(s3d.at(s3d.material(s3d.wedge("obelisk_shaft", 180, 90, 340, top=60), *CONCRETE), x=360, y=30, z=160))

        # Front wrought-iron picket rail (y=-95)
        parts.append(s3d.at(s3d.material(s3d.box("rail_top", 1080, 24, 24), *STEEL), y=-95, z=260))
        parts.append(s3d.at(s3d.material(s3d.box("rail_bot", 1080, 24, 24), *STEEL), y=-95, z=80))
        for px in (-480, -240, 0, 240, 480):
            parts.append(s3d.at(s3d.material(s3d.box(f"picket_{px}", 24, 24, 300), *STEEL), x=px, y=-95, z=40))
    return s3d.assembly("hallow_tombstone_trio_fence", *parts)
