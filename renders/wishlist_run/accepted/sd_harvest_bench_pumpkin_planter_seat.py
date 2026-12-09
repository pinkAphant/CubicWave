"""Planter-box harvest bench with mums and pumpkins."""
import sand3d as s3d

PINE = ("pine", "#7D5432")
OAK = ("oak", "#634024")
LEAF = ("leaf", "#D88C24")
PUMPKIN = ("plastic", "#E66A1E")


def build():
    parts = []
    for side, cx in (("left", -650), ("right", 650)):
        box = s3d.at(s3d.material(s3d.box(f"planter_box_{side}", 350, 540, 420), *PINE), x=cx, z=0)
        parts.append(box)
        for i, y in enumerate((-150, 0, 150)):
            parts.append(s3d.at(s3d.material(s3d.box(f"mum_leaf_{side}_{i}", 180, 120, 100), *LEAF), x=cx, y=y, z=420))
        parts.append(s3d.at(s3d.material(s3d.box(f"pumpkin_{side}", 220, 220, 220), *PUMPKIN), x=cx, z=520))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_slat_{i}", 950, 105, 40), *OAK), y=-165 + i * 110, z=420))
    return s3d.assembly("sd_harvest_bench_pumpkin_planter_seat", *parts)
