"""Retro neon-marquee ticket booth with zig-zag light trim and sun visor."""
import sand3d as s3d

METAL = ("painted_metal", "#1D2838")
NEON = ("light", "#FF4499")
GLASS = ("glass", "#9EE2FF")
CHUTE = ("painted_metal", "#343E4C")
SIGN = ("painted_metal", "#F06292")

WIDTH = 1550
DEPTH = 1400
HEIGHT = 2700


def build():
    parts = []
    # Base plinth (1550 x 1400 x 120)
    plinth = s3d.at(
        s3d.material(s3d.box("booth_plinth", WIDTH, DEPTH, 120), *METAL),
        z=0,
    )
    parts.append(plinth)

    # Main booth shell (1360 x 1100 x 2180) hollowed for interior, with recessed ticket chute
    shell_raw = s3d.at(
        s3d.material(s3d.box("booth_shell", 1360, 1100, 2180), *METAL),
        z=120,
    )
    cavity = s3d.at(s3d.box("booth_cavity", 1240, 980, 2060), z=120)
    chute_cut = s3d.at(s3d.box("chute_cut", 480, 120, 220), x=0, y=-540, z=980)
    shell = s3d.cut(shell_raw, cavity, chute_cut)
    parts.append(shell)

    # Recessed ticket chute tray
    chute = s3d.at(
        s3d.material(s3d.box("ticket_chute_tray", 460, 140, 40), *CHUTE),
        x=0,
        y=-510,
        z=960,
    )
    parts.append(chute)

    # Front service window glass
    win_glass = s3d.at(
        s3d.material(s3d.box("service_window_glass", 960, 24, 760), *GLASS),
        x=0,
        y=-556,
        z=1240,
    )
    parts.append(win_glass)

    # Zig-zag neon trim bars on front & sides
    with s3d.facets(8):
        for idx, (zx, zy, rz) in enumerate([
            (-420, -564, 45), (-140, -564, -45), (140, -564, 45), (420, -564, -45),
            (-684, -240, 0), (-684, 240, 0),
            (684, -240, 0), (684, 240, 0),
        ]):
            if rz == 0:
                bar = s3d.at(
                    s3d.material(s3d.cylinder(f"neon_zig_{idx}", 28, 420), *NEON),
                    x=zx,
                    y=zy,
                    z=2100,
                )
            else:
                bar = s3d.at(
                    s3d.material(s3d.cylinder(f"neon_zig_{idx}", 28, 360), *NEON),
                    x=zx,
                    y=zy,
                    z=2120,
                    ry=rz,
                )
            parts.append(bar)

    # Marquee crown roof (1550 x 1400 x 400) at z=2300..2700
    marquee = s3d.at(
        s3d.material(s3d.box("marquee_crown", WIDTH, DEPTH, 400), *METAL),
        z=2300,
    )
    marquee_sign = s3d.at(
        s3d.material(s3d.box("marquee_front_sign", 1320, 30, 220), *SIGN),
        x=0,
        y=-705,
        z=2400,
    )
    parts.extend([marquee, marquee_sign])

    # Cantilevered sun visor over front window
    visor = s3d.at(
        s3d.material(s3d.box("sun_visor", 1440, 360, 48), *METAL),
        x=0,
        y=-720,
        z=2080,
        rx=12,
    )
    parts.append(visor)

    return s3d.assembly("ev_ticket_booth_neon_marquee", *parts)
