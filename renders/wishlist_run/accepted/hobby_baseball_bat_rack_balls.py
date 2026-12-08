"""Wooden dugout-style bat rack holding 4 baseball bats and 4 baseballs."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
ASH = ("birch", "#D9BA8C")
ALUM = ("aluminium", "#3A86FF")
LEATHER = ("leather", "#F6F4EC")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # Slotted oak rack (460 x 280 x 860)
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 460, 280, 36), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back", 460, 36, 824), *OAK), y=122, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("rack_front", 460, 36, 120), *OAK), y=-122, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("rack_div_l", 32, 208, 220), *OAK), x=-214, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("rack_div_r", 32, 208, 220), *OAK), x=214, z=36))

    # 4 baseball bats standing upright in slots (2 ash, 2 aluminium)
    with s3d.facets(8):
        for i, (mat, bx) in enumerate([(ASH, -140), (ASH, -50), (ALUM, 50), (ALUM, 140)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bat_barrel_{i}", 48, 620), *mat), x=bx, y=20, z=36))
            parts.append(s3d.at(s3d.material(s3d.cone(f"bat_taper_{i}", 48, 120, d2=28), *mat), x=bx, y=20, z=656))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bat_handle_{i}", 28, 84), *RUBBER), x=bx, y=20, z=776))

        # 4 baseballs resting in front trough
        for i, bx in enumerate([-135, -45, 45, 135]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"baseball_{i}", 72), *LEATHER), x=bx, y=-60, z=36))

    return s3d.assembly("hobby_baseball_bat_rack_balls", *parts)
