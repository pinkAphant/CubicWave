"""Minotaur Ringed Skull Mount 680x540x860 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#644026")
BONE = ("plastic", "#DCD4C2")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Oak trophy shield seated at z=0
    shield = s3d.at(s3d.material(s3d.box("oak_shield", 460, 44, 560), *OAK), y=60, z=0)
    parts.append(shield)
    # Broad-horned bull skull
    skull = s3d.at(s3d.material(s3d.box("bull_skull", 220, 200, 220), *BONE), y=-40, z=240)
    snout = s3d.at(s3d.material(s3d.box("bull_snout", 130, 120, 110), *BONE), y=-160, z=260)
    parts.extend([skull, snout])
    with s3d.facets(8):
        for sx in (-1, 1):
            horn = s3d.at(s3d.material(s3d.cone(f"bull_horn_{sx}", 64, 280, d2=18), *BONE), x=sx * 110, y=-20, z=400, ry=sx * 72)
            parts.append(horn)
        # Heavy brass nose ring
        ring = s3d.at(s3d.material(s3d.torus("brass_nose_ring", 110, 18), *BRASS), y=-220, z=220, rx=90)
        parts.append(ring)
    return s3d.assembly("monster_trophy_minotaur_head", *parts)
