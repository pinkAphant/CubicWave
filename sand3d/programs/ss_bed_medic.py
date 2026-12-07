"""ss_bed_medic: 800 x 2000 x 600 medical gurney, 45 kg dynamic prop.

Slate medic_frame joins four 80 x 80 x 360 legs (x +-360, y +-840 — inset so
the under shelf butts their inner faces) with two 60 x 2000 x 60 side rails
(x +-370, z 360..420); the 700 x 1600 x 30 slate under shelf (z 150..180) is
a separate flush-abutting part. White fabric mattress 680 x 1840 x 120
(z 420..540) sits in the rail cradle; teal fabric pillow 300 x 300 x 60
rests on the mattress head end (y 600..900, top at the 600 datum). No cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
FABRIC = ("fabric", "#e8ebe6")
TEAL = ("fabric", "#16A89B")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "medic_frame",
    "mass_kg": {"medic_frame": 45.0},
    "root_extras": {"propRole": "bed_medic", "socketType": "prop", "contactDots": []},
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("medic_frame", 80, 80, 360), x=360, y=840), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.at(s3d.box("leg_hn", 80, 80, 360), x=360, y=-840), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fh", 80, 80, 360), x=-360, y=840), *SLATE),
        s3d.material(s3d.at(s3d.box("leg_fn", 80, 80, 360), x=-360, y=-840), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_head", 60, 2000, 60), x=370, z=360), *SLATE),
        s3d.material(s3d.at(s3d.box("rail_foot", 60, 2000, 60), x=-370, z=360), *SLATE),
    )
    shelf = s3d.material(
        s3d.at(s3d.box("medic_shelf", 700, 1600, 30), z=150), *SLATE)

    mattress = s3d.material(
        s3d.at(s3d.box("medic_mattress", 680, 1840, 120), z=420), *FABRIC)
    pillow = s3d.material(
        s3d.at(s3d.box("medic_pillow", 300, 300, 60), y=750, z=540), *TEAL)

    return s3d.assembly("ss_bed_medic", frame, shelf, mattress, pillow)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_bed_medic_0.8x2x0.6.glb")
