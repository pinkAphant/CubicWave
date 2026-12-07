"""wall_shrine_lacquer — chalk plaster shrine wall with vermilion lacquer pillars and cornice.

Envelope: 3000 x 260 x 3000 mm (X in [-1500, +1500], Y in [-160, +100], Z in [0, 3000]).
Non-overlapping Z-segmented plinth (0..300), plaster/pillars (300..2920), and top slate
cap (2920..3000) eliminate all co-planar face collisions while preserving full 260 mm relief.
"""
import sand3d as s3d

PLASTER = ("concrete", "#f0efe8")
BASALT = ("marble", "#1d2026")
LACQUER = ("glossy_plastic", "#b81d24")
SLATE_CAP = ("painted_metal", "#20242c")

PIECE_META = {"no_collider": ["corbels"]}


def build():
    plinth = s3d.material(
        s3d.at(s3d.box("plinth", 3000, 220, 300), y=-10, z=0), *BASALT
    )
    plaster_core = s3d.material(
        s3d.at(s3d.box("plaster_core", 2480, 200, 2620), y=0, z=300), *PLASTER
    )
    pillar_l = s3d.material(
        s3d.at(s3d.box("pillar_l", 260, 260, 2620), x=-1370, y=-30, z=300), *LACQUER
    )
    pillar_r = s3d.material(
        s3d.at(s3d.box("pillar_r", 260, 260, 2620), x=+1370, y=-30, z=300), *LACQUER
    )
    tie_beam = s3d.material(
        s3d.at(s3d.box("tie_beam", 2480, 50, 120), y=-125, z=2320), *LACQUER
    )

    corbels = None
    for cx in (-900, -300, 300, 900):
        name = "corbels" if corbels is None else "corbel"
        block = s3d.material(
            s3d.at(s3d.box(name, 90, 44, 240), x=cx, y=-122, z=2440), *LACQUER
        )
        corbels = block if corbels is None else s3d.join(corbels, block)

    cornice = s3d.material(
        s3d.at(s3d.box("cornice", 2480, 58, 240), y=-129, z=2680), *LACQUER
    )
    cap_trim = s3d.material(
        s3d.at(s3d.box("cap_trim", 3000, 260, 80), y=-30, z=2920), *SLATE_CAP
    )

    return s3d.assembly(
        "wall_shrine_lacquer",
        plinth,
        plaster_core,
        pillar_l,
        pillar_r,
        tie_beam,
        corbels,
        cornice,
        cap_trim,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_shrine_lacquer_3x3.glb")
