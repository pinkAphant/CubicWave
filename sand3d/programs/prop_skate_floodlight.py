"""prop_skate_floodlight — 600 x 600 x 4800 skatepark stadium floodlight pole."""
import sand3d as s3d

W, D, H = 600, 600, 4800
STEEL = ("steel", "#525860")
HOUSING = ("painted_metal", "#27272a")
LAMP = ("light", "#fef08a")

PIECE_META = {"no_collider": ["lamp_face_l"]}


def build():
    plinth = s3d.at(s3d.box("plinth", W, D, 240), z=0)
    pole = s3d.at(s3d.extrude("pole", s3d.polygon(8, 170), 4320), z=240)
    crossbar = s3d.at(s3d.box("crossbar", 560, 110, 90), z=4520)
    steel = s3d.material(s3d.join(plinth, pole, crossbar), *STEEL)

    housings = s3d.material(
        s3d.join(
            s3d.at(s3d.box("lamp_box_l", 220, 180, 190), x=-170, y=-60, z=4610),
            s3d.at(s3d.box("lamp_box_r", 220, 180, 190), x=170, y=-60, z=4610),
        ),
        *HOUSING,
    )
    lamps = s3d.material(
        s3d.join(
            s3d.at(s3d.box("lamp_face_l", 180, 30, 150), x=-170, y=-160, z=4630),
            s3d.at(s3d.box("lamp_face_r", 180, 30, 150), x=170, y=-160, z=4630),
        ),
        *LAMP,
    )
    return s3d.group("prop_skate_floodlight", steel, housings, lamps)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/prop_skate_floodlight.glb")
