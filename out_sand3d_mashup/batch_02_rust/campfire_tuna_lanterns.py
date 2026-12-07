"""Wooden crate stand topped with a cluster of glowing tuna-can oil lamps 840x620x980 mm."""
import sand3d as s3d

WOOD = ("pine", "#A27A4E")
TIN = ("brushed_steel", "#889098")
FLAME = ("light", "#FFB838")
IRON = ("steel", "#3E4348")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("crate_base", 840, 620, 760), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_trim", 860, 640, 44), *IRON), z=740))
    with s3d.facets(10):
        for lx, ly in ((-240, -120), (0, 80), (240, -100)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"can_{lx}", 140, 90), *TIN), x=lx, y=ly, z=784))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{lx}", 76, 120, d2=14), *FLAME), x=lx, y=ly, z=874))
    return s3d.assembly("campfire_tuna_lanterns", *parts)
