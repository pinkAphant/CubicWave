"""Cheeky roadside auto-lot miniature Liberty spoof statue at z=0 (1600x1600x4200mm)."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9D9990")
VERDIGRIS = ("glossy_plastic", "#4AA894")
CHROME = ("chrome", "#D8E0E6")
BEACON = ("light", "#FF8C30")


def build():
    with s3d.facets(12):
        plinth = s3d.at(s3d.material(s3d.cylinder("concrete_drum_plinth", 1600, 1100), *CONCRETE), x=0, y=0, z=0)
    with s3d.facets(8):
        robe = s3d.at(s3d.material(s3d.cone("verdigris_robe", 1040, 1750, d2=560), *VERDIGRIS), x=0, y=0, z=1100)
        head = s3d.at(s3d.material(s3d.cylinder("statue_head", 360, 380), *VERDIGRIS), x=0, y=0, z=2850)

    parts = [plinth, robe, head]
    for i in range(7):
        ang = math.radians(-60 + i * 20)
        sx = 140 * math.sin(ang)
        sz = 3020 + 100 * math.cos(ang)
        parts.append(s3d.at(s3d.material(s3d.box(f"crown_ray_{i+1}", 40, 40, 280), *VERDIGRIS), x=sx, y=-60 + i * 6, z=sz, ry=math.degrees(ang)))

    # Left arm cradling oversized chrome mechanic wrench
    arm_l = s3d.at(s3d.material(s3d.box("left_arm", 160, 160, 620), *VERDIGRIS), x=-420, y=0, z=2200, ry=-18)
    wrench_shaft = s3d.at(s3d.material(s3d.box("chrome_wrench_shaft", 90, 60, 960), *CHROME), x=-520, y=-110, z=1900, ry=-10)
    wrench_jaw = s3d.at(s3d.material(s3d.box("chrome_wrench_jaw", 220, 70, 160), *CHROME), x=-590, y=-110, z=2800)

    # Right arm hoisting glowing beacon torch cone to z=4200
    arm_r = s3d.at(s3d.material(s3d.box("right_arm", 150, 150, 960), *VERDIGRIS), x=380, y=0, z=2650, ry=10)
    with s3d.facets(8):
        beacon = s3d.at(s3d.material(s3d.cone("beacon_torch_cone", 340, 620, d2=40), *BEACON), x=460, y=0, z=3580)

    parts.extend([arm_l, wrench_shaft, wrench_jaw, arm_r, beacon])
    return s3d.assembly("mon_liberty_spoof_roadside_mini", *parts)
