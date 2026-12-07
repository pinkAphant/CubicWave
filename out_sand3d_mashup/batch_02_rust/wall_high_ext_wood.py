"""High external wooden compound wall with sharpened log stakes and wire 2800x420x3200 mm."""
import sand3d as s3d

LOG = ("bark", "#6E5238")
TIP = ("pine", "#B48E5E")
BRACE = ("oak", "#8A623C")
WIRE = ("steel", "#484E54")


def build():
    parts = []
    with s3d.facets(8):
        for lx in range(-1260, 1320, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"log_{lx}", 260, 2780), *LOG), x=lx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cone(f"tip_{lx}", 260, 420, d2=20), *TIP), x=lx, z=2780))
    parts.append(s3d.at(s3d.material(s3d.box("brace_low", 2800, 90, 140), *BRACE), y=-160, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("brace_high", 2800, 90, 140), *BRACE), y=-160, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("barbed_rail", 2800, 120, 40), *WIRE), y=-60, z=2880))
    return s3d.assembly("wall_high_ext_wood", *parts)
