"""Window-or-wall-mounted glowing neon OPEN sign with cyan border and red letters."""
import sand3d as s3d

BLACK = ("painted_metal", "#1B1D20")
CHROME = ("chrome", "#D4DCE2")
CYAN = ("light", "#22E5FF")
NEON_RED = ("light", "#FF4B2B")
RUBBER = ("rubber", "#22252A")

WIDTH = 680
DEPTH = 90
HEIGHT = 360


def build():
    parts = []
    # Matte-black backing transformer box (620 x 40 x 300) at y=+25 (y=+5..+45)
    backing = s3d.at(
        s3d.material(s3d.box("neon_backing_box", 620, 40, 300), *BLACK),
        y=25,
        z=0,
    )
    parts.append(backing)

    # Twin top chrome hanging chains/rods reaching z=360
    for side, cx in [("left", -220), ("right", 220)]:
        chain = s3d.at(
            s3d.material(s3d.box(f"neon_hanging_chain_{side}", 12, 12, 60), *CHROME),
            x=cx,
            y=25,
            z=300,
        )
        parts.append(chain)

    # 4 dark rubber standoffs connecting backing (y=+5) to neon tubes (y=-29)
    for sx in (-280, 280):
        for sz in (30, 270):
            standoff = s3d.at(
                s3d.material(s3d.box(f"neon_standoff_{sx}_{sz}", 16, 40, 16), *RUBBER),
                x=sx,
                y=-12,
                z=sz,
            )
            parts.append(standoff)

    # Chunky 16 mm square cyan perimeter neon border tube (680 x 300) at y=-37 (y=-45..-29 -> total Y=90!)
    border_l = s3d.at(s3d.material(s3d.box("neon_border_left", 16, 16, 300), *CYAN), x=-332, y=-37, z=0)
    border_r = s3d.at(s3d.material(s3d.box("neon_border_right", 16, 16, 300), *CYAN), x=332, y=-37, z=0)
    border_b = s3d.at(s3d.material(s3d.box("neon_border_bottom", 648, 16, 16), *CYAN), y=-37, z=0)
    border_t = s3d.at(s3d.material(s3d.box("neon_border_top", 648, 16, 16), *CYAN), y=-37, z=284)
    parts.extend([border_l, border_r, border_b, border_t])

    # Bold geometric O-P-E-N block letters built from 16 mm glowing red-orange bars
    # Seated on standoff mounts or slightly deeper (y=-21..-5) touching backing at y=+5!
    # Wait: let's mount letter bars on small rubber standoffs or extend their depth to touch backing (y=-37..+5? No, y=-20..+5 = 25 mm!).
    ly = -10
    ld = 32  # spans y=-26..+6, cleanly touching backing at y=+5!
    # 'O' centered at x=-210
    parts.extend([
        s3d.at(s3d.material(s3d.box("letter_O_l", 16, ld, 140), *NEON_RED), x=-252, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_O_r", 16, ld, 140), *NEON_RED), x=-168, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_O_b", 68, ld, 16), *NEON_RED), x=-210, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_O_t", 68, ld, 16), *NEON_RED), x=-210, y=ly, z=204),
    ])
    # 'P' centered at x=-70
    parts.extend([
        s3d.at(s3d.material(s3d.box("letter_P_stem", 16, ld, 140), *NEON_RED), x=-112, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_P_top", 68, ld, 16), *NEON_RED), x=-70, y=ly, z=204),
        s3d.at(s3d.material(s3d.box("letter_P_mid", 68, ld, 16), *NEON_RED), x=-70, y=ly, z=142),
        s3d.at(s3d.material(s3d.box("letter_P_loop", 16, ld, 46), *NEON_RED), x=-28, y=ly, z=158),
    ])
    # 'E' centered at x=+70
    parts.extend([
        s3d.at(s3d.material(s3d.box("letter_E_stem", 16, ld, 140), *NEON_RED), x=28, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_E_top", 68, ld, 16), *NEON_RED), x=70, y=ly, z=204),
        s3d.at(s3d.material(s3d.box("letter_E_mid", 56, ld, 16), *NEON_RED), x=64, y=ly, z=142),
        s3d.at(s3d.material(s3d.box("letter_E_bot", 68, ld, 16), *NEON_RED), x=70, y=ly, z=80),
    ])
    # 'N' centered at x=+210 (diagonal stepped 8 mm back on -Y to avoid coplanar face with vertical stems)
    parts.extend([
        s3d.at(s3d.material(s3d.box("letter_N_l", 16, ld, 140), *NEON_RED), x=168, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_N_r", 16, ld, 140), *NEON_RED), x=252, y=ly, z=80),
        s3d.at(s3d.material(s3d.box("letter_N_diag", 16, 20, 140), *NEON_RED), x=210, y=ly, z=80, ry=28),
    ])

    return s3d.assembly("bodega_neon_open_sign", *parts)
