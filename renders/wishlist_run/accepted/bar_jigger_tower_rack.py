"""Minimalist `steel` (#383d43) display rack seated at z=0 holding three graduated `brass` (#c9a24b) Japanese-style double jiggers."""
import sand3d as s3d

STEEL = ("steel", "#383D43")
BRASS = ("brass", "#C9A24B")


def build():
    rack_base = s3d.at(s3d.material(s3d.box("rack_base", 120, 90, 12), *STEEL), z=0)
    rack_back = s3d.at(s3d.material(s3d.box("rack_back", 120, 12, 136), *STEEL), y=39, z=12)
    parts = [rack_base, rack_back]
    with s3d.facets(8):
        for i, (x, h) in enumerate(((-36, 48), (0, 64), (36, 80))):
            jigger = s3d.material(s3d.cone(f"jigger_{i}", 24, h, d2=48), *BRASS)
            parts.append(s3d.at(jigger, x=x, y=-8, z=12))
    return s3d.assembly("bar_jigger_tower_rack", *parts)
