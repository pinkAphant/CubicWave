"""Coiled steel-cable speed jump rope with knurled aluminum handles."""
import sand3d as s3d

ALU = ("aluminium", "#D42626")
CHROME = ("chrome", "#D8DEE6")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        for side, hx in [("left", -62), ("right", 62)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"handle_{side}", 26, 118), *ALU), x=hx, z=12))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"swivel_{side}", 18, 22), *CHROME), x=hx, z=130))
        parts.append(s3d.at(s3d.material(s3d.torus("coiled_cable", 118, 10), *RUBBER), z=12))
        parts.append(s3d.at(s3d.material(s3d.torus("coil_inner", 92, 10), *RUBBER), z=22))
    return s3d.assembly("hobby_jump_rope_speed_stand", *parts)
