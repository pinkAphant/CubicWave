"""Pink lacquered heart jewelry music box with hinged lid, mirror, and ballerina."""
import sand3d as s3d

PINK = ("painted_metal", "#F472B6")
CREAM = ("painted_metal", "#FDF2F8")
VELVET = ("velvet", "#FAF7F2")
BRASS = ("brass", "#D4AF37")
MIRROR = ("chrome", "#E5E7EB")
SKIRT = ("fabric", "#F9A8D4")
SKIN = ("birch", "#F5D0B5")

WIDTH = 165
DEPTH = 155
HEIGHT = 110


def build():
    parts = []
    # Lower heart-shaped box body (z=0..56)
    with s3d.facets(8):
        body_outer = s3d.extrude("heart_box_body", s3d.polygon(8, 155), 56)
        body_cav = s3d.at(s3d.extrude("heart_box_cavity", s3d.polygon(8, 131), 46), z=12)
        body = s3d.at(s3d.material(s3d.cut(body_outer, body_cav), *PINK), z=0)
        parts.append(body)

        # Cream velvet ring tray inside
        tray = s3d.at(s3d.material(s3d.box("velvet_ring_tray", 110, 96, 14), *VELVET), z=12)
        parts.append(tray)

        # Tiny spinning ballerina on brass pedestal (z=26..92)
        with s3d.facets(6):
            pedestal = s3d.at(s3d.material(s3d.cylinder("ballerina_pedestal", 26, 12), *BRASS), x=-28, y=10, z=26)
            skirt = s3d.at(s3d.material(s3d.cone("ballerina_skirt", 34, 24, d2=12), *SKIRT), x=-28, y=10, z=38)
            torso = s3d.at(s3d.material(s3d.cylinder("ballerina_torso", 14, 20), *SKIN), x=-28, y=10, z=62)
            head = s3d.at(s3d.material(s3d.sphere("ballerina_head", 16), *SKIN), x=-28, y=10, z=82)
            parts.extend([pedestal, skirt, torso, head])

        # Oval mirror standing at rear-right inside
        mirror_frame = s3d.at(s3d.material(s3d.cylinder("oval_mirror_frame", 48, 8), *BRASS), x=28, y=28, z=26, rx=90)
        mirror_glass = s3d.at(s3d.material(s3d.cylinder("oval_mirror_glass", 38, 10), *MIRROR), x=28, y=27, z=26, rx=90)
        parts.extend([mirror_frame, mirror_glass])

    # Hinged heart lid (z=56..110)
    with s3d.facets(8):
        lid_outer = s3d.extrude("heart_box_lid", s3d.polygon(8, 155), 54)
        lid_cav = s3d.at(s3d.extrude("heart_box_lid_cav", s3d.polygon(8, 131), 44), z=-2)
        lid = s3d.at(s3d.material(s3d.cut(lid_outer, lid_cav), *PINK), z=56)
        lid_trim = s3d.at(s3d.material(s3d.box("lid_brass_trim", 140, 12, 10), *BRASS), y=-62, z=62)
        lid_grp = s3d.group("heart_lid_group", lid, lid_trim)
        parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("val_music_box_heart_ballerina", *parts)
