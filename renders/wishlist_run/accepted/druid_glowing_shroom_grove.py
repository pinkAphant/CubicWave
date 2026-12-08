"""Glowing Blue Shroom Cluster 880x820x940 mm seated at z=0."""
import sand3d as s3d

BARK = ("bark", "#5A422C")
MOSS = ("moss", "#3E6B35")
CAP = ("light", "#48D8FF")
STEM = ("bark", "#7A6248")


def build():
    parts = []
    with s3d.facets(8):
        log = s3d.cylinder("fallen_log", 240, 880)
        parts.append(s3d.at(s3d.material(log, *BARK), x=-440, z=120, ry=90))
        for i, (mx, my, mh, cd) in enumerate(((-220, 0, 420, 260), (-40, 60, 560, 300), (120, -40, 480, 280), (260, 40, 380, 240), (-120, -80, 320, 200), (40, -90, 280, 180), (200, -100, 240, 160))):
            stem = s3d.cylinder(f"stem_{i}", 48, mh)
            parts.append(s3d.at(s3d.material(stem, *STEM), x=mx, y=my, z=180))
            cap = s3d.dome(f"cap_{i}", cd, cd // 2)
            parts.append(s3d.at(s3d.material(cap, *CAP), x=mx, y=my, z=180 + mh))
    return s3d.assembly("druid_glowing_shroom_grove", *parts)
