"""Twin-stack foundry furnace with dual crucibles and shared manifold 1420x880x1840 mm."""
import sand3d as s3d

IRON = ("steel", "#3F4348")
BRICK = ("rock", "#784838")
EMBER = ("light", "#FF6018")
PIPE = ("painted_metal", "#4E5358")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1420, 880, 140), *IRON), z=0))
    for sx in (-360, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"hearth_{sx}", 580, 720, 780), *BRICK), x=sx, z=140))
        parts.append(s3d.at(s3d.material(s3d.box(f"ember_{sx}", 300, 60, 180), *EMBER), x=sx, y=-365, z=280))
        with s3d.facets(10):
            parts.append(s3d.at(s3d.material(s3d.tube(f"stack_{sx}", 240, 190, 920), *PIPE), x=sx, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("manifold_bridge", 760, 180, 160), *IRON), z=1180))
    return s3d.assembly("furnace_double_stack", *parts)
