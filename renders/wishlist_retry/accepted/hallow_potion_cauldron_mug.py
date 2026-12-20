"""Matte-black ceramic witch cauldron mug with three feet and frothy potion."""
import sand3d as s3d

WIDTH = 135
DEPTH = 110
HEIGHT = 115
CERAMIC = ("ceramic", "#181A1E")
POTION = ("ceramic", "#10B981")


def build():
    with s3d.facets(8):
        # Three grounded ceramic feet at z=0
        foot_l = s3d.at(s3d.material(s3d.cylinder("cauldron_foot_left", 18, 18), *CERAMIC), x=-28, y=-18, z=0)
        foot_r = s3d.at(s3d.material(s3d.cylinder("cauldron_foot_right", 18, 18), *CERAMIC), x=28, y=-18, z=0)
        foot_b = s3d.at(s3d.material(s3d.cylinder("cauldron_foot_back", 18, 18), *CERAMIC), x=0, y=28, z=0)

        # Hollowed round cauldron mug body (z=14..102)
        body_outer = s3d.at(s3d.material(s3d.cylinder("cauldron_body", 92, 88), *CERAMIC), z=14)
        body_cav = s3d.at(s3d.cylinder("cauldron_cavity", 72, 76), z=28)
        body = s3d.cut(body_outer, body_cav)

        # Frothy emerald potion surface inside cavity
        potion = s3d.at(s3d.material(s3d.cylinder("potion_surface", 72, 56), *POTION), z=28)

        # Loop handle on +X side (reaches x=+67.5 -> total width 135 mm)
        handle = s3d.at(s3d.material(s3d.torus("cauldron_loop_handle", 56, 12), *CERAMIC), x=40, z=58, ry=90)

    return s3d.assembly("hallow_potion_cauldron_mug", foot_l, foot_r, foot_b, body, potion, handle)
