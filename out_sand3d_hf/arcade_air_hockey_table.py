"""Commercial illuminated arcade air hockey table seated at z=0 (1240x2240x1520 mm)."""
import sand3d as s3d

DARK = ("painted_metal", "#282D34")
WHITE = ("glossy_plastic", "#F2F6F8")
ALU = ("aluminium", "#C6CED4")
RED = ("plastic", "#D62E28")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    for i, (lx, ly) in enumerate(((-500, -1000), (500, -1000), (-500, 1000), (500, 1000))):
        leg = s3d.at(s3d.material(s3d.box("pedestal_leg_%d" % i, 160, 160, 700), *DARK), x=lx, y=ly, z=0)
        parts.append(leg)
    apron = s3d.at(s3d.material(s3d.box("table_apron", 1240, 2240, 120), *DARK), z=700)
    parts.append(apron)
    play = s3d.at(s3d.material(s3d.box("playfield", 1080, 2120, 60), *WHITE), z=820)
    parts.append(play)
    # Center line + face-off circle
    line = s3d.at(s3d.material(s3d.box("center_line", 1080, 24, 8), *RED), z=880)
    parts.append(line)
    with s3d.facets(10):
        circle = s3d.at(s3d.material(s3d.torus("center_circle", 480, 24), *RED), z=874)
    parts.append(circle)
    # Rebound rails (end rails get real cut goal slots)
    rail_l = s3d.at(s3d.material(s3d.box("rail_l", 80, 2240, 190), *ALU), x=-580, z=820)
    rail_r = s3d.at(s3d.material(s3d.box("rail_r", 80, 2240, 190), *ALU), x=580, z=820)
    rail_f = s3d.at(s3d.material(s3d.box("rail_f", 1080, 80, 194), *ALU), y=-1040, z=816)
    rail_b = s3d.at(s3d.material(s3d.box("rail_b", 1080, 80, 194), *ALU), y=1040, z=816)
    for i, ry in enumerate((-1040, 1040)):
        slot = s3d.at(s3d.box("goal_slot_%d" % i, 360, 120, 120), y=ry, z=840)
        play = s3d.cut(play, s3d.at(s3d.box("play_slot_%d" % i, 320, 120, 60), y=ry, z=820))
        if ry < 0:
            rail_f = s3d.cut(rail_f, slot)
        else:
            rail_b = s3d.cut(rail_b, slot)
    parts += [rail_l, rail_r, rail_f, rail_b]
    # Arched overhead LED scoreboard bridge
    for sx in (-580, 580):
        post = s3d.at(s3d.material(s3d.box("bridge_post", 70, 120, 410), *ALU), x=sx, z=1010)
        parts.append(post)
    beam = s3d.at(s3d.material(s3d.box("scoreboard_bridge", 1240, 120, 100), *ALU), z=1420)
    digits = s3d.at(s3d.material(s3d.box("score_digits", 700, 20, 60), *LIGHT), y=-60, z=1440)
    parts += [beam, digits]
    # Mallets and puck
    for i, (mx, my) in enumerate(((-260, -420), (260, 420))):
        with s3d.facets(10):
            mallet = s3d.at(s3d.material(s3d.cylinder("mallet_%d" % i, 120, 50), *RED), x=mx, y=my, z=880)
        knob = s3d.at(s3d.material(s3d.cylinder("mallet_knob_%d" % i, 50, 60), *RED), x=mx, y=my, z=930)
        parts += [mallet, knob]
    puck = s3d.at(s3d.material(s3d.cylinder("puck", 90, 30), *DARK), x=220, y=300, z=880)
    parts.append(puck)
    return s3d.assembly("arcade_air_hockey_table", *parts)
