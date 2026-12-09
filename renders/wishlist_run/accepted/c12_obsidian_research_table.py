"""Volcanic obsidian and molten orange research table with magnifying arm."""
import sand3d as s3d

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
STEEL = ("brushed_steel", "#454B54")
GLASS = ("glass", "#D8EEF2")

WIDTH = 800
DEPTH = 1000
HEIGHT = 1500


def build():
    parts = []
    # Four steel legs at z=0
    with s3d.facets(8):
        for lx in (-340, 340):
            for ly in (-440, 440):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 48, 720), *STEEL), x=lx, y=ly, z=0))

    # Lower obsidian shelf at z=220..260
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 720, 920, 40), *OBSIDIAN), z=220))

    # Main obsidian tabletop at z=720..760
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", WIDTH, DEPTH, 40), *OBSIDIAN), z=720))

    # Molten orange glowing inlay strip on tabletop front edge
    parts.append(s3d.at(s3d.material(s3d.box("molten_inlay", 720, 24, 12), *MOLTEN), y=-470, z=748))

    # Rear vertical drafting lamp post + angled lamp head
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 36, 36, 420), *STEEL), x=-320, y=420, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 240, 36, 24), *STEEL), x=-210, y=420, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 180, 120, 48), *MOLTEN), x=-120, y=380, z=1140))

    # Articulated magnifying lens arm on right side
    parts.append(s3d.at(s3d.material(s3d.box("mag_base", 120, 120, 24), *STEEL), x=280, y=240, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("mag_pole", 24, 24, 360), *STEEL), x=280, y=240, z=784))
    parts.append(s3d.at(s3d.material(s3d.box("mag_arm", 240, 24, 24), *STEEL), x=170, y=240, z=1120))
    parts.append(s3d.at(s3d.material(s3d.cylinder("mag_lens", 140, 24), *GLASS), x=60, y=240, z=1080))

    # Side tray holding 3 glowing orange research vials
    parts.append(s3d.at(s3d.material(s3d.box("vial_tray", 180, 240, 24), *STEEL), x=-260, y=-240, z=760))
    with s3d.facets(8):
        for i, vy in enumerate((-310, -240, -170)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"vial_{i}", 48, 120), *MOLTEN), x=-260, y=vy, z=784))

    return s3d.assembly("c12_obsidian_research_table", *parts)
