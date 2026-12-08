"""Rigid-heddle wooden weaving loom with half-woven striped tapestry."""
import sand3d as s3d

OAK = ("oak", "#B58352")
RED = ("fabric", "#D42626")
WHITE = ("fabric", "#F4F4F0")
BLUE = ("fabric", "#2A68C8")


def build():
    parts = []
    # Four oak corner posts (40x40x160)
    for name, x, y in [
        ("post_fl", -210, -170),
        ("post_fr", 210, -170),
        ("post_bl", -210, 170),
        ("post_br", 210, 170),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 40, 40, 160), *OAK), x=x, y=y, z=0))

    # Top and bottom side rails
    for z_rail, tag in [(20, "bot"), (120, "top")]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_l_{tag}", 24, 300, 24), *OAK), x=-210, z=z_rail))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_r_{tag}", 24, 300, 24), *OAK), x=210, z=z_rail))

    # Front and back crossbeams
    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 380, 24, 24), *OAK), y=-170, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 380, 24, 24), *OAK), y=170, z=120))

    # Slotted heddle bar across middle
    parts.append(s3d.at(s3d.material(s3d.box("heddle_bar", 380, 16, 16), *OAK), y=20, z=130))

    # Half-woven striped tapestry cloth
    parts.append(s3d.at(s3d.material(s3d.box("woven_cloth", 360, 260, 12), *RED), z=124))
    for i, sx in enumerate([-120, -40, 40, 120]):
        parts.append(s3d.at(s3d.material(s3d.box(f"weft_stripe_{i}", 24, 260, 14), *(WHITE if i % 2 == 0 else BLUE)), x=sx, z=124))

    # Two wooden boat shuttles resting on front beam
    for i, sx in enumerate([-90, 90]):
        parts.append(s3d.at(s3d.material(s3d.box(f"shuttle_{i}", 70, 18, 14), *OAK), x=sx, y=-170, z=144))

    return s3d.assembly("hobby_tabletop_loom_weaving", *parts)
