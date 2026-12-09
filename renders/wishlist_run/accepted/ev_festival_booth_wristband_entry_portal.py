"""Twin-lane festival RFID entry arch with 4 scanner pedestals and overhead signage."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
GREEN = ("light", "#40E880")
DARK = ("painted_metal", "#22262C")
STEEL = ("steel", "#343A40")

WIDTH = 2800
DEPTH = 950
HEIGHT = 2650


def build():
    parts = []
    # 4 scanner turnstile pedestals (2 per lane) seated at z=0
    with s3d.facets(12):
        for px in (-1120, -320, 320, 1120):
            ped = s3d.at(s3d.material(s3d.cylinder(f"turnstile_ped_{px}", 220, 960), *DARK), x=px, y=0, z=0)
            cap = s3d.at(s3d.material(s3d.cylinder(f"turnstile_cap_{px}", 240, 40), *GREEN), x=px, y=0, z=960)
            parts.extend([ped, cap])

    # Twin-lane aluminium arch columns + overhead beam
    for sx in (-1, 1):
        col = s3d.at(s3d.material(s3d.box(f"arch_col_{sx}", 140, 220, 2350), *ALU), x=sx * 1280, y=0, z=0)
        parts.append(col)

    beam = s3d.at(s3d.material(s3d.box("arch_top_beam", WIDTH, 260, 180), *ALU), x=0, y=0, z=2350)
    sign = s3d.at(s3d.material(s3d.box("entry_sign_board", 2200, 60, 120), *GREEN), x=0, y=-140, z=2380)
    parts.extend([beam, sign])

    return s3d.assembly("ev_festival_booth_wristband_entry_portal", *parts)
