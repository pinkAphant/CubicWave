"""Pair of retro pink plastic lawn flamingos on chrome wire legs (480x320x760 mm)."""
import sand3d as s3d

PINK = ("glossy_plastic", "#FF6EA0")
CHROME = ("chrome", "#D0D6DC")
TURF = ("grass", "#3E7A34")


def build():
    parts = [s3d.at(s3d.material(s3d.box("turf_base", 480, 320, 24), *TURF), z=0)]
    with s3d.facets(8):
        for i, (x, y, h) in enumerate(((-110, 0, 760), (110, 0, 760))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 14, h - 140), *CHROME), x=x, y=y, z=24))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"body_{i}", 170), *PINK), x=x, y=y, z=h - 220))
            parts.append(s3d.at(s3d.material(s3d.torus(f"neck_{i}", 120, 34), *PINK), x=x, y=y, z=h - 120))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"head_{i}", 70), *PINK), x=x, y=y, z=h - 70))
    return s3d.assembly("cozy_lawn_flamingo_pair_metal", *parts)
