"""Timber-framed sand-filled horseshoe pit with tilted steel stake and 2 iron horseshoes."""
import sand3d as s3d

OAK = ("oak", "#7E522E")
SAND = ("sand", "#D8C298")
STEEL = ("steel", "#383E45")
IRON = ("steel", "#4A5058")


def build():
    parts = []
    # 1200 x 1200 x 220 mm horseshoe pit seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pit_base", 1200, 1200, 40), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pit_rail_f", 1200, 40, 180), *OAK), y=-580, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("pit_rail_b", 1200, 40, 180), *OAK), y=580, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("pit_rail_l", 40, 1120, 180), *OAK), x=-580, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("pit_rail_r", 40, 1120, 180), *OAK), x=580, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("sand_fill", 1120, 1120, 120), *SAND), z=40))
    # Tilted steel stake + 2 iron horseshoes
    parts.append(s3d.at(s3d.material(s3d.box("pit_stake", 24, 24, 220), *STEEL), x=240, y=240, z=120, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("shoe_1", 140, 140, 24), *IRON), x=-180, y=-160, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("shoe_2", 140, 140, 24), *IRON), x=120, y=-220, z=160, rz=24))
    return s3d.assembly("ev_tailgate_games_horseshoes_pit_box", *parts)
