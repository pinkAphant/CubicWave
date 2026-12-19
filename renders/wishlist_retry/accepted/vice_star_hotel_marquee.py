"""Vice City C12 star_island hotel marquee seated at z=0: terracotta (#c96a4b) and ivory stucco (#f0e9dc) Art Deco hotel entrance marquee awning with stepped fins and neon trim."""
import sand3d as s3d

TERRA = ("concrete", "#C96A4B")
IVORY = ("concrete", "#F0E9DC")
NEON = ("light", "#FF5DA2")
STEEL = ("steel", "#23282D")


def build():
    parts = []
    # Two stucco columns supporting the marquee
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"col_{sx}", 110, 110, 2200), *IVORY), x=sx, z=0))
    # Main marquee canopy box (950 x 1200 x 200 at z=2200)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 200), *TERRA), z=2200))
    # Stepped Art Deco fins on top
    for i, (w, d, h) in enumerate([(820, 1040, 80), (620, 820, 80), (380, 560, 80)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"fin_{i}", w, d, h), *IVORY), z=2400 + i * 80))
    # Neon trim strips along front and sides
    parts.append(s3d.at(s3d.material(s3d.box("neon_front", 920, 24, 48), *NEON), y=-600, z=2276))
    for sx in (-475, 475):
        parts.append(s3d.at(s3d.material(s3d.box(f"neon_side_{sx}", 24, 1160, 48), *NEON), x=sx, z=2276))
    return s3d.assembly("vice_star_hotel_marquee", *parts)
