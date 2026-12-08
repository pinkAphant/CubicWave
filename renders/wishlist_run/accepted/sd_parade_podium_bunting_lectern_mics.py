"""Patriotic parade speaker's podium with bunting swags and dual gooseneck mics."""
import sand3d as s3d

OAK = ("oak", "#6E4728")
RED = ("fabric", "#D82228")
WHITE = ("fabric", "#F4F0EA")
BLUE = ("fabric", "#2452B8")
BRASS = ("brass", "#D4A23E")
STEEL = ("steel", "#24282E")

WIDTH = 780
DEPTH = 580
HEIGHT = 1240


def build():
    parts = []
    # Paneled oak lectern seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("lectern_plinth", WIDTH, DEPTH, 60), *OAK), z=0)
    pedestal = s3d.at(s3d.material(s3d.box("lectern_pedestal", 520, 380, 920), *OAK), z=60)
    parts.extend([plinth, pedestal])

    # Red front drape, white & blue bunting swags, brass seal
    drape = s3d.at(s3d.material(s3d.box("front_red_drape", 480, 24, 760), *RED), y=-202, z=80)
    parts.append(drape)

    with s3d.facets(8):
        seal = s3d.at(s3d.material(s3d.cylinder("brass_seal", 140, 24), *BRASS), y=-214, z=420, rx=90)
        parts.append(seal)

    for sx in (-160, 0, 160):
        swag = s3d.at(s3d.material(s3d.box(f"bunting_swag_{sx}", 120, 16, 120), *(WHITE if sx == 0 else BLUE)), x=sx, y=-220, z=680)
        parts.append(swag)

    # Angled reading desk top at z=1020..1080
    desk = s3d.at(s3d.material(s3d.box("reading_desk", 620, 440, 44), *OAK), z=1020, rx=-14)
    parts.append(desk)

    # Dual gooseneck microphones reaching z=1240
    with s3d.facets(6):
        for side, mx in [("left", -140), ("right", 140)]:
            stem = s3d.at(s3d.material(s3d.cylinder(f"mic_stem_{side}", 16, 180), *STEEL), x=mx, y=-120, z=1040, rx=-12)
            head = s3d.at(s3d.material(s3d.cylinder(f"mic_head_{side}", 34, 48), *STEEL), x=mx, y=-148, z=1192, rx=-24)
            parts.extend([stem, head])

    return s3d.assembly("sd_parade_podium_bunting_lectern_mics", *parts)
