"""Guyed aluminum Yagi-Uda directional antenna mast with five dipole elements."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
ALU = ("aluminium", "#AEB4BA")
ALU_LIGHT = ("aluminium", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-220, -220), (220, -220), (0, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plate", 320, 40), *STEEL), z=360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_lower", 72, 1600), *ALU), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_upper", 52, 1200), *ALU), z=2000))

    # Horizontal boom + 5 graduated dipole elements (Y in [-700, +700])
    parts.append(s3d.at(s3d.material(s3d.box("yagi_boom", 44, 1200, 44), *ALU), z=3100))
    for i, ey in enumerate((-560, -280, 0, 280, 560)):
        elen = 1200 - i * 120
        parts.append(s3d.at(s3d.material(s3d.box(f"dipole_elem_{i}", elen, 24, 24), *ALU_LIGHT), y=ey, z=3120))

    return s3d.assembly("sat_dish_dipole_yagi_mast", *parts)
