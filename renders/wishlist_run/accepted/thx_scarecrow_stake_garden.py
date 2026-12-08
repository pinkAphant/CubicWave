"""Smiling wooden garden scarecrow stake seated at z=0 (480x140x1180 mm)."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
VELVET = ("velvet", "#EA580C")
STRAW = ("pine", "#E8C15A")
PUMPKIN = ("plastic", "#F59E0B")
DARK = ("plastic", "#222226")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stake_post", 60, 1180), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar", 44, 480), *OAK), x=-240, y=0, z=820, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tunic_body", 220, 340), *VELVET), z=560))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_head", 200), *PUMPKIN), z=980))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_l", 26), *DARK), x=-38, y=-88, z=1090))
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_r", 26), *DARK), x=38, y=-88, z=1090))
        parts.append(s3d.at(s3d.material(s3d.box("smile", 70, 16, 14), *DARK), y=-96, z=1030))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cuff_l", 70, 120), *STRAW), x=-240, y=0, z=820, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cuff_r", 70, 120), *STRAW), x=120, y=0, z=820, ry=90))
    return s3d.assembly("thx_scarecrow_stake_garden", *parts)
