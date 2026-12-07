"""smash_cinderblock_stack_pyramid — 1240x440x600 mm stacked cluster of nine hollow two-core concrete cinderblocks.

Bottom course of six blocks (3 x 2 at z=0..200), second course of two blocks rotated 90 deg
bridging both rows (z=200..400), and one crooked top block yawed 12 deg (z=400..600).
Every block shows honest vertical hollow cores. Heavy smashable dynamic prop (144 kg).
"""
import sand3d as s3d

BLK_W, BLK_D, BLK_H = 413, 190, 200
CORE_W, CORE_D = 120, 130

CONCRETE = ("concrete", "#8d9094")
CONCRETE_D = ("concrete", "#7f8286")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "block_b1",
    "mass_kg": {"block_b1": 144.0},
    "root_extras": {"propRole": "smash_cinderblock_stack", "socketType": "prop", "contactDots": []},
}


def block(name, mat):
    b = s3d.box(name, BLK_W, BLK_D, BLK_H)
    for i, xc in enumerate((-100, 100)):
        b = s3d.cut(b, s3d.at(s3d.box(f"{name}_coretool_{i}", CORE_W, CORE_D, BLK_H + 20), x=xc, z=-10))
    return s3d.material(b, *mat)


def build():
    parts = []
    # bottom course: two rows of three, touching within each row
    n = 0
    for yc in (-125, 125):
        for xc in (-BLK_W, 0, BLK_W):
            n += 1
            parts.append(s3d.at(block(f"block_b{n}", CONCRETE if n % 2 else CONCRETE_D), x=xc, y=yc, z=0))
    # second course: two blocks rotated 90 deg, bridging both rows
    for i, xc in enumerate((-95, 95)):
        parts.append(s3d.at(block(f"block_m{i}", CONCRETE_D if i else CONCRETE),
                            x=xc, y=0, z=BLK_H, rz=90))
    # crooked top block
    parts.append(s3d.at(block("block_top", CONCRETE), x=0, y=0, z=2 * BLK_H, rz=12))
    return s3d.assembly("smash_cinderblock_stack_pyramid", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/smash_cinderblock_stack_pyramid.glb")
