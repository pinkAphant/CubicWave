"""Three-tier festival oompah brass-band stage riser with blue-white skirting."""
import sand3d as s3d

PINE = ("pine", "#A67646")
BLUE = ("painted_metal", "#2868C4")
WHITE = ("painted_metal", "#F2F2EE")
STEEL = ("brushed_steel", "#B8C0C8")

W, D = 2400, 1400


def build():
    parts = []
    # Tier 1 (2400 x 1400 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("tier_1", W, D, 220), *PINE), z=0))
    # Tier 2 (2400 x 900 x 220 at y=+250, z=220)
    parts.append(s3d.at(s3d.material(s3d.box("tier_2", W, 900, 220), *PINE), y=250, z=220))
    # Tier 3 (2400 x 400 x 220 at y=+500, z=440)
    parts.append(s3d.at(s3d.material(s3d.box("tier_3", W, 400, 220), *PINE), y=500, z=440))

    # Blue-white skirting on front of tier 1
    for i in range(6):
        mat = BLUE if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"skirt_{i}", 400, 20, 220), *mat), x=-1000 + i * 400, y=-690, z=0))

    # Rear railing on tier 3 (z=660..1150)
    for px in (-1160, 0, 1160):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_{px}", 40, 40, 490), *STEEL), x=px, y=660, z=660))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", W, 40, 40), *STEEL), y=660, z=1110))
    parts.append(s3d.at(s3d.material(s3d.box("rail_mid", W, 24, 24), *STEEL), y=660, z=880))

    return s3d.assembly("wf_euro_brass_band_riser", *parts)
