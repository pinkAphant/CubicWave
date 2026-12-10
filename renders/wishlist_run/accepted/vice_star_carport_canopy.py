"""Vice City C12 star_island carport canopy seated at z=0: terracotta and ivory stucco cantilevered retro carport with angled steel posts."""
import sand3d as s3d

TERRA = ("concrete", "#C96A4B")
IVORY = ("concrete", "#F0E9DC")
STEEL = ("brushed_steel", "#B8C0C8")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    # Two angled steel posts at rear (y=+960) supporting cantilevered canopy
    for sx in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 90, 90, 2260), *STEEL), x=sx, y=960, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_foot_{sx}", 200, 200, 40), *DARK), x=sx, y=960, z=0))
        # Angled brace from post to canopy front edge
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}", 60, 1200, 60), *STEEL), x=sx, y=300, z=2100, rx=12))
    # Cantilevered canopy slab: terracotta fascia + ivory stucco top
    parts.append(s3d.at(s3d.material(s3d.box("canopy_fascia", 1800, 2200, 120), *TERRA), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_top", 1720, 2120, 60), *IVORY), z=2280))
    # Rear stucco spine wall connecting posts
    parts.append(s3d.at(s3d.material(s3d.box("spine_wall", 1720, 120, 2160), *IVORY), y=960, z=0))
    return s3d.assembly("vice_star_carport_canopy", *parts)
