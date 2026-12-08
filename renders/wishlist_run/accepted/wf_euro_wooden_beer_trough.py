"""Iced oak beer-bottle trough tub on sawhorse legs seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
ICE = ("snow", "#E6F4F8")
AMBER = ("glass", "#B8621B")


def build():
    parts = []
    # 4 sawhorse legs at z=0..420
    for sx in (-520, 520):
        for sy in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 420), *OAK), x=sx, y=sy, z=0))

    # Watertight oak plank trough tub (1250 x 640 x 260) at z=420..680
    tub_outer = s3d.at(s3d.material(s3d.box("trough_tub", 1250, 640, 260), *OAK), z=420)
    tub_cav = s3d.at(s3d.box("trough_cav", 1150, 540, 220), z=480)
    parts.append(s3d.cut(tub_outer, tub_cav))

    # Snow ice fill inside trough
    parts.append(s3d.at(s3d.material(s3d.box("trough_ice", 1140, 530, 140), *ICE), z=480))

    # 16 amber beer bottles (4 x 4) standing in ice
    with s3d.facets(6):
        for ix in range(4):
            for iy in range(4):
                bx = -420 + ix * 280
                by = -180 + iy * 120
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{ix}_{iy}", 72, 160), *AMBER), x=bx, y=by, z=620))

    return s3d.assembly("wf_euro_wooden_beer_trough", *parts)
