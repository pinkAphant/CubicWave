"""Six-legged hexapod desert scout robot with armored body and glass dome camera."""
import sand3d as s3d

ARMOR = ("painted_metal", "#6E4228")
STEEL = ("steel", "#383C40")
GLASS = ("glass", "#CDE4EA")
DARK = ("painted_metal", "#222528")

WIDTH = 780
DEPTH = 780
HEIGHT = 460


def build():
    parts = []
    with s3d.facets(14):
        # Hexagonal armored body disk seated at z=160..320 (d=460)
        body = s3d.at(
            s3d.material(s3d.cylinder("hexapod_body", 460, 160), *ARMOR),
            z=160,
        )
        parts.append(body)

        # Top glass dome camera (z=320..460)
        dome = s3d.at(
            s3d.material(s3d.dome("glass_camera_dome", 180, 140), *GLASS),
            z=320,
        )
        parts.append(dome)

        # Six two-jointed steel spider legs (spanning 780 x 780)
        for i in range(6):
            import math
            ang = math.radians(i * 60)
            hx = round(200 * math.cos(ang))
            hy = round(200 * math.sin(ang))
            fx = round(390 * math.cos(ang))
            fy = round(390 * math.sin(ang))

            thigh = s3d.material(
                s3d.wire(f"leg_thigh_{i}", [(hx, hy, 240), (fx, fy, 340)], 34),
                *STEEL,
            )
            shin = s3d.material(
                s3d.wire(f"leg_shin_{i}", [(fx, fy, 340), (fx, fy, 0)], 28),
                *STEEL,
            )
            parts.extend([thigh, shin])

    return s3d.assembly("robotics_hexapod_scout_walker", *parts)
