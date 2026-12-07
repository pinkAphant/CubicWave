"""dining_bench_farmhouse_1500: 1500x380x460 farmhouse pine dining bench.

Four chamfered pine legs (60x60x420mm) with a recessed center tie beam (z=160)
beneath a solid chamfered 40mm seat plank (1500x380x40, seat top z=460).
Sized to slide under dining_table_rect_farmhouse_6seat.
"""
import sand3d as s3d

W, D, H = 1500, 380, 460
PINE = ("pine", "#C59B65")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bench_body",
    "mass_kg": {"bench_body": 18.0},
    "root_extras": {"propRole": "dining_bench", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # four sturdy chamfered pine legs 60x60x420
    leg_fl = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("leg_fl", 60, 60, 420), x=-690, y=-140), 8, "bottom"),
        *PINE)
    leg_fr = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("leg_fr", 60, 60, 420), x=690, y=-140), 8, "bottom"),
        *PINE)
    leg_bl = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("leg_bl", 60, 60, 420), x=-690, y=140), 8, "bottom"),
        *PINE)
    leg_br = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("leg_br", 60, 60, 420), x=690, y=140), 8, "bottom"),
        *PINE)

    body = s3d.material(
        s3d.at(s3d.box("bench_body", 1500, 380, 40), z=420), *PINE)
    body = s3d.join(
        body,
        # recessed tie beams at z=160: two side ties reaching the legs + center beam
        s3d.material(s3d.at(s3d.box("tie_side_l", 60, 280, 60), x=-684, z=160), *PINE),
        s3d.material(s3d.at(s3d.box("tie_side_r", 60, 280, 60), x=684, z=160), *PINE),
        s3d.material(s3d.at(s3d.box("tie_beam_center", 1380, 60, 60), z=160), *PINE),
        # short end aprons tying legs to the seat
        s3d.material(s3d.at(s3d.box("apron_left", 40, 260, 60), x=-690, z=360), *PINE),
        s3d.material(s3d.at(s3d.box("apron_right", 40, 260, 60), x=690, z=360), *PINE),
    )

    return s3d.assembly("dining_bench_farmhouse_1500", leg_fl, leg_fr, leg_bl,
                        leg_br, body)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dining_bench_farmhouse_1500.glb")
