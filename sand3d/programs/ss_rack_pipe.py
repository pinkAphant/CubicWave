"""ss_rack_pipe: 1500 x 300 x 500 pipe rack, 30 kg dynamic prop.

pipe_frame (steel, two 60 x 300 x 40 feet at x=+-720 joined with four 60 x 60 x
460 uprights at x=+-720, y=+-45, z 40..500) carries the mass; pipe_cradles
(orange, two 1500 x 60 x 60 bars at z 280..340 / 420..480) span the full 1500
width and abut the upright inner faces at y=+-15. Feet reach y +-150 for the
300 envelope. No cuts, no s3d.cylinder.
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85A2A")
STEEL = ("steel", "#a8abb0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "pipe_frame",
    "mass_kg": {"pipe_frame": 30.0},
    "root_extras": {
        "propRole": "pipe_rack",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": [],
}


def build():
    frame = s3d.material(
        s3d.at(s3d.box("pipe_frame", 60, 300, 40), x=720, z=0), *STEEL
    )
    frame = s3d.join(frame, s3d.material(
        s3d.at(s3d.box("pipe_foot_b", 60, 300, 40), x=-720, z=0), *STEEL))
    for name, (x, y) in zip(("pipe_post_b", "pipe_post_c", "pipe_post_d",
                             "pipe_post_e"),
                            ((720, 45), (720, -45), (-720, 45), (-720, -45))):
        frame = s3d.join(frame, s3d.material(
            s3d.at(s3d.box(name, 60, 60, 460), x=x, y=y, z=40), *STEEL))

    cradles = s3d.material(
        s3d.at(s3d.box("pipe_cradles", 1500, 60, 60), z=280), *ORANGE
    )
    cradles = s3d.join(cradles, s3d.material(
        s3d.at(s3d.box("pipe_cradle_b", 1500, 60, 60), z=420), *ORANGE))

    return s3d.assembly("ss_rack_pipe", frame, cradles)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_rack_pipe_1.5x0.3x0.5.glb")
