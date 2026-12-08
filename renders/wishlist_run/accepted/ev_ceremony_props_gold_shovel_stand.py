"""Stylized oak easel cradle holding a ceremonial brass groundbreaking spade."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
BRASS = ("brass", "#E8C038")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Oak easel cradle seated at z=0 (580 x 480 x 1280)
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_leg_{sx}", 44, 44, 1280), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_crossbar", 560, 40, 44), *OAK), y=180, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("easel_base", 580, 480, 44), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_shelf", 520, 120, 36), *OAK), y=-120, z=420))

    # Ceremonial brass spade blade & shaft
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.box("spade_blade", 180, 24, 260), *BRASS), x=40, y=-160, z=120))
        parts.append(s3d.at(s3d.material(s3d.box("spade_shaft", 36, 36, 760), *OAK), x=40, y=-160, z=380))
        parts.append(s3d.at(s3d.material(s3d.box("spade_dgrip", 120, 36, 120), *BRASS), x=40, y=-160, z=1140))

    return s3d.assembly("ev_ceremony_props_gold_shovel_stand", *parts)
