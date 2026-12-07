"""ss_table_coffee: 600 x 400 x 400 low table, 12 kg dynamic prop.

Chalk top 600 x 400 x 40 (z 360..400, 6 mm top chamfer) on four slate
40 x 40 x 360 legs (x +-280, y +-180, flush with the top edges, 4 mm side
chamfers). No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "coffee_frame",
    "mass_kg": {"coffee_frame": 12.0},
    "root_extras": {"propRole": "table_coffee", "socketType": "prop", "contactDots": []},
}


def build():
    top = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("coffee_top", 600, 400, 40), z=360), 6, "top"),
        *CHALK, roughness=0.9)

    frame = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("coffee_frame", 40, 40, 360), x=280, y=180),
                    4, "side"), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.chamfer(
            s3d.at(s3d.box("leg_hn", 40, 40, 360), x=280, y=-180), 4, "side"), *SLATE),
        s3d.material(s3d.chamfer(
            s3d.at(s3d.box("leg_fh", 40, 40, 360), x=-280, y=180), 4, "side"), *SLATE),
        s3d.material(s3d.chamfer(
            s3d.at(s3d.box("leg_fn", 40, 40, 360), x=-280, y=-180), 4, "side"), *SLATE),
    )

    return s3d.assembly("ss_table_coffee", top, frame)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_table_coffee_0.6x0.4x0.4.glb")
