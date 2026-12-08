"""Mithril Ore Mining Node 960x900x820 mm seated at z=0: craggy slate rock boulder laced with cobalt-blue metallic ore nuggets."""
import sand3d as s3d

ROCK = ("rock", "#5C6068")
ORE = ("painted_metal", "#3C64B4")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("rock_base", 960, 320, d2=620), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("rock_crown", 640, 500), *ROCK), z=320))
        parts.append(s3d.at(s3d.material(s3d.cone("spire_l", 260, 420, d2=40), *ROCK), x=-240, y=60, z=280, ry=-14))
        parts.append(s3d.at(s3d.material(s3d.cone("spire_r", 240, 380, d2=40), *ROCK), x=250, y=-40, z=260, ry=16))
        # Cobalt ore nuggets embedded in the crown
        for i, (ox, oy, oz, s) in enumerate(((-140, -120, 420, 130), (120, -100, 460, 120), (0, 130, 500, 140), (-60, -40, 620, 110), (180, 80, 380, 100))):
            parts.append(s3d.at(s3d.material(s3d.box(f"ore_nugget_{i}", s, s, s), *ORE), x=ox, y=oy, z=oz, rz=i * 23))
    return s3d.assembly("crystal_node_mithril_rock", *parts)
