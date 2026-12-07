"""ss_rack_drawer: 500 x 600 x 900 drawer cabinet, 45 kg dynamic prop.

drawer_body (chalk, 500 x 564 x 900, y in [-264, +300]) carries the mass;
rack_drawers (slate, three 460 x 20 x 240 fronts joined at z 20/320/620) are
proud 20 of the body front; rack_handles (orange, three 120 x 16 x 30 bars
joined) are proud 16 of the fronts and define the envelope front y -300. Front
gaps leave the chalk body visible between drawers. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "drawer_body",
    "mass_kg": {"drawer_body": 45.0},
    "root_extras": {
        "propRole": "drawer_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("drawer_body", 500, 564, 900), y=18, z=0), *CHALK, roughness=0.9
    )
    fronts = s3d.material(
        s3d.at(s3d.box("rack_drawers", 460, 20, 240), y=-274, z=20), *SLATE
    )
    for name, z in (("drawer_front_b", 320), ("drawer_front_c", 620)):
        fronts = s3d.join(fronts, s3d.material(
            s3d.at(s3d.box(name, 460, 20, 240), y=-274, z=z), *SLATE))

    handles = s3d.material(
        s3d.at(s3d.box("rack_handles", 120, 16, 30), y=-292, z=125), *ORANGE
    )
    for name, z in (("drawer_handle_b", 425), ("drawer_handle_c", 725)):
        handles = s3d.join(handles, s3d.material(
            s3d.at(s3d.box(name, 120, 16, 30), y=-292, z=z), *ORANGE))

    return s3d.assembly("ss_rack_drawer", body, fronts, handles)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_drawer_0.5x0.6x0.9.glb")
