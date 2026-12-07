"""Industrial emergency safety drench shower and eyewash stanchion."""
import sand3d as s3d

GREEN = ("painted_metal", "#248844")
YELLOW = ("glossy_plastic", "#F0C418")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    treadle_arm = s3d.at(s3d.material(s3d.box("foot_treadle_arm", 340, 680, 16), *GREEN), x=-170, z=0)
    treadle_pad = s3d.at(s3d.material(s3d.box("foot_treadle_pad", 120, 160, 18), *YELLOW), x=40, z=16)
    parts.extend([treadle_arm, treadle_pad])

    with s3d.facets(12):
        flange = s3d.at(s3d.material(s3d.cylinder("floor_flange", 260, 20), *GREEN), x=-210, z=12)
        supply_pipe = s3d.at(s3d.material(s3d.cylinder("vertical_supply_pipe", 54, 2268), *GREEN), x=-210, z=32)
        parts.extend([flange, supply_pipe])

    eyewash_arm = s3d.at(s3d.material(s3d.box("eyewash_support_arm", 190, 44, 44), *GREEN), x=-115, z=1020)
    with s3d.facets(12):
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("eyewash_bowl", 310, 90), *YELLOW), x=-20, z=1030)
        bowl_cav = s3d.at(s3d.cylinder("eyewash_cavity", 274, 80), x=-20, z=1050)
        bowl = s3d.cut(bowl_outer, bowl_cav)
        spray_l = s3d.at(s3d.material(s3d.cylinder("spray_head_l", 26, 86), *CHROME), x=-70, y=-44, z=1044)
        spray_r = s3d.at(s3d.material(s3d.cylinder("spray_head_r", 26, 86), *CHROME), x=-70, y=44, z=1044)
        parts.extend([eyewash_arm, bowl, spray_l, spray_r])

    push_paddle = s3d.at(s3d.material(s3d.box("hand_push_paddle", 70, 90, 24), *YELLOW), x=140, z=1120)
    gooseneck = s3d.at(s3d.material(s3d.box("overhead_gooseneck", 430, 54, 54), *GREEN), x=-15, z=2266)
    with s3d.facets(12):
        showerhead = s3d.at(
            s3d.material(s3d.cone("drench_showerhead", 240, 110, d2=60), *YELLOW),
            x=220, z=2160,
        )
        parts.extend([push_paddle, gooseneck, showerhead])

    pull_rod = s3d.at(s3d.material(s3d.box("pull_rod_shaft", 14, 14, 524), *YELLOW), x=40, z=1746)
    pull_handle = s3d.at(s3d.material(s3d.box("pull_triangle_handle", 16, 120, 24), *YELLOW), x=40, z=1722)
    parts.extend([pull_rod, pull_handle])

    return s3d.assembly("ind_eyewash_safety_shower", *parts)
