"""Bamboo tea serving tray with cast-iron tetsubin teapot and two handleless cups."""
import sand3d as s3d

OAK = ("oak", "#C6935A")
IRON = ("steel", "#23262C")
CERAMIC = ("ceramic", "#3A6B54")


def build():
    parts = []
    # Slotted oak serving tray (340 x 240 x 24)
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", 340, 240, 14), *OAK), z=0)
    rim_f = s3d.at(s3d.material(s3d.box("tray_rim_f", 340, 16, 22), *OAK), y=-112, z=14)
    rim_b = s3d.at(s3d.material(s3d.box("tray_rim_b", 340, 16, 22), *OAK), y=112, z=14)
    rim_l = s3d.at(s3d.material(s3d.box("tray_rim_l", 16, 208, 22), *OAK), x=-162, z=14)
    rim_r = s3d.at(s3d.material(s3d.box("tray_rim_r", 16, 208, 22), *OAK), x=162, z=14)
    parts.extend([tray_base, rim_f, rim_b, rim_l, rim_r])

    with s3d.facets(8):
        # Cast-iron tetsubin teapot (d=140, h=115)
        pot_body = s3d.at(s3d.material(s3d.sphere("tetsubin_body", 140), *IRON), x=-65, z=14)
        pot_lid = s3d.at(s3d.material(s3d.cone("tetsubin_lid", 110, 24, d2=44), *IRON), x=-65, z=128)
        pot_knob = s3d.at(s3d.material(s3d.sphere("tetsubin_knob", 22), *IRON), x=-65, z=148)
        pot_spout = s3d.at(s3d.material(s3d.cone("tetsubin_spout", 34, 56, d2=18), *IRON), x=10, z=68, ry=55)
        pot_handle = s3d.at(s3d.material(s3d.torus("tetsubin_bail", 130, 10), *IRON), x=-65, z=115, rx=90)
        parts.extend([pot_body, pot_lid, pot_knob, pot_spout, pot_handle])

        # Two handleless ceramic cups (d=68, h=64)
        for i, cy in enumerate((-58, 58)):
            cup = s3d.at(s3d.material(s3d.cylinder(f"tea_cup_{i}", 68, 64), *CERAMIC), x=95, y=cy, z=14)
            parts.append(cup)

    return s3d.assembly("cozy_tea_tray_teapot_2cups", *parts)
