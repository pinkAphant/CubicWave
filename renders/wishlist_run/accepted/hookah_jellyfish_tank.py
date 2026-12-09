"""Translucent jellyfish-dome hookah with glowing tentacles."""
import sand3d as s3d

GLASS = ("glass", "#d8f2f8")
CHROME = ("chrome", "#b8c0c8")
GLOW = ("light", "#50e4ff")


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-70, -40), (70, -40), (0, 75))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chrome_leg_{i}", 24, 120), *CHROME), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_base", 260, 24), *CHROME), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_stem", 100, 180), *GLASS), z=144))
        parts.append(s3d.at(s3d.material(s3d.dome("jellyfish_dome", 260, 220), *GLASS), z=324))
        parts.append(s3d.at(s3d.material(s3d.cylinder("glow_core", 100, 120), *GLOW), z=344))
        for i, (x, y) in enumerate(((-60, -30), (0, -60), (60, -30), (0, 30))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"glow_tentacle_{i}", 18, 180), *GLOW), x=x, y=y, z=164))
    return s3d.assembly("hookah_jellyfish_tank", *parts)
