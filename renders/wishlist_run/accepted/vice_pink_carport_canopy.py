"""Vice City C12 ocean_pink carport canopy seated at z=0: pastel flamingo pink and crisp white stucco cantilevered retro carport with angled steel posts."""
import sand3d as s3d

PINK = ("painted_metal", "#F294B0")
WHITE = ("painted_metal", "#F4F4F6")
STEEL = ("brushed_steel", "#B8C0C8")
CONCRETE = ("concrete", "#D8D4CC")


def build():
    parts = []
    # Concrete pad slab (1800 x 2200 x 120)
    pad = s3d.at(s3d.material(s3d.box("carport_pad", 1800, 2200, 120), *CONCRETE), z=0)
    parts.append(pad)

    # Two angled steel posts at rear (y=+920) rising to z=2240
    for side, px in [("left", -760), ("right", 760)]:
        post = s3d.at(s3d.material(s3d.box(f"carport_post_{side}", 90, 90, 2120), *STEEL), x=px, y=920, z=120)
        parts.append(post)

    # Rear steel cross beam at z=2240..2320
    rear_beam = s3d.at(s3d.material(s3d.box("carport_rear_beam", 1640, 100, 80), *STEEL), y=920, z=2240)
    parts.append(rear_beam)

    # Sweeping cantilevered pink & white stucco canopy roof (z=2240..2400)
    roof = s3d.at(s3d.material(s3d.box("carport_canopy_roof", 1800, 2200, 160), *PINK), z=2240)
    roof_trim = s3d.at(s3d.material(s3d.box("carport_canopy_trim", 1800, 120, 160), *WHITE), y=-1040, z=2240)
    parts.extend([roof, roof_trim])

    return s3d.assembly("vice_pink_carport_canopy", *parts)
