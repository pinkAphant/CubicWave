"""ss_bed_single: 900 x 2000 x 500 crew berth with full-height headboard, 50 kg.

Slate bed_frame joins the 900 x 60 x 500 headboard (y 940..1000, z 0..500),
four 80 x 80 x 210 corner legs (x +-410, y +-900 — head legs butt the
headboard front) and two 60 x 1930 x 60 side rails (x +-420, z 210..270,
ending 10 mm short of the headboard). Fabric mattress 780 x 1840 x 120
(z 270..390) sits in the rail cradle; teal fabric pillow 300 x 300 x 60
rests on the mattress head end (y 600..900). No cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
FABRIC = ("fabric", "#cfd6d2")
TEAL = ("fabric", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bed_frame",
    "mass_kg": {"bed_frame": 50.0},
    "root_extras": {"propRole": "bed_single", "socketType": "prop", "contactDots": []},
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("bed_frame", 900, 60, 500), y=970), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("leg_h", 80, 80, 210), x=410, y=900), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_n", 80, 80, 210), x=410, y=-900), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fh", 80, 80, 210), x=-410, y=900), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fn", 80, 80, 210), x=-410, y=-900), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_head", 60, 1930, 60), x=420, y=-35, z=210), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_foot", 60, 1930, 60), x=-420, y=-35, z=210), *SLATE),
    )

    mattress = s3d.material(
        s3d.at(s3d.box("bed_mattress", 780, 1840, 120), z=270), *FABRIC)
    pillow = s3d.material(
        s3d.at(s3d.box("bed_pillow", 300, 300, 60), y=750, z=390), *TEAL)

    return s3d.assembly("ss_bed_single", frame, mattress, pillow)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_bed_single_0.9x2x0.5.glb")
