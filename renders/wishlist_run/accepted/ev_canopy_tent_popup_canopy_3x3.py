"""3000x3000x2950 mm stylized low-poly canopy tent (popup canopy 3x3)."""
import sand3d as s3d

FRAME = ("steel", "#C8D0D8")
FABRIC = ("fabric", "#265898")
PLATE = ("painted_metal", "#23262C")


def build():
    parts = []
    for sx in (-1420, 1420):
        for sy in (-1420, 1420):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 2200), *FRAME), x=sx, y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 160, 160, 30), *PLATE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rail_f", 2900, 50, 50), *FRAME), y=-1420, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("rail_b", 2900, 50, 50), *FRAME), y=1420, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("rail_l", 50, 2900, 50), *FRAME), x=-1420, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("rail_r", 50, 2900, 50), *FRAME), x=1420, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 3000, 3000, 120), *FABRIC), z=2200))
    parts.append(s3d.at(s3d.material(s3d.wedge("peak", 2900, 2900, 630), *FABRIC), z=2320))
    return s3d.assembly("ev_canopy_tent_popup_canopy_3x3", *parts)
