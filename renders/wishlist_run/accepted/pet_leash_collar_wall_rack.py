"""Bone-shaped wooden entryway pet leash and treat hook rack."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
BRASS = ("brass", "#D9AC3C")
RED = ("fabric", "#D42626")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Bone plaque seated at z=0 (380 x 24 x 220)
    plaque = s3d.at(s3d.material(s3d.box("bone_plaque", 380, 24, 220), *OAK), y=36, z=0)
    parts.append(plaque)

    # 4 brass J-hooks protruding forward (-Y)
    with s3d.facets(8):
        for i, hx in enumerate((-120, -40, 40, 120)):
            hook = s3d.at(s3d.material(s3d.cylinder(f"j_hook_{i}", 12, 48), *BRASS), x=hx, y=24, z=140, rx=90)
            parts.append(hook)

    # Hanging red fabric leash coil on hook 0
    with s3d.facets(8):
        coil = s3d.at(s3d.material(s3d.torus("leash_coil", 110, 16), *RED), x=-120, y=-12, z=85, rx=90)
        parts.append(coil)

    # Studded collar on hook 2
    with s3d.facets(8):
        collar = s3d.at(s3d.material(s3d.torus("studded_collar", 96, 14), *RED), x=40, y=-12, z=95, rx=90)
        parts.append(collar)
        for i, sx in enumerate((-24, 0, 24)):
            stud = s3d.at(s3d.material(s3d.sphere(f"collar_stud_{i}", 12), *STEEL), x=40 + sx, y=-22, z=53)
            parts.append(stud)

    return s3d.assembly("pet_leash_collar_wall_rack", *parts)
