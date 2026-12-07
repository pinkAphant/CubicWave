"""ss_rack_weapon: 600 x 150 x 1500 weapon rack, 16 kg dynamic prop.

weapon_board (slate, 600 x 100 x 1500, y in [-25, +75]) carries the mass;
weapon_rails (orange, two 600 x 50 x 50 cradle bars at z 250..300 /
1050..1100) are proud 50 of the board front and define the envelope front
y -75; weapon_fins (steel, four 20 x 40 x 300 divider fins joined at
x=-180/-60/+60/+180, z 500..800) are proud 40 between the rails. No cuts, no
s3d.cylinder.
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85A2A")
SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "weapon_board",
    "mass_kg": {"weapon_board": 16.0},
    "root_extras": {
        "propRole": "weapon_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    board = s3d.material(
        s3d.at(s3d.box("weapon_board", 600, 100, 1500), y=25, z=0), *SLATE
    )
    rails = s3d.material(
        s3d.at(s3d.box("weapon_rails", 600, 50, 50), y=-50, z=250), *ORANGE
    )
    rails = s3d.join(rails, s3d.material(
        s3d.at(s3d.box("weapon_rail_b", 600, 50, 50), y=-50, z=1050), *ORANGE))

    fins = s3d.material(
        s3d.at(s3d.box("weapon_fins", 20, 40, 300), x=-180, y=-45, z=500), *STEEL
    )
    for name, x in zip(("weapon_fin_b", "weapon_fin_c", "weapon_fin_d"),
                       (-60, 60, 180)):
        fins = s3d.join(fins, s3d.material(
            s3d.at(s3d.box(name, 20, 40, 300), x=x, y=-45, z=500), *STEEL))

    return s3d.assembly("ss_rack_weapon", board, rails, fins)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_weapon_0.6x0.15x1.5.glb")
