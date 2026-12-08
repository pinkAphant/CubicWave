"""Hanging iron gong target on oak gallows frame 940x520x1560 mm."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#383E46")


def build():
    parts = []
    # Oak gallows frame: two uprights + crossbeam
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"gong_post_{sx}", 60, 60, 1500), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("gong_beam", 940, 60, 60), *OAK), z=1500))
    # Steel chains from beam to gong
    for sx in (-180, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"gong_chain_{sx}", 16, 16, 220), *STEEL), x=sx, z=1280))
    # Circular brass target gong (axis along Y)
    with s3d.facets(12):
        gong = s3d.at(s3d.material(s3d.cylinder("gong_disc", 560, 40), *BRASS), y=20, z=1000, rx=90)
        parts.append(gong)
    return s3d.assembly("training_hanging_gong_target", *parts)
