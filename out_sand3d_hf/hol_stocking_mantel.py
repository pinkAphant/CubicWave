"""Plush knit fireplace holiday stocking with cream heel/toe caps, white cuff, and hanging loop."""
import sand3d as s3d

DEPTH_Y = 66
CRIMSON = ("velvet", "#C42B2D")
CREAM = ("velvet", "#F4F0E6")


def build():
    parts = []
    # L-shaped boot sock profile in X-Z (drawn in X-Y, extruded 66 mm, rotated rx=90)
    boot_pts = [
        (-86, 0),
        (84, 0),
        (96, 20),
        (96, 336),
        (-28, 336),
        (-28, 104),
        (-98, 92),
        (-110, 46),
    ]
    boot_prof = s3d.poly(boot_pts, fillet=12)
    boot = s3d.material(s3d.extrude("stocking_body", boot_prof, DEPTH_Y), *CRIMSON)
    parts.append(s3d.at(boot, y=DEPTH_Y // 2, z=0, rx=90))

    # Contrasting cream heel and toe caps (proud >= 4 mm on X and Z)
    toe_cap = s3d.material(s3d.box("toe_cap", 56, 70, 76), *CREAM)
    parts.append(s3d.at(toe_cap, x=-88, z=8))
    heel_cap = s3d.material(s3d.box("heel_cap", 54, 70, 84), *CREAM)
    parts.append(s3d.at(heel_cap, x=77, z=8))

    # Plump white fold-over top cuff (z = 330..412, depth = 74 mm)
    cuff = s3d.material(s3d.box("top_cuff", 142, 74, 82), *CREAM)
    parts.append(s3d.at(cuff, x=34, z=330))

    # Sturdy hanging fabric loop at top rear corner (z = 412..440)
    loop = s3d.material(s3d.box("hanging_loop", 16, 18, 28), *CRIMSON)
    parts.append(s3d.at(loop, x=88, y=18, z=412))

    return s3d.assembly("hol_stocking_mantel", *parts)
