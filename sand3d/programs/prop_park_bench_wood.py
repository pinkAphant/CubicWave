"""prop_park_bench_wood — 1600 x 650 x 820 cast-iron & slatted hardwood street bench."""
import sand3d as s3d

W, D, H = 1600, 650, 820
IRON = ("steel", "#23272b")
WOOD = ("oak", "#b4692c")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 38.0},
    "colliderMode": "box",
    "root_extras": {"propRole": "park_bench", "socketType": "sidewalk"},
}


def build():
    # Two cast-iron end frames + armrests + backrest uprights (exact 1600 x 650 x 820)
    frames = [s3d.at(s3d.box("body", 60, 60, 420), x=-660, y=-265, z=0)]
    for sx in (-660, 660):
        if sx != -660:
            frames.append(s3d.at(s3d.box(f"leg_f_{sx}", 60, 60, 420), x=sx, y=-265, z=0))
        frames.extend([
            s3d.at(s3d.box(f"leg_r_{sx}", 60, 60, 420), x=sx, y=225, z=0),
            s3d.at(s3d.box(f"seat_rail_{sx}", 60, 560, 55), x=sx, y=-20, z=390),
            s3d.at(s3d.box(f"armrest_{sx}", 60, 460, 45), x=sx, y=-60, z=600),
            s3d.at(s3d.box(f"arm_post_{sx}", 50, 50, 190), x=sx, y=-265, z=420),
            s3d.at(s3d.box(f"back_post_{sx}", 55, 65, 430), x=sx, y=275, z=390),
        ])
    body = s3d.material(s3d.join(frames[0], *frames[1:]), *IRON)

    # 3 seat slats + 3 backrest slats (Y: -325..+325 = 650, Z: 0..820)
    slats = [
        s3d.at(s3d.box(f"seat_slat_{i}", W, 130, 36), x=0, y=-260 + i * 175, z=445)
        for i in range(3)
    ] + [
        s3d.at(s3d.box(f"back_slat_{i}", W, 38, 95), x=0, y=306, z=525 + i * 100)
        for i in range(3)
    ]
    wood = s3d.material(s3d.join(slats[0], *slats[1:]), *WOOD)
    return s3d.assembly("prop_park_bench_wood", body, wood)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_park_bench_wood.glb")
