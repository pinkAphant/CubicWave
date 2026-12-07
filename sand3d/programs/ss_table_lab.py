"""ss_table_lab: 1200 x 700 x 900 lab bench, 65 kg dynamic prop.

Slate lab_body joins the 1200 x 700 x 60 top (z 840..900, 8 mm top chamfer),
two 60 x 650 x 840 side panels (x +-570) and a 1080 x 40 x 840 back panel
(y 310..350, full height between the panels). Teal accents as separate parts:
1080 x 620 x 30 lower shelf (z 200..230) and a 1200 x 20 x 30 trim under the
top's front lip (y -350..-330, z 810..840). No cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "lab_body",
    "mass_kg": {"lab_body": 65.0},
    "root_extras": {"propRole": "table_lab", "socketType": "prop", "contactDots": []},
}


def build():
    body = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("lab_body", 1200, 700, 60), z=840), 8, "top"),
        *SLATE)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("panel_head", 60, 650, 840), x=570), *SLATE),
        s3d.material(s3d.at(s3d.box("panel_foot", 60, 650, 840), x=-570), *SLATE),
        s3d.material(s3d.at(s3d.box("back_panel", 1080, 40, 840), y=330), *SLATE),
    )

    shelf = s3d.material(
        s3d.at(s3d.box("lab_shelf", 1080, 620, 30), z=200), *TEAL)
    trim = s3d.material(
        s3d.at(s3d.box("lab_trim", 1200, 20, 30), y=-340, z=810), *TEAL)

    return s3d.assembly("ss_table_lab", body, shelf, trim)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_table_lab_1.2x0.7x0.9.glb")
