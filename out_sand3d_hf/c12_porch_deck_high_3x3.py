"""C12 3000x3000x1500 mm elevated rear split-level backyard deck bay seated at z=0.

Four 150x150 mm `pine` (#9a7347) support posts on `concrete` (#8f8f8a) pier blocks,
angled 45-degree corner knee braces, double rim joists, and a slatted `pine`
(#b68957) deck surface at z=1500 mm.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 1500
PIER_H = 150
POST = 150
POST_C = 1250
RIM_H = 240
DECK_T = 40
RIM_Z = H - DECK_T - RIM_H          # 1220
POST_H = RIM_Z - PIER_H             # 1070

CONCRETE = ("concrete", "#8f8f8a")
POST_C_W = ("pine", "#9a7347")
DECK = ("pine", "#b68957")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "post_0",
    "mass_kg": {"post_0": 260.0},
    "root_extras": {"propRole": "porch_deck_high", "socketType": "tile", "contactDots": []},
}


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        px, py = sx * POST_C, sy * POST_C
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_{i}", 350, 350, PIER_H), x=px, y=py, z=0), *CONCRETE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"post_{i}", POST, POST, POST_H), x=px, y=py, z=PIER_H), *POST_C_W))
        # 45-degree knee brace tying post to the side rim joist
        parts.append(s3d.material(
            s3d.at(s3d.box(f"knee_brace_{i}", 60, 60, 400),
                   x=px + sx * 80, y=py, z=1100, ry=-45 * sx), *POST_C_W))

    # double rim joists z = 1220..1460
    for sy in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rim_south_{sy}", W, 50, RIM_H), y=sy * 1475, z=RIM_Z), *POST_C_W))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rim_west_{sx}", 50, W - 100, RIM_H), x=sx * 1475, z=RIM_Z), *POST_C_W))
    # inner joists spanning between the X rims
    for j, jx in enumerate((-1200, -600, 0, 600, 1200)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"joist_{j}", 50, W - 100, RIM_H), x=jx, z=RIM_Z), *POST_C_W))

    # slatted deck surface, top flush at z=1500
    for k in range(15):
        yc = -1400 + 200 * k
        parts.append(s3d.material(
            s3d.at(s3d.box(f"deck_plank_{k}", W, 186, DECK_T), y=yc, z=H - DECK_T), *DECK))

    return s3d.assembly("c12_porch_deck_high_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_porch_deck_high_3x3.glb")
