"""Funny Statue of Liberty spoof ('Lady Caffeine') on 6000x6000mm C12 plinth (h=11400mm)."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9D9990")
COPPER = ("copper", "#4F9A8A")
MARBLE = ("marble", "#EAE4D8")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#34393F")
AMBER = ("light", "#FFBF4D")


def build():
    parts = []
    # Stepped 8-facet concrete star-fort plinth (z=0..4200) hollowed on +Y for vestibule + door
    with s3d.facets(8):
        step_1 = s3d.at(s3d.material(s3d.cylinder("plinth_step_1", 6000, 1200), *CONCRETE), x=0, y=0, z=0)
        step_2 = s3d.at(s3d.material(s3d.cylinder("plinth_step_2", 4600, 1500), *CONCRETE), x=0, y=0, z=1200)
        ped_raw = s3d.cylinder("plinth_pedestal_raw", 3400, 1500)
        ped_cut = s3d.at(s3d.box("vestibule_cut", 1100, 900, 1300), x=0, y=1300, z=-10)
        ped_top = s3d.at(s3d.material(s3d.cut(ped_raw, ped_cut), *CONCRETE), x=0, y=0, z=2700)
        parts.extend([step_1, step_2, ped_top])

    # Hinged bronze-trimmed steel access door on +Y
    door_panel = s3d.at(s3d.material(s3d.box("pedestal_door_panel", 960, 60, 1240), *STEEL), x=0, y=1480, z=2720)
    door_trim = s3d.at(s3d.material(s3d.box("pedestal_door_trim", 820, 20, 1100), *BRASS), x=0, y=1512, z=2790)
    door_grp = s3d.group("pedestal_door_group", door_panel, door_trim)
    s3d.joint("pedestal_door_hinge", door_grp, on=s3d.bbox(ped_top, "+Y-Z"), kind="revolute", axis="Z", range=(0, 105))

    # Oxidized copper robed figure (z=4200..9800)
    with s3d.facets(8):
        robe = s3d.at(s3d.material(s3d.cone("copper_robe_torso", 2400, 4000, d2=1300), *COPPER), x=0, y=0, z=4200)
        head = s3d.at(s3d.material(s3d.cylinder("copper_head", 760, 860), *COPPER), x=0, y=0, z=8200)
    sash = s3d.at(s3d.material(s3d.wedge("draped_sash", 1400, 1200, 1360, top=600), *COPPER), x=40, y=-20, z=6800)

    # 7-spike sunburst copper crown rooted into head with 7 distinct Y offsets
    for i in range(7):
        ang = math.radians(-60 + i * 20)
        sx = 300 * math.sin(ang)
        sz = 8760 + 180 * math.cos(ang)
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_spike_{i+1}", 70, 70, 560), *COPPER), x=sx, y=-150 + i * 8, z=sz, ry=math.degrees(ang)))

    # Left arm cradling marble rulebook tablet
    arm_l = s3d.at(s3d.material(s3d.box("left_arm", 340, 340, 1400), *COPPER), x=-920, y=0, z=6800, ry=-20)
    tablet = s3d.at(s3d.material(s3d.box("marble_rulebook", 540, 200, 820), *MARBLE), x=-1120, y=-180, z=7000, rz=15)

    # Right arm raised high holding oversized brass coffee-mug torch + glowing amber flame to z=11400
    arm_r = s3d.at(s3d.material(s3d.box("right_arm_raised", 320, 320, 2200), *COPPER), x=820, y=0, z=7800, ry=10)
    with s3d.facets(10):
        mug_torch = s3d.at(s3d.material(s3d.cylinder("brass_coffee_mug_torch", 760, 780), *BRASS), x=980, y=0, z=9850)
        flame = s3d.at(s3d.material(s3d.cone("amber_steam_flame", 660, 800, d2=80), *AMBER), x=980, y=0, z=10600)
    mug_handle = s3d.at(s3d.material(s3d.box("mug_torch_handle", 220, 120, 480), *BRASS), x=1420, y=0, z=10000)

    parts.extend([robe, head, sash, arm_l, tablet, arm_r, mug_torch, mug_handle, flame])
    return s3d.assembly("mon_liberty_spoof_coffee_torch", *parts, door_grp)
