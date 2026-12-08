"""Twin-Board Leather Forge Bellows 1080x620x880 mm seated at z=0: oak A-frame stand, pleated leather teardrop bellows, brass tuyere nozzle."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
LEATHER = ("leather", "#5A3824")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Oak A-frame stand (z=0..120)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_foot_{sx}", 60, 620, 40), *OAK), x=sx * 480, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}", 50, 50, 120), *OAK), x=sx * 480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_rail", 1020, 60, 40), *OAK), z=80))

    # Pleated leather teardrop bellows (z=120..420)
    with s3d.facets(8):
        for i in range(6):
            d = 420 - i * 40
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pleat_{i}", d, 50), *LEATHER), x=-120, z=120 + i * 50))
        # Brass tuyere nozzle
        parts.append(s3d.at(s3d.material(s3d.cone("tuyere", 120, 220, d2=40), *BRASS), x=120, z=270, ry=90))
    # Upper oak board handle (z=420..880)
    parts.append(s3d.at(s3d.material(s3d.box("top_board", 620, 300, 40), *OAK), x=-60, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post", 60, 60, 420), *OAK), x=-240, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 200, 60, 50), *OAK), x=-240, z=830))
    return s3d.assembly("smithy_leather_foot_bellows", *parts)
