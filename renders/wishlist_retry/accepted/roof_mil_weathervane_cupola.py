"""Rooftop industrial military_od weathervane cupola with directional arms."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
BRASS = ("brass", "#B8903E")


def build():
    parts = []
    # Octagonal cupola base at z=0
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *OLIVE), z=0)
        parts.append(base)

    # 8 corner support posts (z=120..720)
    with s3d.facets(6):
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            px = int(round(340 * math.cos(ang)))
            py = int(round(340 * math.sin(ang)))
            post = s3d.at(s3d.material(s3d.cylinder(f"cupola_post_{i}", 48, 600), *GUNMETAL), x=px, y=py, z=120)
            parts.append(post)

    # Octagonal roof cap (z=720..960)
    with s3d.facets(8):
        roof = s3d.at(s3d.material(s3d.cone("cupola_roof", 900, 240, d2=160), *GUNMETAL), z=720)
        parts.append(roof)

    # Vertical weathervane mast (z=960..1850)
    with s3d.facets(6):
        mast = s3d.at(s3d.material(s3d.cylinder("vane_mast", 36, 890), *GUNMETAL), z=960)
        parts.append(mast)

    # Directional N/S/E/W cross arms at z=1450
    arm_x = s3d.at(s3d.material(s3d.box("vane_arm_x", 420, 24, 24), *GUNMETAL), z=1450)
    arm_y = s3d.at(s3d.material(s3d.box("vane_arm_y", 24, 420, 24), *GUNMETAL), z=1450)
    parts.extend([arm_x, arm_y])

    # Directional arrow & rooster finial at top (z=1850)
    with s3d.facets(4):
        arrow_shaft = s3d.at(s3d.material(s3d.box("vane_arrow", 320, 16, 16), *BRASS), x=80, z=1760)
        arrow_head = s3d.at(s3d.material(s3d.cone("vane_head", 64, 90, d2=0), *BRASS), x=240, z=1768, ry=90)
        finial = s3d.at(s3d.material(s3d.sphere("vane_finial", 56), *BRASS), z=1794)
        parts.extend([arrow_shaft, arrow_head, finial])

    return s3d.assembly("roof_mil_weathervane_cupola", *parts)
