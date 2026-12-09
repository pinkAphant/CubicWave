"""Royal cobalt and leaf-gold blueprint research table with magnifying arm."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
PAPER = ("fabric", "#F0EAD6")
LAMP_LIGHT = ("light", "#FFE28A")

WIDTH = 800
DEPTH = 1000
HEIGHT = 1500


def build():
    parts = []
    # Four cobalt legs (60x60x720 at z=0)
    with s3d.facets(8):
        for lx in (-340, 340):
            for ly in (-440, 440):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{lx}_{ly}", 60, 720), *COBALT), x=lx, y=ly, z=0))

    # Lower cobalt shelf (720x920x40 at z=220)
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 720, 920, 40), *COBALT), z=220))

    # Thick cobalt tabletop (800x1000x60 at z=720..780)
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", WIDTH, DEPTH, 60), *COBALT), z=720))

    # Gold trim apron under tabletop (760x960x30 at z=690..720)
    parts.append(s3d.at(s3d.material(s3d.box("apron_trim", 760, 960, 30), *GOLD), z=690))

    # Open blueprint paper sheet (420x560x12 at z=780..792)
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 420, 560, 12), *PAPER), x=-60, y=-40, z=780))

    # Articulated gold magnifying arm on rear-right (x=260, y=320)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_base", 80, 30), *GOLD), x=260, y=320, z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_post", 24, 420), *GOLD), x=260, y=320, z=810))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_arm", 20, 260), *GOLD), x=260, y=320, z=1210, ry=75))
        parts.append(s3d.at(s3d.material(s3d.torus("mag_ring", 140, 20), *GOLD), x=40, y=120, z=1280, rx=25))

    # Drafting lamp on rear-left (x=-280, y=340)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_base", 110, 24), *GOLD), x=-280, y=340, z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 20, 380), *GOLD), x=-280, y=340, z=804))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 160, 110, d2=50), *GOLD), x=-280, y=340, z=1184))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_bulb", 50, 30), *LAMP_LIGHT), x=-280, y=340, z=1164))

    # Side tool tray (220x300x50 at x=260, y=-260, z=780..830)
    tray_outer = s3d.at(s3d.box("tool_tray", 220, 300, 50), x=260, y=-260, z=780)
    tray_cut = s3d.at(s3d.box("tool_tray_cut", 190, 270, 40), x=260, y=-260, z=790)
    parts.append(s3d.material(s3d.cut(tray_outer, tray_cut), *GOLD))

    return s3d.assembly("c12_cgold_research_table", *parts)
