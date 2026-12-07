"""Steel-cage overpack transport containment radiation drum (880x880x1120mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#C99A22")
BAND = ("painted_metal", "#3A3F44")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#70FF40")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_drum", 580, 900), *DRUM), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hazard_glow", 590, 80), *GLOW), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("cage_base", 860, 860, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cage_top", 860, 860, 60), *STEEL), z=1040))
    for cx in (-400, 400):
        for cy in (-400, 400):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{cx}_{cy}", 48, 48, 960), *BAND), x=cx, y=cy, z=80))
    return s3d.assembly("radiation_barrel_caged_transport", *parts)
