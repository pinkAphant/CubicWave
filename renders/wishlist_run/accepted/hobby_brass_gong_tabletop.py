"""Tabletop Chinese Chau brass gong suspended in a carved wooden arch."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#E0B43E")
OAK = ("oak", "#9C6B3B")
RED_CORD = ("fabric", "#B82A26")


def build():
    parts = []
    # Carved walnut gate frame (280 x 110 x 310)
    base_l = s3d.at(s3d.material(s3d.box("gate_base_l", 44, 110, 24), *WALNUT), x=-118, z=0)
    base_r = s3d.at(s3d.material(s3d.box("gate_base_r", 44, 110, 24), *WALNUT), x=118, z=0)
    post_l = s3d.at(s3d.material(s3d.box("gate_post_l", 24, 28, 286), *WALNUT), x=-118, z=0)
    post_r = s3d.at(s3d.material(s3d.box("gate_post_r", 24, 28, 286), *WALNUT), x=118, z=0)
    beam = s3d.at(s3d.material(s3d.box("gate_beam", 280, 32, 24), *WALNUT), x=0, z=286)
    parts.extend([base_l, base_r, post_l, post_r, beam])

    # Suspended brass gong disc (220 mm dia, 16 mm thick)
    with s3d.facets(12):
        gong = s3d.at(
            s3d.material(s3d.cylinder("brass_gong_disc", 220, 16), *BRASS),
            x=0, y=8, z=160, rx=90,
        )
        parts.append(gong)

    # Hanging cords
    for cx in (-65, 65):
        cord = s3d.at(s3d.material(s3d.box(f"gong_cord_{cx}", 10, 10, 130), *RED_CORD), x=cx, y=0, z=160)
        parts.append(cord)

    # Oak padded mallet resting against the right post
    with s3d.facets(8):
        mallet_head = s3d.at(
            s3d.material(s3d.cylinder("oak_mallet_head", 44, 64), *OAK),
            x=82, y=-24, z=24,
        )
        mallet_handle = s3d.at(
            s3d.material(s3d.cylinder("oak_mallet_handle", 14, 110), *OAK),
            x=82, y=-24, z=44,
        )
        parts.extend([mallet_head, mallet_handle])

    return s3d.assembly("hobby_brass_gong_tabletop", *parts)
