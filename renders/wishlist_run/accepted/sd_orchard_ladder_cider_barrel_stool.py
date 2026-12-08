"""Three-rung farmhouse orchard step stool with woven apple basket."""
import sand3d as s3d

PINE = ("pine", "#7A5230")
OAK = ("oak", "#A67844")
APPLE = ("plastic", "#C82E26")


def build():
    parts = []
    # Flared pine side cheeks (440 mm wide, 640 mm tall)
    for sx in (-200, 200):
        parts.append(s3d.at(s3d.material(s3d.box(f"cheek_{sx}", 40, 440, 640), *PINE), x=sx, z=0))

    # Three grooved pine steps
    for i, (sy, sz) in enumerate(((-120, 160), (-40, 320), (40, 480))):
        parts.append(s3d.at(s3d.material(s3d.box(f"step_{i}", 360, 120, 24), *PINE), y=sy, z=sz))

    # Woven oak basket on top (z=504..640)
    parts.append(s3d.at(s3d.material(s3d.box("basket_base", 320, 320, 24), *OAK), z=504))
    for bx in (-150, 150):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_side_x_{bx}", 20, 320, 112), *OAK), x=bx, z=528))
    for by in (-150, 150):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_side_y_{by}", 280, 20, 112), *OAK), y=by, z=528))

    # Plastic apples inside basket
    with s3d.facets(6):
        for ax, ay in ((-60, -40), (60, -40), (0, 60)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"apple_{ax}_{ay}", 72), *APPLE), x=ax, y=ay, z=528))

    return s3d.assembly("sd_orchard_ladder_cider_barrel_stool", *parts)
