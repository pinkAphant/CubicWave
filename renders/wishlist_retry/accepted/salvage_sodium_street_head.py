"""salvage_sodium_street_head — 380x760x240 mm salvaged cobra-head sodium streetlight.

Cast aluminium shell hood with a rear steel pipe-clamp neck and a lower prismatic
amber refractor lens seated at z=0.
"""
import sand3d as s3d

ALU = ("aluminium", "#9ea4aa")
STEEL = ("steel", "#52565c")
AMBER = ("glass", "#ffbb55")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("clamp_collar", 110, 90), y=330, z=75), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("clamp_bolt", 24, 150), y=330, z=120, rx=90), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("clamp_arm", 48, 200), y=330, z=120, rx=-90), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("sodium_lens", 300, 60), y=-230, z=0), *AMBER))
    parts.append(s3d.material(s3d.at(s3d.box("hood_shell", 380, 560, 120), y=-100, z=60), *ALU))
    parts.append(s3d.material(s3d.at(s3d.wedge("hood_crown", 380, 560, 60), y=-100, z=180), *ALU))
    return s3d.assembly("salvage_sodium_street_head", *parts)
