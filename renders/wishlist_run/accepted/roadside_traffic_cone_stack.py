"""Nested stack of five orange traffic cones with reflective collars."""
import sand3d as s3d

ORANGE = ("plastic", "#e86824")
WHITE = ("plastic", "#eae8e0")

BASE_W = 380
BASE_H = 30
CONE_H = 960


def build():
    parts = []
    with s3d.facets(12):
        for i in range(5):
            z_off = i * 120
            scale = 1.0 - i * 0.12
            bw = int(BASE_W * scale)
            base = s3d.at(
                s3d.material(s3d.box(f"cone_base_{i}", bw, bw, BASE_H), *ORANGE),
                z=z_off,
            )
            cone = s3d.at(
                s3d.material(s3d.cone(f"cone_body_{i}", bw - 20, CONE_H - BASE_H, d2=24), *ORANGE),
                z=z_off + BASE_H,
            )
            collar = s3d.at(
                s3d.material(s3d.cylinder(f"cone_collar_{i}", 160, 40), *WHITE),
                z=z_off + 320,
            )
            parts.extend([base, cone, collar])

    return s3d.assembly("roadside_traffic_cone_stack", *parts)
