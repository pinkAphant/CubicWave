"""Class-III receiver tow hitch assembly with drop ball mount."""
import sand3d as s3d

STEEL = ("steel", "#26282C")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Crossbar frame seated at z=0
    crossbar = s3d.at(s3d.material(s3d.box("hitch_crossbar", 980, 64, 64), *STEEL), z=0)
    parts.append(crossbar)

    # 2-inch square receiver tube (120 mm outer)
    with s3d.facets(10):
        receiver = s3d.at(s3d.material(s3d.tube("receiver_tube", 120, 84, 220), *STEEL), z=0)
        parts.append(receiver)

        # Chrome drop ball mount shank + ball
        shank = s3d.at(s3d.material(s3d.cylinder("ball_mount_shank", 36, 110), *CHROME), x=220, z=64)
        ball = s3d.at(s3d.material(s3d.sphere("tow_ball", 64), *CHROME), x=220, z=156)
        parts.extend([shank, ball])

    return s3d.assembly("mod_receiver_tow_hitch_ball", *parts)
