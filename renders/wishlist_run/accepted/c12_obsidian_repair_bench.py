"""Rust C12 obsidian skin repair bench seated at z=0: volcanic obsidian (#16161a) and molten orange (#ff5a1f) heavy repair bench with anvil horn, tool rack, and clamped vise. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OBSIDIAN = ("painted_metal", "#16161A")
MOLTEN = ("painted_metal", "#FF5A1F")
STEEL = ("brushed_steel", "#7F878E")
DARK_STEEL = ("steel", "#34383D")
LEATHER = ("leather", "#4A2E22")

W, D, H = 700, 950, 1400
TOP_Z = 860


def build():
    parts = []
    # Four heavy obsidian legs (z=0..820)
    for i, (lx, ly) in enumerate(((-290, -415), (290, -415), (-290, 415), (290, 415))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{i}", 60, 60, TOP_Z - 40), *OBSIDIAN), x=lx, y=ly, z=0))

    # Lower slatted shelf (z=220..250)
    for i, sy in enumerate((-280, 0, 280)):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_slat_{i}", W - 120, 120, 30), *OBSIDIAN), y=sy, z=220))

    # Thick obsidian worktop (z=820..860)
    top = s3d.at(s3d.material(s3d.box("obsidian_worktop", W, D, 40), *OBSIDIAN), z=TOP_Z - 40)
    parts.append(top)

    # Molten orange front edge trim strip
    parts.append(s3d.at(s3d.material(s3d.box("molten_front_trim", W - 20, 20, 40), *MOLTEN), y=-D // 2 + 10, z=TOP_Z - 40))

    # Rear tool rack uprights + crossbar (z=860..1400)
    for i, rx in enumerate((-320, 320)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{i}", 40, 40, H - TOP_Z), *OBSIDIAN), x=rx, y=D // 2 - 40, z=TOP_Z))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", W - 80, 30, 40), *MOLTEN), y=D // 2 - 40, z=1200))

    # Hanging tool silhouettes on the rack
    for i, tx in enumerate((-180, -60, 60, 180)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_tool_{i}", 24, 16, 180), *STEEL), x=tx, y=D // 2 - 60, z=1020))

    # Twin-jawed bench vise on the front-left corner
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 80), *DARK_STEEL), x=-220, y=-320, z=TOP_Z)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_fixed_jaw", 180, 50, 140), *DARK_STEEL), x=-220, y=-400, z=TOP_Z + 80)
    vise_screw = s3d.at(s3d.material(s3d.box("vise_screw_bar", 24, 24, 160), *STEEL), x=-220, y=-440, z=TOP_Z + 120)
    parts.extend([vise_base, vise_jaw, vise_screw])

    # Forged anvil with horn on the right side of the worktop
    anvil_base = s3d.at(s3d.material(s3d.box("anvil_base", 220, 160, 60), *DARK_STEEL), x=180, y=60, z=TOP_Z)
    anvil_waist = s3d.at(s3d.material(s3d.box("anvil_waist", 140, 110, 80), *DARK_STEEL), x=180, y=60, z=TOP_Z + 60)
    anvil_face = s3d.at(s3d.material(s3d.box("anvil_face", 260, 140, 70), *DARK_STEEL), x=180, y=60, z=TOP_Z + 140)
    with s3d.facets(8):
        anvil_horn = s3d.at(s3d.material(s3d.cone("anvil_horn", 110, 160, d2=20), *DARK_STEEL), x=310, y=60, z=TOP_Z + 175, ry=90)
    parts.extend([anvil_base, anvil_waist, anvil_face, anvil_horn])

    # Leather tool roll on the back edge
    parts.append(s3d.at(s3d.material(s3d.box("leather_tool_roll", 300, 120, 40), *LEATHER), x=-120, y=320, z=TOP_Z))

    return s3d.assembly("c12_obsidian_repair_bench", *parts)
