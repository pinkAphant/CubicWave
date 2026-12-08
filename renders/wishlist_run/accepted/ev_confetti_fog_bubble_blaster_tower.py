"""Stylized low-poly festival bubble machine with rotating multi-wand wheel and high-velocity fan shroud."""
import sand3d as s3d

PINK = ("painted_metal", "#D83888")
STEEL = ("steel", "#383E45")
CYAN = ("plastic", "#38E8FF")
WHITE = ("plastic", "#F4F6FA")


def build():
    parts = []
    with s3d.facets(12):
        # Base pedestal seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("pedestal_base", 420, 80), *PINK), z=0)
        column = s3d.at(s3d.material(s3d.cylinder("pedestal_column", 220, 1080), *PINK), z=80)
        parts.extend([base, column])

        # High-velocity steel fan shroud on top
        shroud = s3d.at(s3d.material(s3d.cylinder("fan_shroud", 340, 220), *STEEL), z=1160)
        shroud_ring = s3d.at(s3d.material(s3d.cylinder("fan_shroud_ring", 380, 40), *STEEL), z=1380)
        parts.extend([shroud, shroud_ring])

        # Rotating multi-wand wheel (cyan & white bubble wands)
        for i in range(6):
            import math
            ang = i * 60
            rad = 240
            wx = int(round(rad * math.cos(math.radians(ang))))
            wy = int(round(rad * math.sin(math.radians(ang))))
            mat = CYAN if i % 2 == 0 else WHITE
            wand = s3d.at(
                s3d.material(s3d.cylinder(f"bubble_wand_{i}", 48, 160), *mat),
                x=wx,
                y=wy,
                z=1220,
            )
            parts.append(wand)

    return s3d.assembly("ev_confetti_fog_bubble_blaster_tower", *parts)
