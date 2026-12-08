"""Stylized Bedouin stretch-tent canopy on curved timber poles (3000x2400x2750 mm)."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
FABRIC = ("fabric", "#E8DCC4")
ROPE = ("fabric", "#8A7A60")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(
                    f"timber_pole_{sx}_{sy}", 90, 2400), *PINE),
                    x=sx * 1400, y=sy * 1100, z=0))
        # Organic draped canopy: lofted sections from the pole tops up to the crown
        sections = [
            s3d.at(s3d.rect(2900, 2300), z=2380),
            s3d.at(s3d.rect(2200, 1700), z=2560),
            s3d.at(s3d.rect(1200, 900), z=2700),
            s3d.at(s3d.rect(300, 300), z=2750),
        ]
        canopy = s3d.material(s3d.loft("stretch_canopy", *sections), *FABRIC)
        parts.append(canopy)
        # Guy ropes from the canopy corners down to ground anchors
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(
                    f"guy_rope_{sx}_{sy}", 24, 2600), *ROPE),
                    x=sx * 1450, y=sy * 1150, z=0))
    return s3d.assembly("ev_canopy_tent_stretch_tent_pole_rig", *parts)
