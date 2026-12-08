"""Open iron-banded haunted oak chest with brass treasure, ivory skull, and emerald gems."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 480, 340, 420
OAK = ("oak", "#4A2C1A")
IRON = ("steel", "#292D30")
BRASS = ("brass", "#D4A843")
IVORY = ("ceramic", "#E5E0D5")
EMERALD = ("glass", "#10B981")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("stationary_chest_body", 480, 312, 200), *OAK), z=0)
    body = s3d.shell(body, 20, open="+Z")
    parts.append(body)
    for x in (-190, 190):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_iron_band_{x}", 24, 14, 200), *IRON), x=x, y=-163, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"back_iron_band_{x}", 24, 14, 200), *IRON), x=x, y=163, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("iron_bottom_rim", 480, 14, 22), *IRON), y=-163, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("iron_top_rim", 480, 14, 22), *IRON), y=-163, z=170))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("brass_coin_mound", 300, 76, d2=160), *BRASS), y=-10, z=130))
        skull = s3d.at(s3d.material(s3d.sphere("treasure_skull", 118), *IVORY), x=65, y=-65, z=174)
        parts.append(skull)
        for x in (42, 88):
            socket = s3d.at(s3d.material(s3d.cylinder(f"skull_eye_socket_{x}", 28, 12), *IRON), x=x, y=-108, z=218, rx=90)
            parts.append(socket)
        parts.append(s3d.at(s3d.material(s3d.cone("emerald_left", 38, 58, d2=8), *EMERALD), x=-94, y=-92, z=174))
        parts.append(s3d.at(s3d.material(s3d.cone("emerald_right", 32, 48, d2=6), *EMERALD), x=-46, y=-112, z=174))
        lid_panel = s3d.at(s3d.material(s3d.box("lid_oak_panel", 480, 24, 220), *OAK), y=158, z=200)
        lid_parts = [lid_panel]
        for x in (-190, 190):
            lid_parts.append(s3d.at(s3d.material(s3d.box(f"lid_iron_band_{x}", 24, 14, 220), *IRON), x=x, y=139, z=200))
        lid = s3d.group("lid_hinged_leaf", *lid_parts)
        s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 105))
        parts.append(lid)
    return s3d.assembly("hallow_pirate_skeleton_chest", *parts)
