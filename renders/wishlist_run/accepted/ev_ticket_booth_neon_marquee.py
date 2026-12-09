"""ev_ticket_booth_neon_marquee — 1550x1400x2700 mm retro neon-marquee ticket booth.

`painted_metal` (#1d2838) box booth with zig-zag `light` (#ff4499) neon trim bars,
recessed ticket chute, and cantilevered sun visor.
"""
import sand3d as s3d

METAL = ("painted_metal", "#1D2838")
NEON = ("light", "#FF4499")
GLASS = ("glass", "#9FD8FF")
STEEL = ("steel", "#2E3238")

W, D, H = 1550, 1400, 2700


def build():
    parts = []
    # box booth: 1300 x 1200 x 2300 shell with recessed front window
    shell = s3d.box("booth_shell", 1300, 1200, 2300)
    shell = s3d.cut(shell, s3d.at(s3d.box("window_cut", 1100, 300, 900), y=-600, z=1000))
    parts.append(s3d.material(shell, *METAL))
    # recessed glass pane
    parts.append(s3d.material(s3d.at(s3d.box("ticket_glass", 1080, 20, 880), y=-560, z=1010), *GLASS))
    # recessed ticket chute on the front face
    chute = s3d.box("ticket_chute", 300, 120, 200)
    chute = s3d.cut(chute, s3d.at(s3d.box("chute_cut", 260, 100, 120), y=-20, z=40))
    parts.append(s3d.material(s3d.at(chute, y=-660, z=700), *STEEL))
    # zig-zag neon trim bars flanking the window
    for i, (zx, zz) in enumerate(((-620, 1000), (-560, 1300), (-620, 1600), (620, 1000), (560, 1300), (620, 1600))):
        parts.append(s3d.material(s3d.at(s3d.box(f"neon_zig_{i}", 60, 60, 300), x=zx, y=-630, z=zz), *NEON))
    # neon marquee band across the top front
    parts.append(s3d.material(s3d.at(s3d.box("marquee_band", 1300, 60, 200), y=-630, z=2050), *NEON))
    # cantilevered sun visor over the window
    parts.append(s3d.material(s3d.at(s3d.box("sun_visor", 1400, 500, 60), y=-850, z=1950), *METAL))
    # roof cap reaching the full 2700 mm
    parts.append(s3d.material(s3d.at(s3d.box("roof_cap", 1400, 1300, 120), z=2300), *METAL))
    parts.append(s3d.material(s3d.at(s3d.box("roof_neon_crown", 1400, 60, 280), y=-650, z=2420), *NEON))
    return s3d.assembly("ev_ticket_booth_neon_marquee", *parts)
