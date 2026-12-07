"""ss_desk_work: 1200 x 600 x 750 work desk, 42 kg dynamic prop.

Chalk top 1200 x 600 x 50 (z 700..750, 8 mm top chamfer); slate desk_body
joins two 50 x 560 x 700 side panels (x +-575), a 1100 x 30 x 400 back panel
(y 270..300, z 300..700) and a 1100 x 560 x 30 modesty shelf (z 200..230).
Teal 1200 x 24 x 30 trim under the top's front lip (y -300..-276, z
670..700 — 4 mm clear of the panel front faces). No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "desk_body",
    "mass_kg": {"desk_body": 42.0},
    "root_extras": {"propRole": "desk_work", "socketType": "prop", "contactDots": []},
}


def build():
    top = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("desk_top", 1200, 600, 50), z=700), 8, "top"),
        *CHALK, roughness=0.9)

    body = s3d.material(
        s3d.at(s3d.box("desk_body", 50, 560, 700), x=575), *SLATE)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("panel_foot", 50, 560, 700), x=-575), *SLATE),
        s3d.material(s3d.at(s3d.box("back_panel", 1100, 30, 400), y=285, z=300), *SLATE),
        s3d.material(s3d.at(s3d.box("modesty_shelf", 1100, 560, 30), z=200), *SLATE),
    )

    trim = s3d.material(
        s3d.at(s3d.box("desk_trim", 1200, 24, 30), y=-288, z=670), *TEAL)

    return s3d.assembly("ss_desk_work", top, body, trim)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_desk_work_1.2x0.6x0.75.glb")
