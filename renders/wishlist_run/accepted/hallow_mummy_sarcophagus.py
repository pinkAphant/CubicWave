"""Standing Egyptian mummy sarcophagus with hinged lid ajar."""
import sand3d as s3d

GOLD = ("brass", "#d4a843")
BLUE = ("painted_metal", "#1d4ed8")
BANDAGE = ("fabric", "#e5e0d5")
DARK = ("painted_metal", "#181c24")

WIDTH = 620
DEPTH = 520
HEIGHT = 1780


def build():
    parts = []
    # Coffin case base & back (z=0..1780)
    plinth = s3d.at(s3d.material(s3d.box("sarcophagus_plinth", 620, 520, 80), *GOLD), z=0)
    back_wall = s3d.at(s3d.material(s3d.box("sarcophagus_back", 620, 60, 1700), *BLUE), y=230, z=80)
    side_l = s3d.at(s3d.material(s3d.box("sarcophagus_side_l", 60, 460, 1700), *GOLD), x=-280, y=-30, z=80)
    side_r = s3d.at(s3d.material(s3d.box("sarcophagus_side_r", 60, 460, 1700), *GOLD), x=280, y=-30, z=80)
    parts.extend([plinth, back_wall, side_l, side_r])

    # Wrapped mummy bandages inside (z=80..1620)
    with s3d.facets(8):
        mummy = s3d.at(s3d.material(s3d.cylinder("mummy_bandages", 280, 1540), *BANDAGE), y=-20, z=80)
        head = s3d.at(s3d.material(s3d.sphere("mummy_head", 240), *BANDAGE), y=-20, z=1540)
        parts.extend([mummy, head])

    # Hinged front lid slightly ajar (rotated around X on lid_hinge)
    lid_panel = s3d.at(s3d.material(s3d.box("sarcophagus_lid_panel", 500, 50, 1680), *BLUE), y=-235, z=90)
    lid_trim_l = s3d.at(s3d.material(s3d.box("lid_gilt_trim_l", 40, 20, 1680), *GOLD), x=-210, y=-260, z=90)
    lid_trim_r = s3d.at(s3d.material(s3d.box("lid_gilt_trim_r", 40, 20, 1680), *GOLD), x=210, y=-260, z=90)
    lid_crown = s3d.at(s3d.material(s3d.box("lid_crown_crest", 220, 30, 120), *GOLD), y=-260, z=1650)
    lid_group = s3d.group("sarcophagus_lid_group", lid_panel, lid_trim_l, lid_trim_r, lid_crown)
    lid_group = s3d.at(lid_group, rx=-14)
    parts.append(s3d.joint("lid_hinge", lid_group, on=s3d.bbox(side_l, "+X-Y"), kind="revolute", axis="X", range=(0, 75)))

    return s3d.assembly("hallow_mummy_sarcophagus", *parts)
