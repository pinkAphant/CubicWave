"""Architectural square-prism glass water pipe seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#d6eef4")
ALU = ("aluminium", "#a2aab2")


def build():
    parts = []
    with s3d.facets(8):
        # Chamfered crystal base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("chamfered_crystal_base", 124, 24), *GLASS), z=0)
        parts.append(base)

        # Square-prism glass body (100 x 100 x 180)
        body = s3d.at(s3d.material(s3d.box("square_glass_body", 100, 100, 180), *GLASS), z=24)
        parts.append(body)

        # Aluminium collar
        collar = s3d.at(s3d.material(s3d.box("aluminium_collar", 108, 108, 24), *ALU), z=204)
        parts.append(collar)

        # Crisp geometric neck (18-gon to stay well under tri_budget)
        with s3d.facets(6):
            neck = s3d.at(s3d.material(s3d.cylinder("geometric_neck", 56, 112), *GLASS), z=228)
            parts.append(neck)

    return s3d.assembly("bong_square_arch", *parts)
