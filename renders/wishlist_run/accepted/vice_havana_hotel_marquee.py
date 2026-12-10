"""Vice City C12 little_havana hotel marquee seated at z=0: sunflower yellow (#e8b838) and turquoise (#2ab7ca) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B838")
TEAL = ("painted_metal", "#2AB7CA")
NEON = ("light", "#FF42A8")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Twin Art Deco flanking columns seated at z=0
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"col_{sx}", 120, 120, 2280), *YELLOW), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"col_cap_{sx}", 160, 160, 60), *TEAL), x=sx, z=2280))

    # Sweeping stepped marquee canopy (2400 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_main", 950, 2400, 180), *YELLOW), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_step_1", 820, 2240, 120), *TEAL), z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_step_2", 640, 2040, 100), *YELLOW), z=2300))

    # Glowing pink neon marquee sign strip
    parts.append(s3d.at(s3d.material(s3d.box("neon_sign", 960, 2200, 60), *NEON), z=2100))
    return s3d.assembly("vice_havana_hotel_marquee", *parts)
