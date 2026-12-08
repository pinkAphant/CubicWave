"""Dual racing-helmet air-dryer stand with angled vent tubes and helmets."""
import sand3d as s3d

ALU = ("aluminium", "#282C30")
TUBE = ("aluminium", "#C4CCD2")
HELMET = ("glossy_plastic", "#C82824")
VISOR = ("glossy_plastic", "#181B20")

W, D, H = 640, 380, 1280


def build():
    parts = []
    # Blower pedestal seated at z=0
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blower_pedestal", 220, 420), *ALU), x=0, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_collar", 260, 40), *TUBE), x=0, y=0, z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_manifold", 120, 220), *ALU), x=0, y=0, z=460))

    # Two angled vent tubes cradling full-face helmets
    for side, sx in [("left", -1), ("right", 1)]:
        with s3d.facets(12):
            tube = s3d.material(s3d.cylinder(f"vent_tube_{side}", 110, 460), *TUBE)
            parts.append(s3d.at(tube, x=sx * 160, y=0, z=520, ry=sx * 18))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"helmet_{side}", 260), *HELMET), x=sx * 190, y=0, z=920))
            parts.append(s3d.at(s3d.material(s3d.box(f"visor_{side}", 180, 40, 90), *VISOR), x=sx * 190, y=-115, z=1020))

    return s3d.assembly("pit_lane_helmet_dryer_rack", *parts)
