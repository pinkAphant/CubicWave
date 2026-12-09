"""Automated tripod sentry gun turret with splayed legs, ammo drum, twin rotary barrels, and laser optic eye."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
OLIVE = ("painted_metal", "#4C583E")
GUNMETAL = ("steel", "#2A2D32")
LASER = ("light", "#FF3828")


def build():
    parts = []
    # Three splayed armored steel legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-340, -220), (340, -220), (0, 360)]):
            foot = s3d.at(s3d.material(s3d.cylinder(f"sentry_foot_{i}", 90, 24), *STEEL), x=lx, y=ly, z=0)
            strut = s3d.at(s3d.material(s3d.cylinder(f"sentry_leg_{i}", 48, 620), *STEEL), x=lx, y=ly, z=20, rx=-ly * 0.045, ry=lx * 0.045)
            parts.extend([foot, strut])

    # Central hub + motorized pan-tilt ammo drum housing
    hub = s3d.at(s3d.material(s3d.cylinder("sentry_hub", 260, 180), *STEEL), z=520)
    drum = s3d.at(s3d.material(s3d.cylinder("ammo_drum", 340, 320), *OLIVE), z=700)
    parts.extend([hub, drum])

    # Twin rotary barrels + laser optic eye
    with s3d.facets(16):
        for i, bx in enumerate([-75, 75]):
            barrel = s3d.at(s3d.material(s3d.cylinder(f"rotary_barrel_{i}", 56, 460), *GUNMETAL), x=bx, y=-140, z=860, rx=90)
            parts.append(barrel)
        eye = s3d.at(s3d.material(s3d.cylinder("laser_optic_eye", 90, 60), *LASER), y=-160, z=920, rx=90)
        parts.append(eye)

    return s3d.assembly("robotics_tripod_sentry_turret", *parts)
