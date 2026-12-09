"""Ceramic rectangular indoor cat-grass planter sprouting lush wheatgrass."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F4F0")
SOIL = ("soil", "#3B281A")
GRASS = ("grass", "#38A848")


def build():
    parts = []
    # Hollowed ceramic planter dish (260 x 140 x 56)
    outer = s3d.at(s3d.material(s3d.box("planter_outer", 260, 140, 56), *CERAMIC), z=0)
    inner = s3d.at(s3d.box("planter_cavity", 236, 116, 44), z=14)
    parts.append(s3d.cut(outer, inner))

    # Soil bed
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 234, 114, 24), *SOIL), z=14))

    # Dense wheatgrass blades
    with s3d.facets(4):
        for i in range(12):
            gx = -96 + (i % 6) * 38
            gy = -28 if i < 6 else 28
            parts.append(s3d.at(s3d.material(s3d.cone(f"grass_blade_{i}", 14, 64, d2=2), *GRASS), x=gx, y=gy, z=36))

    return s3d.assembly("pet_cat_grass_planter_tray", *parts)
