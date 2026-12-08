"""Silver serving tray with crimson decanter and two goblets (310x210x220 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#dce2e8")
WINE = ("glass", "#991b1b")


def build():
    parts = []
    with s3d.facets(8):
        tray = s3d.extrude("tray", s3d.ellipse(310, 210), 16)
        parts.append(s3d.at(s3d.material(tray, *CHROME), z=0))
        # faceted decanter: octagonal body + neck + stopper
        body = s3d.at(s3d.material(s3d.cylinder("decanter_body", 110, 120), *WINE), x=-60, y=0, z=16)
        neck = s3d.at(s3d.material(s3d.cylinder("decanter_neck", 40, 50), *WINE), x=-60, y=0, z=136)
        stopper = s3d.at(s3d.material(s3d.cone("decanter_stopper", 30, 34, d2=50), *CHROME), x=-60, y=0, z=186)
        parts += [body, neck, stopper]
        for i, gx in enumerate((40, 105)):
            foot = s3d.at(s3d.material(s3d.cylinder(f"goblet_foot_{i}", 60, 12), *CHROME), x=gx, y=-20, z=16)
            stem = s3d.at(s3d.material(s3d.cylinder(f"goblet_stem_{i}", 16, 100), *CHROME), x=gx, y=-20, z=28)
            cup = s3d.at(s3d.material(s3d.cone(f"goblet_cup_{i}", 30, 92, d2=70), *WINE), x=gx, y=-20, z=128)
            parts += [foot, stem, cup]
    return s3d.assembly("hallow_vampire_goblet_tray", *parts)
