"""Freestanding Gothic pipe-organ facade screen with 21 brass and steel pipes."""
import sand3d as s3d

OAK = ("oak", "#3B251B")
BRASS = ("brass", "#C4963C")
STEEL = ("steel", "#5A626B")

WIDTH = 1800
DEPTH = 420


def build():
    parts = []
    # Stepped Gothic chest base (1800 x 420 x 680)
    plinth = s3d.at(s3d.material(s3d.box("chest_plinth", WIDTH, DEPTH, 120), *OAK), z=0)
    chest = s3d.at(s3d.material(s3d.box("chest_body", WIDTH - 80, DEPTH - 40, 560), *OAK), z=120)
    parts.extend([plinth, chest])

    # 21 towering organ pipes (z = 680..2350)
    with s3d.facets(8):
        for i in range(21):
            x_pos = -760 + i * 76
            # Symmetric cathedral arch: center pipes tallest, outer pipes shortest
            dist = abs(i - 10)
            if dist <= 3:
                h = 1670
                mat = BRASS
            elif dist <= 7:
                h = 1420
                mat = BRASS
            else:
                h = 1180
                mat = STEEL
            pipe = s3d.at(s3d.material(s3d.cylinder(f"organ_pipe_{i}", 56, h), *mat), x=x_pos, y=0, z=680)
            mouth = s3d.at(s3d.material(s3d.box(f"pipe_mouth_{i}", 40, 20, 60), *OAK), x=x_pos, y=-28, z=720)
            parts.extend([pipe, mouth])

    # Pointed arch crown spire (z = 2250..2350)
    crown = s3d.at(s3d.material(s3d.wedge("arch_spire", 360, 120, 100), *OAK), z=2250)
    parts.append(crown)

    return s3d.assembly("sd_haunted_pipe_organ_cathedral_pipe_backdrop", *parts)
