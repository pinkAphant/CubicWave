"""Stylized low-poly memorial wreath on a steel tripod easel (920x780x1680 mm)."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
LEAF = ("leaf", "#2E6834")
RED = ("fabric", "#D83228")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        # Three splayed steel tripod legs meeting at z=620
        for i, (lx, ly) in enumerate(((-320, -260), (320, -260), (0, 340))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 34, 700), *STEEL),
                                x=lx, y=ly, z=0, rx=12 if ly < 0 else -12,
                                ry=12 if lx < 0 else (-12 if lx > 0 else 0)))
        # Central hub collar
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 90, 60), *STEEL), z=590))
        # Vertical easel post rising to z=1680
        parts.append(s3d.at(s3d.material(s3d.cylinder("easel_post", 40, 1090), *STEEL), z=590))
        # Cross arm cradling the wreath
        parts.append(s3d.at(s3d.material(s3d.box("wreath_cradle", 300, 40, 40), *STEEL), z=1000))
        # 780 mm leaf wreath ring (torus outer d=780)
        parts.append(s3d.at(s3d.material(s3d.torus("wreath_ring", 680, 100), *LEAF),
                            y=-60, z=1290, rx=90))
        # Red bow at the wreath base
        parts.append(s3d.at(s3d.material(s3d.box("wreath_bow", 140, 60, 90), *RED),
                            y=-120, z=900))
        # Gold bloom studs around the ring
        import math
        for i in range(8):
            a = math.radians(i * 45)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bloom_{i}", 56), *RED),
                                x=round(340 * math.cos(a)), y=-120 + round(30 * math.sin(a)),
                                z=1290 + round(340 * math.sin(a))))
    return s3d.assembly("ev_ceremony_props_memorial_wreath_tripod", *parts)
