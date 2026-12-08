"""Staircase banister pine garland with velvet bows (1800x180x320 mm)."""
import sand3d as s3d

PINE = ("plastic", "#1B5E20")
OAK = ("oak", "#6B4226")
BULB = ("light", "#FFE45E")
VELVET = ("velvet", "#C92A2A")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            x0 = -600 + i * 600
            parts.append(s3d.at(s3d.material(s3d.torus(f"swag_{i}", 560, 44), *PINE), x=x0, z=160, rx=90))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pinecone_{i}", 70), *OAK), x=x0, z=0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_{i}", 40), *BULB), x=x0, z=280))
            parts.append(s3d.at(s3d.material(s3d.box(f"bow_{i}", 120, 30, 90), *VELVET), x=x0, y=-40, z=230))
    return s3d.assembly("xmas_garland_banister_lit", *parts)
