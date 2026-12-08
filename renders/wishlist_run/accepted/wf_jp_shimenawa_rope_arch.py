"""Braided straw shimenawa sacred rope with shide zigzags seated at z=0."""
import sand3d as s3d

ROPE = ("oak", "#B89652")
SHIDE = ("birch", "#F4F2EC")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(6):
            x = -750 + i * 300
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rope_seg_{i}", 240, 300), *ROPE), x=x, z=120, ry=90))
        for i, x in enumerate((-600, -200, 200, 600)):
            parts.append(s3d.at(s3d.material(s3d.box(f"shide_{i}", 60, 12, 180), *SHIDE), x=x, z=0))
    return s3d.assembly("wf_jp_shimenawa_rope_arch", *parts)
