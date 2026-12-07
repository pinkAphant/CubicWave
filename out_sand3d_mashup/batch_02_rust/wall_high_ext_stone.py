"""High external concrete compound wall with buttresses and barbed wire top 2800x560x3300 mm."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7D7E")
DARK = ("rock", "#5E6062")
WIRE = ("steel", "#40464C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", 2800, 560, 320), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("concrete_slab", 2800, 400, 2680), *CONCRETE), z=320))
    for bx in (-980, 0, 980):
        parts.append(s3d.at(s3d.material(s3d.box(f"buttress_{bx}", 280, 560, 2600), *DARK), x=bx, z=320))
    with s3d.facets(10):
        for cx in (-1100, -550, 0, 550, 1100):
            parts.append(s3d.at(s3d.material(s3d.torus(f"coil_{cx}", 320, 26), *WIRE), x=cx, z=3060, ry=90))
    return s3d.assembly("wall_high_ext_stone", *parts)
