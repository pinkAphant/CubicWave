"""Matte-black straight mug with a four-finger brass knuckle-duster handle."""
import sand3d as s3d

WIDTH = 84
DEPTH = 92
HEIGHT = 108
WALL = 10
BLACK = ("ceramic", "#24262B")
BRASS = ("brass", "#D6AF4A")


def build():
    with s3d.facets(20):
        outer = s3d.extrude("straight_mug_body", s3d.rect(WIDTH, DEPTH), HEIGHT)
        cavity = s3d.at(s3d.extrude("mug_cavity_tool", s3d.rect(WIDTH - 2 * WALL, DEPTH - 2 * WALL), HEIGHT - WALL), z=WALL)
        body = s3d.at(s3d.material(s3d.cut(outer, cavity), *BLACK), z=0)

    handle_parts = []
    with s3d.facets(8):
        for i, z in enumerate((20, 44, 68, 92)):
            handle_parts.append(s3d.at(s3d.material(s3d.cylinder(f"knuckle_finger_{i}", 24, 48), *BRASS), x=WIDTH // 2 - 4, z=z, ry=90))
        handle_parts.append(s3d.at(s3d.material(s3d.box("knuckle_bridge", 12, 24, 96), *BRASS), x=WIDTH // 2 + 40, z=20))
    handle = s3d.group("brass_knuckle_handle", *handle_parts)

    return s3d.assembly("mug_knuckle_handle", body, handle)
