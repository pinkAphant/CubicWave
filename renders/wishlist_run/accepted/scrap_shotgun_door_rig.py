"""Rust-style makeshift pipe-shotgun floor trap stand seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#886A48")
STEEL = ("steel", "#5C4030")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Wooden tripod stake base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_1", 36, 36, 320), *PINE), x=-140, y=-120, z=0, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_2", 36, 36, 320), *PINE), x=140, y=-120, z=0, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_3", 36, 36, 320), *PINE), x=0, y=140, z=0, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("tripod_cradle", 220, 180, 44), *PINE), z=280))

    # Twin-pipe steel slam-fire barrel aimed horizontally along Y
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("main_pipe_barrel", 48, 34, 480), *STEEL), y=-240, z=360, rx=-90))
        parts.append(s3d.at(s3d.material(s3d.tube("side_pipe_barrel", 42, 28, 420), *STEEL), x=42, y=-210, z=356, rx=-90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_trip_pulley", 56, 24), *BRASS), x=-24, y=160, z=360, ry=90))

    return s3d.assembly("scrap_shotgun_door_rig", *parts)
