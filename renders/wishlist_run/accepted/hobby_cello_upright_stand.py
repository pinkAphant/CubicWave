"""Full-size acoustic cello upright on tubular steel stand (440x380x1280 mm)."""
import sand3d as s3d

OAK = ("oak", "#9C5222")
WALNUT = ("walnut", "#3A2214")
CHROME = ("chrome", "#D4DAE0")
STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Tubular steel floor stand seated at z=0
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_foot_{sx}", 24, 380), *STEEL), x=sx * 200, y=0, z=12, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_upright_{sx}", 22, 420), *STEEL), x=sx * 180, y=120, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_crossbar", 22, 360), *STEEL), x=-180, y=120, z=380, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("endpin", 14, 120), *CHROME), z=60))

    # Figure-8 cello body (lower + upper bouts)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cello_lower_bout", 440, 110), *OAK), y=55, z=160, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cello_upper_bout", 340, 100), *OAK), y=50, z=520, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("cello_waist", 240, 96, 220), *OAK), y=0, z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("f_hole_l", 36, 120), *RUBBER), x=-110, y=-56, z=320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("f_hole_r", 36, 120), *RUBBER), x=110, y=-56, z=320, rx=90))

    # Neck, fingerboard, scroll, bridge, tailpiece
    parts.append(s3d.at(s3d.material(s3d.box("cello_neck", 56, 44, 360), *OAK), y=-20, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("fingerboard", 64, 24, 420), *WALNUT), y=-52, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("bridge", 90, 18, 60), *WALNUT), y=-62, z=340))
    parts.append(s3d.at(s3d.material(s3d.wedge("tailpiece", 70, 20, 220, top=24), *WALNUT), y=-60, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("scroll", 64, 56, 80), *WALNUT), y=-20, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("pegbox", 48, 48, 120), *WALNUT), y=-20, z=1220))

    return s3d.assembly("hobby_cello_upright_stand", *parts)
