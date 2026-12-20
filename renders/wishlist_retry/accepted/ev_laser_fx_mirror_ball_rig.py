"""Arched steel floor-to-overhead motor arm suspending a 550 mm faceted chrome disco mirror ball."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
CHROME = ("chrome", "#E0E6EE")
LIGHT = ("light", "#FFF2B8")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("rig_base", 220, 40), *STEEL), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("motor_stem", 48, 2000), *STEEL), z=40)
        parts.extend([base, stem])

    # Arched overhead boom connecting stem to the suspended ball
    boom = s3d.at(s3d.material(s3d.box("overhead_boom", 420, 48, 48), *STEEL), x=190, z=2040)
    drop = s3d.at(s3d.material(s3d.cylinder("ball_drop_cord", 16, 220), *STEEL), x=380, z=1820)
    parts.extend([boom, drop])

    with s3d.facets(12):
        ball = s3d.at(s3d.material(s3d.sphere("disco_mirror_ball", 550), *CHROME), x=380, z=1270)
        parts.append(ball)

    # Glowing light nodes around the equator of the mirror ball
    with s3d.facets(4):
        for i in range(6):
            import math
            ang = i * (2 * math.pi / 6)
            lx = 380 + int(round(260 * math.cos(ang)))
            ly = int(round(260 * math.sin(ang)))
            node = s3d.at(s3d.material(s3d.sphere(f"light_node_{i}", 36), *LIGHT), x=lx, y=ly, z=1525)
            parts.append(node)

    return s3d.assembly("ev_laser_fx_mirror_ball_rig", *parts)
