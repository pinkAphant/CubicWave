"""Iconic glossy red mechanic rolling tool chest and top box seated at z=0 (860x520x1340 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#CC2420")
RUBBER = ("rubber", "#17191C")
ALU = ("aluminium", "#D0D6DC")
CHROME = ("chrome", "#C8D0D6")
BLACK = ("painted_metal", "#14161A")


def build():
    parts = []
    # 4 swivel casters (d=120)
    with s3d.facets(10):
        for i, (cx, cy) in enumerate(((-350, -180), (350, -180), (-350, 180), (350, 180))):
            wheel = s3d.at(s3d.material(s3d.cylinder("caster_%d" % i, 120, 60), *RUBBER), ry=90, x=cx, y=cy, z=60)
            parts.append(wheel)
    # Roll cabinet (y +-238) with deeply hollowed front drawer bay
    cab = s3d.at(s3d.material(s3d.box("roll_cabinet", 860, 476, 900), *RED), z=60)
    cab = s3d.cut(cab, s3d.at(s3d.box("drawer_bay", 780, 610, 760), y=100, z=140))
    parts.append(cab)
    # 4 real sliding tool drawers with brushed aluminium lip pulls
    for i in range(4):
        dz = 160 + i * 190
        drawer = s3d.material(s3d.box("tool_drawer_%d" % (i + 1), 760, 360, 150), *BLACK)
        drawer = s3d.at(drawer, y=-96, z=dz)
        lip = s3d.at(s3d.material(s3d.box("drawer_lip_%d" % (i + 1), 500, 12, 36), *ALU), y=-274, z=dz + 57)
        grp = s3d.group("tool_drawer_%d_grp" % (i + 1), drawer, lip)
        s3d.joint("tool_drawer_%d" % (i + 1), grp, on=s3d.bbox(cab, "-Y-Z"), kind="prismatic", axis="-Y", range=(0, 360))
        parts.append(grp)
    # Top tool box with recessed socket compartment
    topbox = s3d.at(s3d.material(s3d.box("top_box", 860, 476, 260), *RED), z=960)
    topbox = s3d.cut(topbox, s3d.at(s3d.box("socket_compartment", 700, 300, 130), z=1030))
    parts.append(topbox)
    # Hinged lid with chrome lift handle reaching z=1340
    lid = s3d.at(s3d.material(s3d.box("chest_top_lid", 860, 476, 60), *RED), z=1220)
    hp_l = s3d.at(s3d.material(s3d.box("lid_handle_post_l", 30, 30, 45), *CHROME), x=-120, z=1280)
    hp_r = s3d.at(s3d.material(s3d.box("lid_handle_post_r", 30, 30, 45), *CHROME), x=120, z=1280)
    grip = s3d.at(s3d.material(s3d.cylinder("lid_handle_grip", 30, 270), *CHROME), ry=90, x=-135, z=1325)
    lid = s3d.join(lid, hp_l, hp_r, grip)
    s3d.joint("chest_top_lid", lid, on=s3d.bbox(topbox, "+Y-Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid)
    # Tubular chrome push bar proud of the right side face (x=430 sets the width)
    for py in (-130, 130):
        arm = s3d.at(s3d.material(s3d.cylinder("push_bar_arm", 36, 80), *CHROME), ry=90, x=330, y=py, z=880)
        parts.append(arm)
    bar = s3d.at(s3d.material(s3d.cylinder("push_bar", 40, 380), *CHROME), rx=90, x=410, y=240, z=880)
    parts.append(bar)
    return s3d.assembly("garage_tool_chest_rolling", *parts)
