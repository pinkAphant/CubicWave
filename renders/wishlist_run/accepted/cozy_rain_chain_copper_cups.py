"""Freestanding garden display arch suspending a 6-cup copper lotus rain chain."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
COPPER = ("copper", "#C87338")
ROCK = ("rock", "#7A7E86")


def build():
    parts = []
    with s3d.facets(8):
        # Rock pebble catch basin seated at z=0
        basin = s3d.at(s3d.material(s3d.cylinder("pebble_catch_basin", 220, 48), *ROCK), z=0)
        parts.append(basin)

        # Steel stand base plate + vertical post + top arch arm (z=48..1250)
        base_plate = s3d.at(s3d.material(s3d.box("stand_base_plate", 140, 140, 16), *STEEL), x=0, y=0, z=48)
        post = s3d.at(s3d.material(s3d.box("stand_post", 36, 36, 1186), *STEEL), x=0, y=0, z=64)
        arm = s3d.at(s3d.material(s3d.box("stand_arch_arm", 220, 36, 36), *STEEL), x=0, y=0, z=1214)
        parts.extend([base_plate, post, arm])

        # 6 stacked flared copper lotus rain cups suspended along the post
        for i in range(6):
            cz = 160 + i * 165
            cup = s3d.at(s3d.material(s3d.cone("copper_lotus_cup_%d" % i, 36, 56, d2=96), *COPPER), x=0, y=0, z=cz)
            parts.append(cup)

    return s3d.assembly("cozy_rain_chain_copper_cups", *parts)
