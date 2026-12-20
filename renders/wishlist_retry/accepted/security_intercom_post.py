"""Armored bunker gatehouse intercom call-post with hooded speaker box."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
RED = ("painted_metal", "#B82E26")
BRASS = ("brass", "#C49A42")

WIDTH = 420
DEPTH = 420
HEIGHT = 1480


def build():
    parts = []
    # Heavy flanged baseplate seated at z=0
    base_flange = s3d.at(
        s3d.material(s3d.box("intercom_base_flange", 420, 420, 36), *STEEL),
        z=0,
    )
    parts.append(base_flange)

    # Heavy pipe post (z=36..1120)
    with s3d.facets(12):
        post = s3d.at(
            s3d.material(s3d.cylinder("intercom_pipe_post", 110, 1084), *STEEL),
            z=36,
        )
        parts.append(post)

    # Hooded cast-iron speaker grille box (z=1120..1480)
    box_outer = s3d.at(
        s3d.material(s3d.box("intercom_speaker_box", 280, 240, 320), *RED),
        z=1120,
    )
    parts.append(box_outer)

    # Hooded rain canopy on top (z=1440..1480)
    hood = s3d.at(
        s3d.material(s3d.box("intercom_rain_hood", 320, 280, 40), *RED),
        z=1440,
    )
    parts.append(hood)

    # Brass push-to-talk button on front (-Y)
    with s3d.facets(12):
        ptT = s3d.at(
            s3d.material(s3d.cylinder("intercom_ptt_button", 48, 24), *BRASS),
            y=-120,
            z=1240,
            rx=90,
        )
        parts.append(ptT)

    return s3d.assembly("security_intercom_post", *parts)
