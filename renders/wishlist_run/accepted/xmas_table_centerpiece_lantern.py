"""Pinecone & brass lantern holiday dining centerpiece."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
BRASS = ("brass", "#C99B45")
CEDAR = ("plastic", "#215732")
RED = ("glass", "#C92A2A")


def build():
    parts = []
    # Elongated oak bark-edge plank seated at z=0
    plank = s3d.at(s3d.material(s3d.box("oak_plank", 480, 210, 24), *OAK), z=0)
    parts.append(plank)

    # Central brass candle lantern (200x200x286)
    with s3d.facets(8):
        l_base = s3d.at(s3d.material(s3d.cylinder("lantern_base", 140, 24), *BRASS), z=24)
        l_glass = s3d.at(s3d.material(s3d.cylinder("lantern_glass", 110, 180), *RED), z=48)
        l_roof = s3d.at(s3d.material(s3d.cone("lantern_roof", 160, 70, d2=24), *BRASS), z=228)
        parts.extend([l_base, l_glass, l_roof])

    # Flanking cedar sprigs and glass baubles
    with s3d.facets(8):
        for side, sx in [("left", -170), ("right", 170)]:
            sprig = s3d.at(s3d.material(s3d.cone(f"cedar_sprig_{side}", 90, 120, d2=16), *CEDAR), x=sx, z=24)
            bauble = s3d.at(s3d.material(s3d.sphere(f"bauble_{side}", 64), *RED), x=sx + (65 if sx < 0 else -65), z=24)
            parts.extend([sprig, bauble])

    return s3d.assembly("xmas_table_centerpiece_lantern", *parts)
