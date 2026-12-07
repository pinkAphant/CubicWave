"""wall_neon_shrine_gate — walkthrough torii shrine portal with glowing cyan plaque.

Envelope: 3000 x 300 x 3000 mm (X in [-1500, +1500], Y in [-200, +100], Z in [0, 3000]).
Center 1800 x 2100 walkthrough opening is unobstructed; obsidian plinth boots,
chamfered crimson torii columns, double kasagi beams, and glowing cyan plaque sit proud.
"""
import sand3d as s3d

LACQUER_CORE = ("glossy_plastic", "#b81d24")
TORII_RED = ("glossy_plastic", "#d1212a")
OBSIDIAN = ("marble", "#191c22")
NEON_CYAN = ("light", "#19f0ff")

PIECE_META = {"no_collider": ["shrine_plaque"]}


def build():
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", 600, 200, 3000), x=-1200), *LACQUER_CORE
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", 600, 200, 3000), x=+1200), *LACQUER_CORE
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", 1800, 200, 900), z=2100), *LACQUER_CORE
    )

    boot_l = s3d.material(
        s3d.at(s3d.box("boot_l", 340, 100, 320), x=-1070, y=-150, z=0), *OBSIDIAN
    )
    boot_r = s3d.material(
        s3d.at(s3d.box("boot_r", 340, 100, 320), x=+1070, y=-150, z=0), *OBSIDIAN
    )

    torii_col_l = s3d.material(
        s3d.at(
            s3d.chamfer(s3d.box("torii_col_l", 260, 100, 2480), 10, "side"),
            x=-1070,
            y=-150,
            z=320,
        ),
        *TORII_RED,
    )
    torii_col_r = s3d.material(
        s3d.at(
            s3d.chamfer(s3d.box("torii_col_r", 260, 100, 2480), 10, "side"),
            x=+1070,
            y=-150,
            z=320,
        ),
        *TORII_RED,
    )

    beam_lo = s3d.material(
        s3d.at(s3d.box("beam_lo", 1900, 80, 180), x=0, y=-140, z=2280),
        *TORII_RED,
    )
    beam_lo = s3d.join(
        beam_lo,
        s3d.material(
            s3d.at(s3d.box("beam_lo_l", 210, 80, 180), x=-1295, y=-140, z=2280),
            *TORII_RED,
        ),
        s3d.material(
            s3d.at(s3d.box("beam_lo_r", 210, 80, 180), x=+1295, y=-140, z=2280),
            *TORII_RED,
        ),
    )
    beam_hi = s3d.material(
        s3d.at(s3d.box("beam_hi", 3000, 100, 200), y=-150, z=2800), *OBSIDIAN
    )

    shrine_plaque = s3d.material(
        s3d.at(s3d.box("shrine_plaque", 520, 24, 320), y=-112, z=2480),
        *NEON_CYAN,
        emission=1.2,
    )

    return s3d.assembly(
        "wall_neon_shrine_gate",
        panel_left,
        panel_right,
        lintel,
        boot_l,
        boot_r,
        torii_col_l,
        torii_col_r,
        beam_lo,
        beam_hi,
        shrine_plaque,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_neon_shrine_gate_3x3.glb")
