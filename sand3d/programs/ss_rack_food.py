"""ss_rack_food: 600 x 400 x 1800 galley food rack, 55 kg dynamic prop.

food_frame (steel, four 60 x 60 x 1800 uprights joined at x=+-270, y=+-170)
carries the mass; food_shelves (chalk, five 480 x 400 x 40 plates joined at
z 300/700/1100/1500 plus the 1760..1800 top) sit inset between the uprights,
flush front-to-back with the upright outer faces but never coplanar. Rails
skipped per the work order. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "food_frame",
    "mass_kg": {"food_frame": 55.0},
    "root_extras": {
        "propRole": "food_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("food_frame", 60, 60, 1800), x=270, y=170, z=0), *STEEL
    )
    for name, (x, y) in zip(("food_upright_b", "food_upright_c", "food_upright_d"),
                            ((270, -170), (-270, 170), (-270, -170))):
        frame = s3d.join(frame, s3d.material(
            s3d.at(s3d.box(name, 60, 60, 1800), x=x, y=y, z=0), *STEEL))

    shelves = s3d.material(
        s3d.at(s3d.box("food_shelves", 480, 400, 40), z=300), *CHALK, roughness=0.9
    )
    for name, z in (("food_shelf_b", 700), ("food_shelf_c", 1100),
                    ("food_shelf_d", 1500), ("food_shelf_top", 1760)):
        shelves = s3d.join(shelves, s3d.material(
            s3d.at(s3d.box(name, 480, 400, 40), z=z), *CHALK, roughness=0.9))

    return s3d.assembly("ss_rack_food", frame, shelves)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_food_0.6x0.4x1.8.glb")
