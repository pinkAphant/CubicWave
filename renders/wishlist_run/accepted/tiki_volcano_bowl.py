"""Communal ceramic tiki scorpion bowl with central volcano crater and four straws."""
import sand3d as s3d

CERAMIC = ("ceramic", "#38A8B8")
ROCK = ("rock", "#5A5854")
FLAME = ("light", "#FF641A")
STRAW = ("plastic", "#F4F2EC")


def build():
    parts = []
    with s3d.facets(12):
        # Hollowed ceramic bowl seated at z=0
        bowl_outer = s3d.at(s3d.cone("tiki_bowl_outer", 140, 110, d2=240), z=0)
        bowl_cut = s3d.at(s3d.cone("tiki_bowl_cut", 110, 96, d2=210), z=14)
        parts.append(s3d.material(s3d.cut(bowl_outer, bowl_cut), *CERAMIC))

        # Central rock volcano crater rising through the bowl
        volcano = s3d.at(s3d.cone("volcano_crater", 90, 110, d2=36), z=14)
        parts.append(s3d.material(volcano, *ROCK))

        # Glowing flame at the crater peak
        flame = s3d.at(s3d.cone("volcano_flame", 36, 48, d2=8), z=118)
        parts.append(s3d.material(flame, *FLAME))

        # Four straws resting across the bowl rim
        for i, sx in enumerate([-60, -20, 20, 60]):
            straw = s3d.at(s3d.cylinder(f"straw_{i}", 10, 160), x=sx, y=0, z=100, rx=90)
            parts.append(s3d.material(straw, *STRAW))

    return s3d.assembly("tiki_volcano_bowl", *parts)
