"""US Highway route shield sign on post seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A5C3C")
SHIELD_WHITE = ("painted_metal", "#EAE8E0")
SHIELD_DARK = ("painted_metal", "#222428")


def build():
    parts = []
    # Oak timber post at z=0..2140
    parts.append(s3d.at(s3d.material(s3d.box("oak_post", 90, 90, 2140), *OAK), x=0, y=0, z=0))

    # Sculpted highway shield plate (640 x 140 x 640) at z=1500..2140
    shield_pts = [
        (-320, 2140),
        (320, 2140),
        (320, 1820),
        (180, 1500),
        (-180, 1500),
        (-320, 1820),
    ]
    shield = s3d.extrude("route_shield_plate", s3d.poly(shield_pts), 24)
    parts.append(s3d.at(s3d.material(shield, *SHIELD_WHITE), y=12, z=0, rx=90))

    # Dark inner shield border plate
    inner_pts = [
        (-260, 2080),
        (260, 2080),
        (260, 1810),
        (140, 1560),
        (-140, 1560),
        (-260, 1810),
    ]
    inner = s3d.extrude("route_shield_inner", s3d.poly(inner_pts), 12)
    parts.append(s3d.at(s3d.material(inner, *SHIELD_DARK), y=-10, z=0, rx=90))

    return s3d.assembly("roadside_route_66_shield_post", *parts)
