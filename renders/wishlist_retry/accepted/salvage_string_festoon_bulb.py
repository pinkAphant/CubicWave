"""Wasteland bunker festoon cage-bulb light bar with four amber Edison bulbs."""
import sand3d as s3d

RUBBER = ("rubber", "#222426")
STEEL = ("steel", "#787e84")
AMBER = ("light", "#ffbb44")

WIDTH = 1200
DEPTH = 140
HEIGHT = 240


def build():
    parts = []
    # Horizontal heavy rubber cable beam at z=180..204
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("festoon_cable_beam", 24, WIDTH), *RUBBER), x=-WIDTH // 2, z=192, ry=90))

    # Four wire-caged amber Edison bulbs spaced every 320 mm
    for i in range(4):
        bx = -480 + i * 320
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bulb_socket_{i}", 28, 24), *STEEL), x=bx, z=168))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"edison_bulb_{i}", 56), *AMBER), x=bx, z=116))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bulb_cage_{i}", 64, 10), *STEEL), x=bx, z=106))

    return s3d.assembly("salvage_string_festoon_bulb", *parts)
