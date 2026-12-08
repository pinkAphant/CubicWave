import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 310, 310, 195
BONE = ("ceramic", "#e5e0d5")
EYE = ("ceramic", "#faf7f2")
PUNCH = ("glass", "#dc2626")
IRIS = ("glass", "#38bdf8")


def build():
    parts = []
    with s3d.facets(4):
        parts.append(s3d.at(s3d.material(s3d.cylinder("claw_pedestal_foot", 150, 18), *BONE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skeletal_wrist", 54, 70), *BONE), z=18))
        for i in range(5):
            a = math.radians(i * 72)
            ux, uy = math.cos(a), math.sin(a)
            parts.append(s3d.material(s3d.wire("skeletal_claw_finger", [(ux * 22, uy * 22, 70), (ux * 85, uy * 85, 95), (ux * 125, uy * 125, 130)], 18), *BONE))
        profile = s3d.poly([(65, 0), (110, 18), (150, 65), (155, 85), (143, 85), (138, 68), (102, 30), (65, 12)])
        bowl = s3d.material(s3d.revolve("open_glass_punch_bowl", profile), *PUNCH)
        parts.append(s3d.at(bowl, z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crimson_punch_surface", 270, 10), *PUNCH), z=145))
        for i in range(6):
            a = math.radians(i * 60)
            x, y = int(85 * math.cos(a)), int(85 * math.sin(a))
            parts.append(s3d.at(s3d.material(s3d.sphere("floating_eyeball", 38), *EYE), x=x, y=y, z=150))
            parts.append(s3d.at(s3d.material(s3d.cylinder("eyeball_iris", 18, 10), *IRIS), x=x, y=y, z=184))
    return s3d.assembly("hallow_eyeball_punch_bowl", *parts)
