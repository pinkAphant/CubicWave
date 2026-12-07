"""Interlocking steel I-beam Czech hedgehog anti-vehicle tank trap 1560x1560x1380 mm."""
import sand3d as s3d

STEEL = ("steel", "#40464C")
RUST = ("painted_metal", "#7E422A")
BOLT = ("brushed_steel", "#747C84")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_ring", 1100, 1100, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("beam_1", 160, 160, 1460), *STEEL), x=-420, y=-420, z=90, rx=-35, ry=35))
    parts.append(s3d.at(s3d.material(s3d.box("beam_2", 160, 160, 1460), *RUST), x=420, y=-420, z=90, rx=-35, ry=-35))
    parts.append(s3d.at(s3d.material(s3d.box("beam_3", 160, 160, 1460), *STEEL), x=0, y=460, z=90, rx=38))
    parts.append(s3d.at(s3d.material(s3d.box("gusset_hub", 340, 340, 340), *BOLT), z=540))
    return s3d.assembly("barricade_czech_hedgehog", *parts)
