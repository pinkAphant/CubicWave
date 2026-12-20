"""Stylized oak easel display cradle holding a brass groundbreaking spade."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
BRASS = ("brass", "#E8C038")
STEEL = ("brushed_steel", "#C6CDD2")


def build():
    parts = []
    # Oak easel display cradle (580 x 480 x 1280 mm)
    for side, sx in [("left", -260), ("right", 260)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_leg_{side}", 44, 44, 1240), *OAK), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_crossbar", 580, 44, 44), *OAK), x=0, y=0, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("easel_cradle_shelf", 580, 140, 44), *OAK), x=0, y=0, z=240))

    # Ceremonial brass spade blade & socket
    with s3d.facets(12):
        blade = s3d.at(s3d.material(s3d.box("spade_blade", 180, 24, 260), *BRASS), x=0, y=-40, z=284)
        socket = s3d.at(s3d.material(s3d.cylinder("spade_socket", 44, 160), *BRASS), x=0, y=-40, z=544)
        shaft = s3d.at(s3d.material(s3d.cylinder("spade_shaft", 36, 520), *OAK), x=0, y=-40, z=704)
        grip = s3d.at(s3d.material(s3d.torus("spade_d_grip", 110, 24), *BRASS), x=0, y=-40, z=1224, rx=90)
        parts.extend([blade, socket, shaft, grip])

    return s3d.assembly("ev_ceremony_props_gold_shovel_stand", *parts)
