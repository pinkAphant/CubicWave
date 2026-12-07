"""ss_bench: 1200 x 400 x 450 crew bench, 24 kg dynamic prop.

Chalk seat 1200 x 400 x 50 (z 400..450, 8 mm top chamfer) on two slate
80 x 360 x 400 slab supports (x +-520, y -180..180, 6 mm side chamfers).
No cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bench_seat",
    "mass_kg": {"bench_seat": 24.0},
    "root_extras": {"propRole": "bench", "socketType": "prop", "contactDots": []},
}


def build():
    seat = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bench_seat", 1200, 400, 50), z=400), 8, "top"),
        *CHALK, roughness=0.9)

    frame = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("bench_frame", 80, 360, 400), x=520),
                    6, "side"), *SLATE)
    frame = s3d.join(
        frame,
        s3d.material(s3d.chamfer(
            s3d.at(s3d.box("support_foot", 80, 360, 400), x=-520), 6, "side"), *SLATE),
    )

    return s3d.assembly("ss_bench", seat, frame)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_bench_1.2x0.4x0.45.glb")
