"""Stylized low-poly motorsports victory stand with arched sponsor wall."""
import sand3d as s3d

CONCRETE = ("concrete", "#D4D0C6")
RED_METAL = ("painted_metal", "#C82820")
GOLD = ("brass", "#E0B43E")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # 3-tier motorsports victory stand (2600 x 1250 x 2650)
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 2600, 1250, 120), *CONCRETE), x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("step_1st", 760, 620, 320), *CONCRETE), x=0, y=-120, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("step_2nd", 620, 580, 200), *CONCRETE), x=-720, y=-80, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("step_3rd", 620, 580, 120), *CONCRETE), x=720, y=-80, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_l", 180, 220, 2100), *RED_METAL), x=-1120, y=440, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_r", 180, 220, 2100), *RED_METAL), x=1120, y=440, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("arch_lintel", 2600, 240, 430), *RED_METAL), x=0, y=440, z=2220))
    parts.append(s3d.at(s3d.material(s3d.box("sponsor_board", 1860, 60, 1100), *DARK), x=0, y=440, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("gold_trim", 1920, 70, 80), *GOLD), x=0, y=440, z=2140))
    return s3d.assembly("ev_podium_racetrack_arch_podium", *parts)
