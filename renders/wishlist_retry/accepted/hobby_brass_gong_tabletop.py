"""Tabletop Chinese Chau brass gong suspended in a carved wooden arch."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#E0B43E")
OAK = ("oak", "#9C6B3B")
FELT = ("velvet", "#8C1D28")


def build():
    parts = []
    # Carved walnut gate frame (280 x 110 x 310)
    parts.append(s3d.at(s3d.material(s3d.box("walnut_foot_l", 48, 110, 24), *WALNUT), x=-116, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_foot_r", 48, 110, 24), *WALNUT), x=116, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_post_l", 26, 32, 260), *WALNUT), x=-116, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_post_r", 26, 32, 260), *WALNUT), x=116, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("walnut_top_beam", 280, 36, 26), *WALNUT), z=284))

    # Suspended brass gong disc (210 mm dia, 16 mm thick)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_gong_disc", 210, 16), *BRASS), y=8, z=165, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_gong_boss", 56, 14), *BRASS), y=-8, z=165, rx=90))

    # Hanging cords + oak padded mallet resting on right foot
    parts.append(s3d.at(s3d.material(s3d.box("gong_cord_l", 10, 10, 95), *FELT), x=-60, z=190))
    parts.append(s3d.at(s3d.material(s3d.box("gong_cord_r", 10, 10, 95), *FELT), x=60, z=190))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_mallet_handle", 14, 140), *OAK), x=116, z=24, ry=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oak_mallet_head", 34, 48), *OAK), x=146, z=148, ry=18))

    return s3d.assembly("hobby_brass_gong_tabletop", *parts)
