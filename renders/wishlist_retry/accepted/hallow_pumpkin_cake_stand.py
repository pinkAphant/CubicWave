import sand3d as s3d

OAK = ("oak", "#5c3a21")
ORANGE = ("ceramic", "#ea580c")
BLACK = ("plastic", "#1e2226")
WHITE = ("plastic", "#f5f5f0")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_stand_foot", 130, 20), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_stand_vine_pedestal", 48, 100), *OAK), z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_stand_platter", 290, 20), *ORANGE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_lower_layer", 220, 45), *BLACK), z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cake_upper_layer", 160, 40), *BLACK), z=185))
        parts.append(s3d.at(s3d.material(s3d.cylinder("web_icing", 164, 10), *WHITE), z=225))
        parts.append(s3d.at(s3d.material(s3d.box("cake_vine_stem", 18, 18, 10), *OAK), z=230))
    parts.append(s3d.at(s3d.material(s3d.box("cake_vine_leaf", 48, 24, 10), *OAK), x=28, z=230))
    return s3d.assembly("hallow_pumpkin_cake_stand", *parts)
