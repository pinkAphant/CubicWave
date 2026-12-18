"""Mithril Ore Mining Node 960x900x820 mm seated at z=0: craggy slate rock boulder
laced with gleaming cobalt-blue metallic ore nuggets (facets(6))."""
import sand3d as s3d

ROCK = ("rock", "#5C6068")
ORE = ("painted_metal", "#3C64B4")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("rock_base", 960, 420, d2=620), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("rock_crown", 620, 400, d2=180), *ROCK), z=420))
        parts.append(s3d.at(s3d.material(s3d.cone("rock_shoulder_l", 420, 320, d2=120), *ROCK), x=-270, y=40, z=180))
        parts.append(s3d.at(s3d.material(s3d.cone("rock_shoulder_r", 400, 300, d2=110), *ROCK), x=270, y=-40, z=200))
        # cobalt ore nuggets embedded in the crown and flanks
        for i, (ox, oy, oz, d) in enumerate(((-120, -180, 520, 150), (140, -140, 480, 130),
                                             (0, 120, 600, 160), (-260, 60, 380, 120),
                                             (260, -60, 400, 120), (40, -260, 300, 110))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ore_nugget_{i}", d), *ORE), x=ox, y=oy, z=oz))
    return s3d.assembly("crystal_node_mithril_rock", *parts)
