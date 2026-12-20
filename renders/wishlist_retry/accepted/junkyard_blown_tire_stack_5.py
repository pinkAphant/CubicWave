"""Crooked stack of five worn scrap tires."""
import sand3d as s3d

RUBBER = ("rubber", "#222428")
DIAMETER = 720
WIDTH = 220


def build():
    parts = []
    offsets = [(0, 0), (20, -10), (-15, 15), (25, 10), (-10, -20)]
    with s3d.facets(14):
        for i, (dx, dy) in enumerate(offsets):
            parts.append(s3d.at(s3d.material(s3d.tube(f"scrap_tire_{i}", DIAMETER, 420, WIDTH), *RUBBER), x=dx, y=dy, z=i * WIDTH))
    return s3d.assembly("junkyard_blown_tire_stack_5", *parts)
