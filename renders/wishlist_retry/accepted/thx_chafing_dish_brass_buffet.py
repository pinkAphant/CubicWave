"""Roll-top brass buffet chafing dish warmer with hinged lid."""
import sand3d as s3d

BRASS = ("brass", "#C99B45")
STEEL = ("brushed_steel", "#C2C8CE")
DARK = ("steel", "#2A2D30")


def build():
    parts = []
    # Four brass wireframe stand legs at z=0
    with s3d.facets(4):
        for lx in (-245, 245):
            for ly in (-145, 145):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"stand_leg_{lx}_{ly}", 18, 110), *BRASS),
                        x=lx,
                        y=ly,
                        z=0,
                    )
                )

    # Hollowed brushed_steel water pan at z=110..210
    pan_outer = s3d.at(s3d.box("water_pan_outer", 540, 340, 100), z=110)
    pan_cut = s3d.at(s3d.box("water_pan_cut", 520, 320, 90), z=120)
    water_pan = s3d.material(s3d.cut(pan_outer, pan_cut), *STEEL)
    parts.append(water_pan)

    # Two fuel burner cans on stand shelf
    with s3d.facets(8):
        for bx in (-130, 130):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"fuel_burner_{bx}", 90, 50), *DARK),
                    x=bx,
                    y=0,
                    z=120,
                )
            )

    # Hinged domed roll-top brass lid at z=210..290
    lid_shell = s3d.at(s3d.box("roll_top_lid", 540, 340, 80), z=210)
    lid_cut = s3d.at(s3d.box("roll_top_lid_cut", 520, 320, 70), z=200)
    lid_body = s3d.material(s3d.cut(lid_shell, lid_cut), *BRASS)
    lid_group = s3d.group("lid_hinge_group", lid_body)
    s3d.joint(
        "lid_hinge",
        lid_group,
        on=s3d.bbox(water_pan, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(lid_group)

    return s3d.assembly("thx_chafing_dish_brass_buffet", *parts)
