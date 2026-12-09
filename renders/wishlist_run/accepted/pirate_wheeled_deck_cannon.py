"""Wheeled Oak Deck Cannon 860x1480x880 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
STEEL = ("steel", "#2E3238")
BRASS = ("brass", "#D8A84E")
IRON = ("steel", "#23262A")


def build():
    parts = []
    # Four-truck oak naval carriage seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            with s3d.facets(8):
                wh = s3d.at(s3d.cylinder(f"truck_{sx}_{sy}", 180, 64), x=sx * 240 - 32, y=sy * 320, z=90, ry=90)
                parts.append(s3d.material(wh, *OAK))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"carriage_rail_{sx}", 70, 760, 140), *OAK), x=sx * 210, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("carriage_trunnion", 480, 420, 180), *OAK), z=280))

    with s3d.facets(12):
        barrel = s3d.at(s3d.cone("cannon_barrel", 240, 1180, d2=130), x=0, y=620, z=520, rx=90)
        breech = s3d.at(s3d.sphere("cascabel_knob", 140), y=-620, z=520)
        parts.extend([s3d.material(barrel, *STEEL), s3d.material(breech, *BRASS)])
    return s3d.assembly("pirate_wheeled_deck_cannon", *parts)
