"""ss_rack_cargo: 1000 x 600 x 2000 cargo rack, 75 kg dynamic prop.

rack_frame (steel, four 60 x 60 x 2000 uprights joined at x=+-470, y=+-270)
carries the mass; rack_shelves (chalk, four 880 x 600 x 40 plates joined —
z 400/1000/1600 plus the 1960..2000 top deck) sit inset between the uprights so
no faces are coplanar; rack_braces (orange, two 880 x 40 x 40 straight bars at
z 720/1320 on the back plane) join the rear uprights. Box collider mode from
the queue. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "rack_frame",
    "mass_kg": {"rack_frame": 75.0},
    "root_extras": {
        "propRole": "cargo_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("rack_frame", 60, 60, 2000), x=470, y=270, z=0), *STEEL
    )
    for name, (x, y) in zip(("frame_upright_b", "frame_upright_c", "frame_upright_d"),
                            ((470, -270), (-470, 270), (-470, -270))):
        frame = s3d.join(frame, s3d.material(
            s3d.at(s3d.box(name, 60, 60, 2000), x=x, y=y, z=0), *STEEL))

    shelves = s3d.material(
        s3d.at(s3d.box("rack_shelves", 880, 600, 40), z=400), *CHALK, roughness=0.9
    )
    for name, z in (("shelf_b", 1000), ("shelf_c", 1600), ("shelf_d", 1960)):
        shelves = s3d.join(shelves, s3d.material(
            s3d.at(s3d.box(name, 880, 600, 40), z=z), *CHALK, roughness=0.9))

    braces = s3d.material(
        s3d.at(s3d.box("rack_braces", 880, 40, 40), y=270, z=720), *ORANGE
    )
    braces = s3d.join(braces, s3d.material(
        s3d.at(s3d.box("brace_b", 880, 40, 40), y=270, z=1320), *ORANGE))

    return s3d.assembly("ss_rack_cargo", frame, shelves, braces)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_cargo_1x0.6x2.glb")
