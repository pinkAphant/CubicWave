"""Faux-woodgrain sliding cassette organizer drawer with 12 audio cassettes."""
import sand3d as s3d

WALNUT = ("walnut", "#704A2C")
TRAY_DARK = ("plastic", "#24262A")
CASSETTE_RED = ("plastic", "#C43228")

W, D, H = 410, 320, 145


def build():
    parts = []
    # Walnut outer shell (open top)
    outer = s3d.at(s3d.material(s3d.box("walnut_outer_shell", 410, 320, 132), *WALNUT), z=0)
    cavity = s3d.at(s3d.box("shell_cavity", 386, 296, 120), z=14)
    shell = s3d.cut(outer, cavity)
    parts.append(shell)

    # Pulled-ajar dark plastic slotted tray (offset +Y)
    tray_outer = s3d.at(s3d.material(s3d.box("slotted_tray", 380, 290, 108), *TRAY_DARK), y=14, z=14)
    tray_cav = s3d.at(s3d.box("tray_cavity", 356, 266, 96), y=14, z=26)
    tray = s3d.cut(tray_outer, tray_cav)
    parts.append(tray)

    # 12 red audio cassettes in 2 rows of 6
    with s3d.facets(8):
        for row in range(2):
            for col in range(6):
                cx = -145 + col * 58
                cy = -62 + row * 132
                cas = s3d.at(
                    s3d.material(s3d.box(f"cassette_{row}_{col}", 48, 92, 22), *CASSETTE_RED),
                    x=cx, y=cy, z=26,
                )
                parts.append(cas)

    return s3d.assembly("retro_cartridge_storage_drawer", *parts)
