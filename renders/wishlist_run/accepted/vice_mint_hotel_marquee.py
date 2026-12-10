"""Vice City C12 miami_mint hotel marquee seated at z=0: seafoam mint (#7ed9c4) and coral (#f26d5b) Art Deco hotel entrance marquee awning with stepped fins and neon trim. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MINT = ("painted_metal", "#7ED9C4")
CORAL = ("painted_metal", "#F26D5B")
NEON = ("light", "#FFE45E")
CHROME = ("chrome", "#D8E0E6")


def build():
    parts = []
    # Twin Art Deco stepped side pylons (950 x 220 x 2400)
    for sx in (-410, 410):
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_base_{sx}", 130, 220, 180), *MINT), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_mid_{sx}", 110, 180, 1900), *MINT), x=sx, z=180))
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_crown_{sx}", 130, 200, 320), *CORAL), x=sx, z=2080))
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_neon_{sx}", 24, 24, 1700), *NEON), x=sx, y=-96, z=240))
    # Sweeping cantilevered marquee canopy (950 x 1200 x 2400)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_canopy", 950, 1200, 220), *CORAL), z=1860))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_fascia", 950, 40, 160), *MINT), y=-580, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_neon_bar", 880, 24, 48), *NEON), y=-590, z=1956))
    # Stepped Art Deco crown finials reaching z=2400
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_1", 620, 420, 160), *MINT), z=2080))
    parts.append(s3d.at(s3d.material(s3d.box("crown_step_2", 380, 260, 160), *CORAL), z=2240))
    parts.append(s3d.at(s3d.material(s3d.box("crown_spire", 120, 120, 120), *NEON), z=2280))
    return s3d.assembly("vice_mint_hotel_marquee", *parts)
