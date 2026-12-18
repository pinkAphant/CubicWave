"""Stylized low-poly mystic lantern fortune booth (1400x1400x2500mm)."""
import sand3d as s3d

DARK_IRON = ("painted_metal", "#1E1828")
VELVET = ("velvet", "#6D2077")
GLOW_AMBER = ("light", "#FF9840")
BRASS = ("brass", "#D4AF37")


def build():
    parts = []
    # Base plinth & counter body
    plinth = s3d.at(s3d.material(s3d.box("booth_plinth", 1400, 1400, 120), *DARK_IRON), z=0)
    counter = s3d.at(s3d.material(s3d.box("booth_counter", 1320, 1320, 820), *DARK_IRON), z=120)
    sill = s3d.at(s3d.material(s3d.box("velvet_sill", 1360, 1360, 60), *VELVET), z=940)
    parts.extend([plinth, counter, sill])

    # Four corner wrought-iron columns (z=1000..2100)
    with s3d.facets(6):
        for cx in (-620, 620):
            for cy in (-620, 620):
                col = s3d.at(
                    s3d.material(s3d.cylinder(f"iron_col_{cx}_{cy}", 70, 1100), *DARK_IRON),
                    x=cx,
                    y=cy,
                    z=1000,
                )
                parts.append(col)

    # Glowing stained-glass transom frieze (z=2100..2260)
    transom = s3d.at(
        s3d.material(s3d.box("moon_transom_glow", 1300, 1300, 160), *GLOW_AMBER),
        z=2100,
    )
    parts.append(transom)

    # Crescent moon emblem on front (-Y)
    with s3d.facets(8):
        moon_outer = s3d.at(
            s3d.material(s3d.cylinder("crescent_moon", 320, 40), *BRASS),
            x=0,
            y=-670,
            z=2180,
            rx=90,
        )
        parts.append(moon_outer)

    # Tiered pagoda canopy roof (z=2260..2500)
    roof_1 = s3d.at(s3d.material(s3d.box("roof_eave", 1400, 1400, 80), *DARK_IRON), z=2260)
    roof_2 = s3d.at(s3d.material(s3d.wedge("roof_peak", 1200, 1200, 160), *VELVET), z=2340)
    parts.extend([roof_1, roof_2])

    return s3d.assembly("ev_fortune_booth_mystic_lantern_booth", *parts)
