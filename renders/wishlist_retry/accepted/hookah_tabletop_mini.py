"""Compact pumpkin-vase glass mini hookah seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#d86a38")
CHROME = ("chrome", "#b8c0c8")
RUBBER = ("rubber", "#222529")


def build():
    with s3d.facets(12):
        vase = s3d.at(s3d.material(s3d.sphere("pumpkin_vase", 156), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("chrome_stem", 24, 180), *CHROME), z=120)
        tray = s3d.at(s3d.material(s3d.cylinder("scalloped_tray", 120, 14), *CHROME), z=110)
        bowl = s3d.at(s3d.material(s3d.cone("clay_bowl", 24, 44, d2=48), *RUBBER), z=276)
        hose = s3d.wire("rubber_hose", [(0, 0, 130), (60, 0, 110), (78, 0, 60)], 16)
        hose = s3d.material(hose, *RUBBER)
    return s3d.assembly("hookah_tabletop_mini", vase, stem, tray, bowl, hose)
