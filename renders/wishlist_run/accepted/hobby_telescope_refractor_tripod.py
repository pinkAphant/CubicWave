"""Refractor astronomical telescope on equatorial tripod (780x780x1380 mm)."""
import sand3d as s3d

WHITE = ("glossy_plastic", "#F4F4F0")
BRASS = ("brass", "#D9AC3C")
STEEL = ("steel", "#23262C")
ALU = ("aluminium", "#C8D0D8")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, 340), (-294, -170), (294, -170))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 34, 1000), *ALU), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 120, 120), *STEEL), z=960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mount", 90, 160), *STEEL), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counterweight_shaft", 24, 300), *STEEL), y=-120, z=1120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counterweight", 110, 60), *STEEL), y=-390, z=1120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("optical_tube", 110, 760), *WHITE), y=380, z=1240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dew_shield", 130, 160), *BRASS), y=400, z=1240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("eyepiece", 40, 90), *BRASS), y=-420, z=1240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finder_scope", 40, 220), *BRASS), x=70, y=200, z=1320, rx=90))
    return s3d.assembly("hobby_telescope_refractor_tripod", *parts)
