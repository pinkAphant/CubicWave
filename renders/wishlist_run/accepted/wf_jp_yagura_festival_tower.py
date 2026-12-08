"""Two-tier timber bon-odori yagura drum tower with bunting and taiko platform."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
RED = ("fabric", "#D62424")
WHITE = ("fabric", "#F2EFE6")
DARK = ("oak", "#5A3A20")

W, D, H = 2200, 2200, 2850


def build():
    parts = []
    # Braced pine scaffolding base (2200 x 2200 x 1400)
    for sx in (-1020, 1020):
        for sy in (-1020, 1020):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 120, 120, 1400), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_front", 2040, 80, 80), *PINE), y=-1020, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("tie_back", 2040, 80, 80), *PINE), y=1020, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("tie_left", 80, 2040, 80), *PINE), x=-1020, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("tie_right", 80, 2040, 80), *PINE), x=1020, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("lower_deck", 2200, 2200, 80), *PINE), z=1320))

    # Upper tier posts + red-and-white striped bunting roof (z=1400..2850)
    for sx in (-920, 920):
        for sy in (-920, 920):
            parts.append(s3d.at(s3d.material(s3d.box(f"upper_post_{sx}_{sy}", 100, 100, 950), *PINE), x=sx, y=sy, z=1400))

    # Top taiko platform deck
    parts.append(s3d.at(s3d.material(s3d.box("taiko_deck", 2100, 2100, 80), *DARK), z=2350))

    # Striped bunting roof tiers
    for i in range(6):
        mat = RED if i % 2 == 0 else WHITE
        parts.append(s3d.at(s3d.material(s3d.box(f"bunting_{i}", 2200, 2200, 60), *mat), z=2430 + i * 60))

    return s3d.assembly("wf_jp_yagura_festival_tower", *parts)
