"""Wheeled undercarriage inspection mirror wand seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#9EA4AA")
CHROME = ("chrome", "#CFD6DC")
LAMP = ("light", "#FFF4CC")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, wy) in enumerate([(-165, -540), (165, -540), (-165, 540), (165, 540)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 60, 24), *RUBBER), x=wx, y=wy, z=30, ry=90))

    parts.append(s3d.at(s3d.material(s3d.box("dolly_tray", 420, 1350, 24), *ALU), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post", 36, 36, 160), *ALU), y=-520, z=84))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 160, 36, 36), *RUBBER), y=-520, z=224))
    parts.append(s3d.at(s3d.material(s3d.box("mirror_arm", 32, 32, 120), *ALU), y=420, z=84))
    parts.append(s3d.at(s3d.material(s3d.cylinder("convex_mirror", 360, 24), *CHROME), y=420, z=184))
    parts.append(s3d.at(s3d.material(s3d.box("inspection_lamp", 120, 60, 24), *LAMP), y=-200, z=84))
    return s3d.assembly("security_undercarriage_mirror", *parts)
