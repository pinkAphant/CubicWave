"""Industrial tube-and-clamp scaffolding rave booth with hazard mesh and dual decks."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
HAZARD = ("painted_metal", "#E8B820")
DARK = ("painted_metal", "#1E2024")
NEON = ("light", "#FF3864")

W, D, H = 2200, 1150, 1380


def build():
    parts = []
    # 4 corner scaffolding uprights + mid rails
    with s3d.facets(8):
        for sx in (-1040, 1040):
            for sy in (-515, 515):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"upright_{sx}_{sy}", 48, H), *STEEL), x=sx, y=sy, z=0))
        for rz in (420, 860):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rail_f_{rz}", 32, 2080), *STEEL), x=-1040, y=-515, z=rz, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rail_b_{rz}", 32, 2080), *STEEL), x=-1040, y=515, z=rz, ry=90))

    # Lower & upper dual deck platforms
    lower_deck = s3d.at(s3d.material(s3d.box("lower_deck", 2120, 1020, 44), *DARK), z=440)
    upper_deck = s3d.at(s3d.material(s3d.box("upper_deck", 2120, 1020, 44), *DARK), z=880)
    parts.extend([lower_deck, upper_deck])

    # Front hazard-yellow mesh skirt & DJ console on upper deck
    hazard_skirt = s3d.at(s3d.material(s3d.box("hazard_mesh_skirt", 2040, 24, 380), *HAZARD), y=-515, z=924)
    console = s3d.at(s3d.material(s3d.box("dj_console", 1480, 560, 220), *DARK), y=-120, z=924)
    mixer_glow = s3d.at(s3d.material(s3d.box("mixer_neon", 1320, 24, 120), *NEON), y=-404, z=974)
    parts.extend([hazard_skirt, console, mixer_glow])

    return s3d.assembly("ev_dj_booth_scaffolding_rave_booth", *parts)
