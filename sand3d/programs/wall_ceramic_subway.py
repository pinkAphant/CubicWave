"""wall_ceramic_subway — glossy white ceramic subway tiles with Sega-azure transit stripe.

Envelope: 3000 x 200 x 3000 mm (X in [-1500, +1500], Y in [-100, +100], Z in [0, 3000]).
Brushed steel kickplate and chamfered top coping rail hit Y_min == -100; chamfered
ceramic tile courses and proud azure stripe are joined into decorative no_collider meshes.
"""
import sand3d as s3d

GROUT_CORE = ("concrete", "#dfe3e8")
TILE_WHITE = ("ceramic", "#f4f6f8")
STRIPE_AZURE = ("glossy_plastic", "#008cff")
TRIM_STEEL = ("brushed_steel", "#b4b7bb")

PIECE_META = {"no_collider": ["tiles_white", "stripe_azure"]}


def build():
    tile_wall = s3d.material(
        s3d.at(s3d.box("tile_wall", 3000, 176, 3000), y=12), *GROUT_CORE
    )
    kickplate = s3d.material(
        s3d.at(s3d.box("kickplate", 3000, 24, 240), y=-88, z=0), *TRIM_STEEL
    )
    top_rail = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("top_rail", 3000, 24, 160), 4), y=-88, z=2840),
        *TRIM_STEEL,
    )

    xs = (-1250, -750, -250, 250, 750, 1250)
    tiles_white = None
    for z0, th in ((250, 475), (735, 475), (1690, 565), (2265, 565)):
        for tx in xs:
            name = "tiles_white" if tiles_white is None else "tile"
            panel = s3d.material(
                s3d.at(s3d.chamfer(s3d.box(name, 490, 16, th), 3), x=tx, y=-84, z=z0),
                *TILE_WHITE,
            )
            tiles_white = panel if tiles_white is None else s3d.join(tiles_white, panel)

    stripe_azure = None
    for tx in xs:
        name = "stripe_azure" if stripe_azure is None else "stripe_panel"
        panel = s3d.material(
            s3d.at(s3d.chamfer(s3d.box(name, 490, 22, 460), 3), x=tx, y=-87, z=1220),
            *STRIPE_AZURE,
        )
        stripe_azure = panel if stripe_azure is None else s3d.join(stripe_azure, panel)

    return s3d.assembly(
        "wall_ceramic_subway",
        tile_wall,
        kickplate,
        top_rail,
        tiles_white,
        stripe_azure,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_ceramic_subway_3x3.glb")
