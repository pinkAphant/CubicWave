"""1980x4420x1140 mm 1980s wedge-profile supercar seated at z=0."""
import sand3d as s3d

WIDTH = 1980
DEPTH = 4420
HEIGHT = 1140

BODY_MAT = ("painted_metal", "#F2ECE4")
TRIM_MAT = ("painted_metal", "#282A2E")
TIRE_MAT = ("rubber", "#1D1F22")
RIM_MAT = ("painted_metal", "#D8B242")
GLASS_MAT = ("glass", "#9AC4D8")
LIGHT_MAT = ("light", "#FFE8A0")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Four wide tires seated at z=0 + deep-dish gold rims
    with s3d.facets(14):
        for i, (sx, wy, tw) in enumerate(((-1, -1380, 240), (1, -1380, 240), (-1, 1340, 310), (1, 1340, 310))):
            tx = sx * (WIDTH // 2 - tw // 2)
            tire = s3d.at(s3d.material(s3d.cylinder("tire_%d" % i, 640, tw), *TIRE_MAT), x=tx - tw // 2, y=wy, z=320, ry=90)
            rim = s3d.at(s3d.material(s3d.cylinder("rim_%d" % i, 430, tw - 8), *RIM_MAT), x=tx - (tw - 8) // 2, y=wy, z=320, ry=90)
            parts.extend([tire, rim])

        # Twin chrome exhaust tips at rear (+Y)
        for i, sx in enumerate((-1, 1)):
            ex = s3d.at(s3d.material(s3d.tube("exhaust_tip_%d" % i, 86, 62, 160), *CHROME), x=sx * 540, y=2130, z=220, rx=90)
            parts.append(ex)

    # Underbody chassis + sharp wedge nose cone + rear deck
    chassis = s3d.at(s3d.material(s3d.box("underbody_chassis", 1740, 4120, 180), *TRIM_MAT), z=160)
    nose_wedge = s3d.at(s3d.material(s3d.wedge("nose_wedge", 1860, 1480, 360, top=180), *BODY_MAT), y=-1470, z=240)
    rear_deck = s3d.at(s3d.material(s3d.chamfer(s3d.box("rear_engine_deck", 1900, 1460, 480), 24), *BODY_MAT), y=1480, z=240)
    cabin = s3d.at(s3d.material(s3d.wedge("cockpit_canopy", 1560, 1620, 372, top=920), *GLASS_MAT), y=120, z=720)
    roof = s3d.at(s3d.material(s3d.box("roof_panel", 1480, 920, 48), *BODY_MAT), y=240, z=1092)
    parts.extend([chassis, nose_wedge, rear_deck, cabin, roof])

    # Louvered rear deck slats + pop-up headlight pods
    for i in range(4):
        louver = s3d.at(s3d.material(s3d.box("rear_louver_%d" % i, 1280, 90, 26), *TRIM_MAT), y=1080 + i * 210, z=720)
        parts.append(louver)

    for i, sx in enumerate((-1, 1)):
        pod = s3d.at(s3d.material(s3d.box("popup_pod_%d" % i, 260, 180, 110), *BODY_MAT), x=sx * 640, y=-1880, z=340)
        lens = s3d.at(s3d.material(s3d.box("headlight_lens_%d" % i, 220, 24, 80), *LIGHT_MAT), x=sx * 640, y=-1970, z=355)
        parts.extend([pod, lens])

    # Articulated left and right scissor/swing doors with side strake intakes
    for side, sx, jname in (("l", -1, "door_l_hinge"), ("r", 1, "door_r_hinge")):
        door_skin = s3d.at(s3d.material(s3d.chamfer(s3d.box("door_skin_%s" % side, 120, 1340, 460), 16), *BODY_MAT), x=sx * 890, y=-80, z=260)
        strake = s3d.at(s3d.material(s3d.box("side_strake_%s" % side, 36, 760, 140), *TRIM_MAT), x=sx * 940, y=140, z=420)
        door_grp = s3d.group("door_%s_group" % side, door_skin, strake)
        s3d.joint(
            jname,
            door_grp,
            on=s3d.bbox(chassis, "%sX-Y" % ("-" if sx < 0 else "+")),
            kind="revolute",
            axis="Z",
            range=(0, 68),
        )
        parts.append(door_grp)

    return s3d.assembly("roadtrip_vice_wedge_supercar", *parts)
