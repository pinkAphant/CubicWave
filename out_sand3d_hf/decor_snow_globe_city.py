"""Souvenir metropolis skyline snow globe (136 mm dia x 178 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#34383F")
GLASS = ("glass", "#DCEEF4")
SNOW = ("snow", "#F3F5F8")
CONCRETE = ("concrete", "#B4BAC2")
STEEL = ("brushed_steel", "#A9B1BA")


def build():
    parts = []
    with s3d.facets(12):
        base1 = s3d.at(s3d.cylinder("pedestal_step_low", 132, 22), z=0)
        parts.append(s3d.material(base1, *MARBLE))
        base2 = s3d.at(s3d.cylinder("pedestal_step_mid", 120, 18), z=22)
        parts.append(s3d.material(base2, *MARBLE))
        base3 = s3d.at(s3d.cylinder("pedestal_step_top", 108, 16), z=40)
        parts.append(s3d.material(base3, *MARBLE))
        snow_ground = s3d.at(s3d.cylinder("snow_ground_disc", 64, 10), z=60)
        parts.append(s3d.material(snow_ground, *SNOW))
        spires = [(-12, -8, 18, 76, CONCRETE), (2, 4, 20, 96, STEEL),
                  (14, -6, 16, 62, CONCRETE), (-4, -14, 16, 54, STEEL),
                  (12, 12, 18, 70, CONCRETE), (-14, 10, 16, 58, STEEL)]
        for i, (x, y, d, h, mat) in enumerate(spires):
            spire = s3d.at(s3d.cone(f"skyline_spire_{i}", d, h, d2=max(8, d * 0.5)), x=x, y=y, z=70)
            parts.append(s3d.material(spire, *mat))
        globe = s3d.at(s3d.sphere("clear_glass_globe", 122), z=52)
        parts.append(s3d.material(globe, *GLASS))
    return s3d.assembly("decor_snow_globe_city", *parts)
