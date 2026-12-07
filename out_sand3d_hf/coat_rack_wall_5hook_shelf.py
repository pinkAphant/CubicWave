"""coat_rack_wall_5hook_shelf — 840x180x240 mm wall-mounted 5-hook coat rail with
upper display ledge on two corbels, back mount face +Y, front -Y."""
import sand3d as s3d

OAK = ("oak", "#A47647")
STEEL = ("steel", "#2C3035")


def build():
    parts = []
    back = s3d.at(s3d.box("oak_backboard", 840, 24, 190), y=69, z=0)
    parts.append(s3d.material(back, *OAK))

    ledge = s3d.at(s3d.chamfer(s3d.box("display_ledge", 840, 180, 26), 4),
                   y=0, z=214)
    parts.append(s3d.material(ledge, *OAK))

    for sx in (-1, 1):
        corbel = s3d.at(s3d.wedge(f"triangular_corbel_{sx}", 60, 150, 44,
                                  top=0), x=sx * 320, y=-8, z=170)
        parts.append(s3d.material(corbel, *OAK))

    for i in range(5):
        x = -320 + i * 160
        plate = s3d.at(s3d.box(f"hook_mount_{i}", 34, 8, 62), x=x, y=59, z=40)
        parts.append(s3d.material(plate, *STEEL))
        for j, zc in enumerate((20, 48)):
            prong = s3d.at(s3d.box(f"hook_prong_{i}_{j}", 14, 74, 14),
                           x=x, y=20, z=zc)
            parts.append(s3d.material(prong, *STEEL))
    return s3d.assembly("coat_rack_wall_5hook_shelf", *parts)
