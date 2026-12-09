"""Stylized low-poly truss rig (goalpost truss arch) seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#383E45")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.box(f"baseplate_{sx}", 500, 580, 40), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}", 300, 300, 2660), *ALU), x=sx * 1350, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("top_truss", 3000, 300, 250), *ALU), z=2700))
    parts.append(s3d.at(s3d.material(s3d.box("light_bar", 2800, 60, 60), *LIGHT), z=2640))
    return s3d.assembly("ev_truss_rig_goalpost_truss_arch", *parts)
