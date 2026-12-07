"""ss_rack_tool: 800 x 150 x 1200 tool board rack, 18 kg dynamic prop.

tool_board (slate, 800 x 110 x 1200, y in [-35, +75]) carries the mass;
tool_rails (orange, two 800 x 40 x 60 bars at z 400..460 / 800..860) are proud
40 of the board front and define the envelope front y -75; tool_pegs (steel,
six 30 x 40 x 80 dowels joined, z 120/520/920 at x=+-150) are proud of the
board front between the rails. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85A2A")
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "tool_board",
    "mass_kg": {"tool_board": 18.0},
    "root_extras": {
        "propRole": "tool_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    board = s3d.material(
        s3d.at(s3d.box("tool_board", 800, 110, 1200), y=20, z=0), *SLATE
    )
    rails = s3d.material(
        s3d.at(s3d.box("tool_rails", 800, 40, 60), y=-55, z=400), *ORANGE
    )
    rails = s3d.join(rails, s3d.material(
        s3d.at(s3d.box("tool_rail_b", 800, 40, 60), y=-55, z=800), *ORANGE))

    pegs = s3d.material(
        s3d.at(s3d.box("tool_pegs", 30, 40, 80), x=-150, y=-55, z=120), *STEEL
    )
    for name, (x, z) in zip(("tool_peg_b", "tool_peg_c", "tool_peg_d",
                             "tool_peg_e", "tool_peg_f"),
                            ((150, 120), (-150, 520), (150, 520),
                             (-150, 920), (150, 920))):
        pegs = s3d.join(pegs, s3d.material(
            s3d.at(s3d.box(name, 30, 40, 80), x=x, y=-55, z=z), *STEEL))

    return s3d.assembly("ss_rack_tool", board, rails, pegs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_tool_0.8x0.15x1.2.glb")
