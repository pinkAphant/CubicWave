"""Scalloped rooftop parapet wall topped with 9 lit diyas seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#D6C3A5")
CLAY = ("ceramic", "#A85A38")
FLAME = ("light", "#FFB838")


def build():
    parts = []
    # Main concrete parapet wall (1800 x 200 x 520)
    parts.append(s3d.at(s3d.material(s3d.box("parapet_wall", 1800, 200, 520), *CONCRETE), y=40, z=0))
    # 9 crenellated merlons along top (z=520..680)
    for i in range(9):
        mx = -800 + i * 200
        parts.append(s3d.at(s3d.material(s3d.box(f"merlon_{i}", 140, 200, 160), *CONCRETE), x=mx, y=40, z=520))
    # 9 glowing clay diyas seated on merlon tops (z=680)
    with s3d.facets(8):
        for i in range(9):
            mx = -800 + i * 200
            parts.append(s3d.at(s3d.material(s3d.cone(f"diya_{i}", 64, 36, d2=84), *CLAY), x=mx, y=-20, z=644))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 24, 48, d2=0), *FLAME), x=mx, y=-20, z=632))
    return s3d.assembly("wf_holi_rooftop_diya_parapet", *parts)
