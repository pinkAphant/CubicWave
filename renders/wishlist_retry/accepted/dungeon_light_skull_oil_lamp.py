"""Skull-Bowl Oil Lamp with brass saucer base and burning wick spout."""
import sand3d as s3d

BRASS = ("brass", "#C89844")
BONE = ("plastic", "#DFD8C8")
FLAME = ("light", "#FF9828")


def build():
    parts = []
    with s3d.facets(8):
        # Brass saucer base seated at z=0
        saucer = s3d.at(
            s3d.material(s3d.cone("brass_saucer_base", 260, 44, d2=180), *BRASS),
            x=0,
            y=0,
            z=0,
        )
        # Hollowed skull oil reservoir
        skull_outer = s3d.at(
            s3d.material(s3d.cone("skull_reservoir", 150, 140, d2=190), *BONE),
            x=0,
            y=0,
            z=44,
        )
        skull_cav = s3d.at(
            s3d.cylinder("skull_reservoir_cavity", 110, 110),
            x=0,
            y=0,
            z=90,
        )
        skull = s3d.cut(skull_outer, skull_cav)

        # Eye sockets carved into front (-Y)
        eye_l = s3d.at(s3d.sphere("skull_eye_socket_l", 44), x=-42, y=-78, z=124)
        eye_r = s3d.at(s3d.sphere("skull_eye_socket_r", 44), x=42, y=-78, z=124)
        skull = s3d.cut(skull, eye_l, eye_r)

        # Nose bridge ridge
        nose_ridge = s3d.at(
            s3d.material(s3d.wedge("skull_nose_ridge", 34, 34, 48), *BONE),
            x=0,
            y=-82,
            z=104,
        )

        # Burning wick spout on +Y side
        spout = s3d.at(
            s3d.material(s3d.cone("wick_spout", 56, 76, d2=34), *BRASS),
            x=0,
            y=92,
            z=110,
            rx=-35,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("wick_flame", 28, 64, d2=4), *FLAME),
            x=0,
            y=124,
            z=164,
            rx=-18,
        )

        parts.extend([saucer, skull, nose_ridge, spout, flame])

    return s3d.assembly("dungeon_light_skull_oil_lamp", *parts)
