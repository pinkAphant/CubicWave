"""Rooftop industrial neon_cyber antenna mast seated at z=0: dark charcoal (#1e2026) and amber warning (#ff7b00) rooftop microwave & cellular antenna mast with dish drums and guy-wire base. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#45484E")
CHARCOAL = ("painted_metal", "#1E2026")
AMBER = ("light", "#FF7B00")
STEEL = ("brushed_steel", "#9AA0A6")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_base", 800, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 120, 2280), *CHARCOAL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_1", 420, 140), *CHARCOAL), x=180, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dish_drum_2", 340, 120), *AMBER), x=-160, z=1860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_beacon", 160, 160), *AMBER), z=2240))
    for i, (gx, gy) in enumerate(((320, 0), (-320, 0), (0, 320), (0, -320))):
        parts.append(s3d.at(s3d.material(s3d.box(f"guy_foot_{i}", 120, 120, 80), *STEEL), x=gx, y=gy, z=0))
    return s3d.assembly("roof_cyb_antenna_mast", *parts)
