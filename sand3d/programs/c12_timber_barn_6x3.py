"""C12 timber barn, 6x3 m (two cells): oak post frame on a concrete slab, pine plank
cladding with a 1.5 m bay door, gable boards, 3-4-5 pitched bark roof with ridge beam."""
import math

import sand3d as s3d

X, Y = 6000, 3000
SLAB_H = 200
POST = 300
POST_H = 2600            # posts: 200..2800
BEAM_H = 180             # top beams: 2800..2980
ROOF_BASE = SLAB_H + POST_H + BEAM_H      # 2980
RUN, RISE, SLOPE = 1500, 1125, 1875
RIDGE_Z = ROOF_BASE + RISE                # 3980
POST_XS = (-2700, -900, 900, 2700)
DOOR_W, DOOR_H, DOOR_X = 1500, 2200, 1800  # bay between posts at 900 and 2700
PLANK_T = 60


def build():
    parts = []
    slab = s3d.material(s3d.box("foundation_slab", X, Y, SLAB_H), "concrete")
    parts.append(s3d.at(slab, z=0))

    for i, x in enumerate(POST_XS):
        for side, y in (("front", -1200), ("back", 1200)):
            post = s3d.material(s3d.box(f"post_{side}_{i}", POST, POST, POST_H), "oak")
            parts.append(s3d.at(post, x=x, y=y, z=SLAB_H))
    for side, y in (("front", -1200), ("back", 1200)):
        beam = s3d.material(s3d.box(f"top_beam_{side}", 5700, POST, BEAM_H), "walnut")
        parts.append(s3d.at(beam, y=y, z=SLAB_H + POST_H))

    # plank cladding between the posts, 2.2 m tall
    front = s3d.material(s3d.box("front_planks", 5400, PLANK_T, DOOR_H), "pine")
    front = s3d.cut(s3d.at(front, y=-1230, z=SLAB_H), s3d.at(s3d.box("door_tool", DOOR_W, 400, DOOR_H), x=DOOR_X, y=-1230, z=SLAB_H))
    parts.append(front)
    back = s3d.material(s3d.box("back_planks", 5400, PLANK_T, DOOR_H), "pine")
    parts.append(s3d.at(back, y=1230, z=SLAB_H))
    for side, x in (("left", -2820), ("right", 2820)):
        planks = s3d.material(s3d.box(f"{side}_planks", PLANK_T, 2400, DOOR_H), "pine")
        parts.append(s3d.at(planks, x=x, y=0, z=SLAB_H))

    # gable boards on the end walls, shortened to the roof line
    for k in range(5):
        z = ROOF_BASE + k * 200
        half = RUN * (1 - (z + 200 - ROOF_BASE) / RISE)
        length = int(2 * half) // 2 * 2
        for side, x in (("left", -2820), ("right", 2820)):
            board = s3d.material(s3d.box(f"{side}_gable_board_{k}", PLANK_T, length, 200), "pine")
            parts.append(s3d.at(board, x=x, y=0, z=z))

    pitch = math.degrees(math.atan2(RISE, RUN))
    for side, sy, rx in (("north", -1, pitch), ("south", 1, -pitch)):
        panel = s3d.material(s3d.box(f"roof_panel_{side}", X, SLOPE, 80), "bark")
        parts.append(s3d.at(panel, y=sy * 702, z=RIDGE_Z - RISE / 2, rx=rx))
    with s3d.facets(8):
        ridge = s3d.material(s3d.cylinder("ridge_beam", 240, X), "walnut")
        parts.append(s3d.at(ridge, ry=90, x=-X / 2, y=0, z=RIDGE_Z))

    return s3d.assembly("c12_timber_barn_6x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_timber_barn_6x3.glb")
