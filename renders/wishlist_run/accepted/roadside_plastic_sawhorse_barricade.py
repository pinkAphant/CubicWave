"""A-frame striped roadwork sawhorse barricade with twin boards and flasher."""
import sand3d as s3d

PLASTIC = ("plastic", "#EAE8E0")
ORANGE = ("painted_metal", "#E86824")
AMBER = ("light", "#FFAA28")

WIDTH = 1120
DEPTH = 620
HEIGHT = 980


def build():
    parts = []
    # Folding A-legs (4 legs at x=+-480, y=+-240)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"sawhorse_leg_{sx}_{sy}", 48, 48, 820), *PLASTIC),
                x=sx * 480,
                y=sy * 240,
                z=0,
            )
            parts.append(leg)

    # Twin diagonal-striped boards (z=420..560 and z=680..820)
    for bz in (420, 680):
        board = s3d.at(
            s3d.material(s3d.box(f"sawhorse_board_{bz}", WIDTH, 36, 140), *ORANGE),
            x=0,
            y=-240,
            z=bz,
        )
        parts.append(board)

    # Top crossbar connecting A-frame legs at z=820..860
    crossbar = s3d.at(
        s3d.material(s3d.box("sawhorse_crossbar", WIDTH, 60, 40), *PLASTIC),
        x=0,
        y=0,
        z=820,
    )
    parts.append(crossbar)

    # Flasher on top (z=860..980)
    with s3d.facets(8):
        flasher = s3d.at(
            s3d.material(s3d.cylinder("amber_flasher", 120, 120), *AMBER),
            x=0,
            y=0,
            z=860,
        )
        parts.append(flasher)

    return s3d.assembly("roadside_plastic_sawhorse_barricade", *parts)
