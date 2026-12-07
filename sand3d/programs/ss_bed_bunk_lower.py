"""ss_bed_bunk_lower: 900 x 2000 x 450 lower bunk deck, 55 kg dynamic prop.

Slate bed_frame joins four 80 x 80 x 210 corner legs (x +-410, y +-960) with
two 60 x 2000 x 60 side rails seated on them (x +-420, z 210..270). Fabric
mattress 780 x 1840 x 120 (z 270..390, 8 mm top chamfer) sits in the rail
cradle; a teal fabric pillow 300 x 300 x 60 rests on the mattress head end
(y 600..900, top at the 450 datum). Butt joints only, no cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
FABRIC = ("fabric", "#cfd6d2")
TEAL = ("fabric", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bed_frame",
    "mass_kg": {"bed_frame": 55.0},
    "root_extras": {"propRole": "bed_bunk_lower", "socketType": "prop", "contactDots": []},
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("bed_frame", 80, 80, 210), x=410, y=960), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("leg_hn", 80, 80, 210), x=410, y=-960), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fh", 80, 80, 210), x=-410, y=960), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fn", 80, 80, 210), x=-410, y=-960), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_head", 60, 2000, 60), x=420, z=210), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_foot", 60, 2000, 60), x=-420, z=210), *SLATE),
    )

    mattress = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bed_mattress", 780, 1840, 120), z=270), 8, "top"),
        *FABRIC)
    pillow = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bed_pillow", 300, 300, 60), y=750, z=390),
                    8, "top"), *TEAL)

    return s3d.assembly("ss_bed_bunk_lower", frame, mattress, pillow)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_bed_bunk_lower_0.9x2x0.45.glb")
