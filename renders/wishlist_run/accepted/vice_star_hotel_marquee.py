"""Vice City C12 star_island hotel marquee seated at z=0: terracotta and ivory Art Deco entrance awning with stepped fins and neon trim."""
import sand3d as s3d

TERRA = ("concrete", "#C96A4B")
IVORY = ("concrete", "#F0E9DC")
NEON = ("light", "#FF42A8")
NEON2 = ("light", "#38E8FF")


def build():
    parts = []
    # Twin stucco side piers (950 x 220 x 2400)
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"marquee_pier_{sx}", 190, 220, 2400), *IVORY), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pier_cap_{sx}", 210, 240, 90), *TERRA), x=sx, z=2310))
    # Main marquee canopy slab (950 x 1200 x 320) at z=1960..2280
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 320), *TERRA), z=1960))
    # Stepped Art Deco crown fins on top (z=2280..2400)
    for i, (fw, fd, fh) in enumerate(((820, 1040, 60), (560, 760, 60), (300, 480, 60))):
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_fin_{i}", fw, fd, fh), *IVORY), z=2280 + i * 60))
    # Glowing neon trim strips along canopy front/back edges
    parts.append(s3d.at(s3d.material(s3d.box("neon_front", 910, 24, 48), *NEON), y=-590, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("neon_back", 910, 24, 48), *NEON), y=590, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("neon_side_l", 24, 1160, 48), *NEON2), x=-463, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("neon_side_r", 24, 1160, 48), *NEON2), x=463, z=2000))
    return s3d.assembly("vice_star_hotel_marquee", *parts)
