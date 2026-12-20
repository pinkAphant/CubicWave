"""Automated tripod sentry gun turret with splayed legs and rotary barrels."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
OLIVE = ("painted_metal", "#4C583E")
GUNMETAL = ("steel", "#2A2D32")
LASER = ("light", "#FF3828")

WIDTH = 860
DEPTH = 860
HEIGHT = 1180


def build():
    parts = []
    # Three splayed armored steel legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly, rx, ry) in enumerate([
            (0, -430, 0, -120),
            (-430, 180, -120, 60),
            (430, 180, 120, 60),
        ]):
            leg = s3d.wire(f"sentry_leg_{i}", [(lx, ly, 0), (rx, ry, 480)], 48)
            parts.append(s3d.material(leg, *STEEL))

    # Central hub and motorized pan-tilt ammo drum housing
    with s3d.facets(16):
        hub = s3d.at(s3d.cylinder("sentry_hub", 260, 220), z=420)
        drum = s3d.at(s3d.cylinder("ammo_drum_housing", 320, 340), z=640)
        parts.append(s3d.material(hub, *STEEL))
        parts.append(s3d.material(drum, *OLIVE))

    # Twin rotary barrels + laser optic eye
    with s3d.facets(8):
        for i, bx in enumerate([-68, 68]):
            barrel = s3d.at(s3d.cylinder(f"rotary_barrel_{i}", 44, 420), x=bx, y=-140, z=810, rx=90)
            parts.append(s3d.material(barrel, *GUNMETAL))

        optic = s3d.at(s3d.sphere("laser_optic_eye", 64), y=-160, z=920)
        parts.append(s3d.material(optic, *LASER))

    return s3d.assembly("robotics_tripod_sentry_turret", *parts)
