"""ss_table_mess: 1500 x 900 x 750 mess table, 38 kg dynamic prop.

Chalk top 1500 x 900 x 50 (z 700..750, 8 mm top chamfer) on four slate
80 x 80 x 700 legs (x +-650, y +-350 — inset 100 so the teal 1300 x 700 x 30
cross shelf threads 40 mm into each leg corner at z 200..230). No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "mess_frame",
    "mass_kg": {"mess_frame": 38.0},
    "root_extras": {"propRole": "table_mess", "socketType": "prop", "contactDots": []},
}


def build():
    top = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("mess_top", 1500, 900, 50), z=700), 8, "top"),
        *CHALK, roughness=0.9)

    frame = s3d.material(
        s3d.at(s3d.box("mess_frame", 80, 80, 700), x=650, y=350), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("leg_hn", 80, 80, 700), x=650, y=-350), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fh", 80, 80, 700), x=-650, y=350), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fn", 80, 80, 700), x=-650, y=-350), *SLATE),
    )

    shelf = s3d.material(
        s3d.at(s3d.box("mess_shelf", 1300, 700, 30), z=200), *TEAL)

    return s3d.assembly("ss_table_mess", top, frame, shelf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_table_mess_1.5x0.9x0.75.glb")
