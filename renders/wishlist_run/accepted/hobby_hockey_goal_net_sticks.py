"""Street hockey steel goal frame with nylon mesh and crossed sticks."""
import sand3d as s3d

FRAME = ("painted_metal", "#D42626")
NET = ("fabric", "#F4F4F0")
OAK = ("oak", "#B58352")
PUCK = ("plastic", "#1E2024")


def build():
    parts = []
    # Painted metal tubular goal frame (1380 x 680 x 1080)
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 48, 48, 1080), *FRAME), x=-666, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 48, 48, 1080), *FRAME), x=666, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 1380, 48, 48), *FRAME), x=0, y=0, z=1032))
    parts.append(s3d.at(s3d.material(s3d.box("back_bar", 1332, 40, 40), *FRAME), x=0, y=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_strut_l", 36, 320, 36), *FRAME), x=-666, y=160, z=1044))
    parts.append(s3d.at(s3d.material(s3d.box("back_strut_r", 36, 320, 36), *FRAME), x=666, y=160, z=1044))
    # Nylon mesh netting panels
    parts.append(s3d.at(s3d.material(s3d.box("net_back", 1284, 16, 1020), *NET), x=0, y=320, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("net_side_l", 16, 296, 1020), *NET), x=-666, y=160, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("net_side_r", 16, 296, 1020), *NET), x=666, y=160, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("net_top", 1284, 296, 16), *NET), x=0, y=160, z=1064))
    # Two crossed oak sticks and a puck in front of the goal
    parts.append(s3d.at(s3d.material(s3d.box("stick_1", 26, 26, 920), *OAK), x=-180, y=-120, z=0, ry=18))
    parts.append(s3d.at(s3d.material(s3d.box("stick_2", 26, 26, 920), *OAK), x=180, y=-120, z=0, ry=-18))
    parts.append(s3d.at(s3d.material(s3d.box("stick_blade_1", 180, 36, 26), *PUCK), x=-260, y=-120, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stick_blade_2", 180, 36, 26), *PUCK), x=260, y=-120, z=0))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("puck", 76, 26), *PUCK), x=0, y=-220, z=0))
    return s3d.assembly("hobby_hockey_goal_net_sticks", *parts)
