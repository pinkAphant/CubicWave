"""Roll-top brass buffet chafing dish warmer with hinged lid."""
import sand3d as s3d

BRASS = ("brass", "#C99B45")
STEEL = ("brushed_steel", "#C2C8CE")
DARK = ("steel", "#2A2D32")


def build():
    parts = []
    # Four brass wireframe stand legs at z=0
    with s3d.facets(6):
        for lx in (-240, 240):
            for ly in (-140, 140):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"stand_leg_{lx}_{ly}", 22, 180), *BRASS), x=lx, y=ly, z=0))

    # Lower wireframe shelf frame at z=180..200
    shelf_f = s3d.at(s3d.material(s3d.box("shelf_front", 540, 20, 20), *BRASS), y=-160, z=180)
    shelf_b = s3d.at(s3d.material(s3d.box("shelf_back", 540, 20, 20), *BRASS), y=160, z=180)
    shelf_l = s3d.at(s3d.material(s3d.box("shelf_left", 20, 300, 20), *BRASS), x=-260, z=180)
    shelf_r = s3d.at(s3d.material(s3d.box("shelf_right", 20, 300, 20), *BRASS), x=260, z=180)
    parts.extend([shelf_f, shelf_b, shelf_l, shelf_r])

    # Two fuel burner cans seated on shelf at z=200..260
    with s3d.facets(8):
        for bx in (-130, 130):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fuel_burner_{bx}", 90, 60), *DARK), x=bx, z=200))

    # Brushed steel water pan (open cavity) at z=260..380
    pan_outer = s3d.at(s3d.box("water_pan_outer", 500, 300, 120), z=260)
    pan_cav = s3d.at(s3d.box("water_pan_cav", 460, 260, 100), z=280)
    pan = s3d.material(s3d.cut(pan_outer, pan_cav), *STEEL)
    parts.append(pan)

    # Hinged domed roll-top brass lid at z=380..520
    with s3d.facets(8):
        lid_dome = s3d.at(s3d.material(s3d.dome("roll_top_lid", 480, 140), *BRASS), z=380)
        lid_handle = s3d.at(s3d.material(s3d.box("lid_handle", 120, 24, 24), *BRASS), z=516)
        lid_grp = s3d.group("lid_group", lid_dome, lid_handle)
        parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(pan, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("thx_chafing_dish_brass_buffet", *parts)
