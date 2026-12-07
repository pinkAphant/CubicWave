"""wall_shoji_lattice — charred hinoki timber frame + backlit shoji screen + kumiko grid.

Envelope: 3000 x 200 x 3000 mm (X in [-1500, +1500], Y in [-100, +100], Z in [0, 3000]).
Y_max == +100 mm flush interior; kumiko lattice sits in Y in [-88, -24] ahead of the
backlit shoji screen (Y in [-20, +100]) and is excluded from physics colliders.
"""
import sand3d as s3d

W, D, H = 3000, 200, 3000
HINOKI = ("walnut", "#2b221e")
KUMIKO = ("walnut", "#3d2d25")
SHOJI_LIGHT = ("light", "#ffe7b3")

PIECE_META = {"no_collider": ["kumiko_lattice"]}


def build():
    frame_l = s3d.material(
        s3d.at(s3d.box("frame_l", 300, D, H), x=-1350), *HINOKI
    )
    frame_r = s3d.material(
        s3d.at(s3d.box("frame_r", 300, D, H), x=+1350), *HINOKI
    )

    dado = s3d.material(
        s3d.at(s3d.box("dado", 2400, D, 700), z=0), *HINOKI
    )
    grooves = [
        s3d.at(s3d.box("groove", 8, 20, 620), x=gx, y=-104, z=40)
        for gx in (-900, -600, -300, 0, 300, 600, 900)
    ]
    dado = s3d.cut(dado, *grooves)

    header = s3d.material(
        s3d.at(s3d.box("header", 2400, D, 300), z=2700), *HINOKI
    )
    sill_bar = s3d.material(
        s3d.at(s3d.box("sill_bar", 2400, 180, 60), y=0, z=700), *HINOKI
    )
    screen_glow = s3d.material(
        s3d.at(s3d.box("screen_glow", 2400, 120, 1940), y=40, z=760),
        *SHOJI_LIGHT,
        emission=0.8,
    )

    # 6 vertical muntins (Y in [-88, -24]) + 7 horizontal bars (Y in [-84, -28])
    # Stepped by 4 mm in Y so crossings never produce co-planar faces.
    kumiko = None
    for mx in (-857, -514, -171, 171, 514, 857):
        name = "kumiko_lattice" if kumiko is None else "muntin"
        stick = s3d.material(
            s3d.at(s3d.box(name, 28, 64, 1940), x=mx, y=-56, z=760), *KUMIKO
        )
        kumiko = stick if kumiko is None else s3d.join(kumiko, stick)

    for j in range(1, 8):
        hz = round(760 + 1940 * j / 8 - 12)
        bar = s3d.material(
            s3d.at(s3d.box("kumiko_bar", 2400, 56, 24), x=0, y=-56, z=hz), *KUMIKO
        )
        kumiko = s3d.join(kumiko, bar)

    return s3d.assembly(
        "wall_shoji_lattice",
        frame_l,
        frame_r,
        dado,
        header,
        sill_bar,
        screen_glow,
        kumiko,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_shoji_lattice_3x3.glb")
