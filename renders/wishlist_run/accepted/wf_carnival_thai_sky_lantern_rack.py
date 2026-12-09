"""Wooden festival rack of folded sky-lanterns seated at z=0: pine booth
hanging 8 cylindrical paper khom-loy lanterns."""
import sand3d as s3d

PINE = ("pine", "#b88f58")
PAPER = ("fabric", "#f7f4ee")
GLOW = ("light", "#ffd98a")


def build():
    parts = []
    for sx in (-585, 585):
        for sy in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"post_{sx}_{sy}", 80, 80, 1650), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 1250, 580, 60), *PINE), z=1590))
    parts.append(s3d.at(s3d.material(s3d.box("shelf", 1250, 580, 40), *PINE), z=800))
    with s3d.facets(8):
        for i in range(8):
            x = -490 + i * 140
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"lantern_{i}", 110, 220), *PAPER), x=x, y=0, z=1000))
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"lantern_glow_{i}", 90, 120), *GLOW), x=x, y=0, z=1050))
    return s3d.assembly("wf_carnival_thai_sky_lantern_rack", *parts)
