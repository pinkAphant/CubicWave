"""sd_haunted_pipe_organ_cathedral_pipe_backdrop — 1800x420x2350 mm freestanding pipe-organ facade screen.

Stepped Gothic oak chest base supporting 21 towering brass and steel organ pipes
(s3d.facets(8)) framed by pointed arches.
"""
import sand3d as s3d

OAK = ("oak", "#3B251B")
BRASS = ("brass", "#C4963C")
STEEL = ("steel", "#5A626B")

WIDTH = 1800
DEPTH = 420


def build():
    parts = []
    # stepped Gothic chest base
    parts.append(s3d.material(s3d.box("chest_base", WIDTH, DEPTH, 220), *OAK))
    parts.append(s3d.at(s3d.material(s3d.box("chest_step", WIDTH - 120, DEPTH - 60, 160), *OAK), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chest_crown", WIDTH - 240, DEPTH - 120, 120), *OAK), z=380))

    # 21 towering organ pipes in 3 staggered ranks
    with s3d.facets(8):
        for i in range(21):
            x = -760 + i * 76
            rank = i % 3
            h = 1500 + (i % 7) * 90 + rank * 60
            y = -120 + rank * 120
            mat = BRASS if i % 2 == 0 else STEEL
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"organ_pipe_{i}", 60, h), *mat), x=x, y=y, z=500))

    # pointed arch frame: twin columns + pointed crown
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_column_{sx}", 120, 120, 1700), *OAK), x=sx * (WIDTH / 2 - 60), z=500))
    parts.append(s3d.at(s3d.material(s3d.box("arch_lintel", WIDTH, 120, 100), *OAK), z=2150))
    parts.append(s3d.at(s3d.material(s3d.wedge("arch_point", 400, 120, 100), *OAK), z=2250))

    return s3d.assembly("sd_haunted_pipe_organ_cathedral_pipe_backdrop", *parts)
