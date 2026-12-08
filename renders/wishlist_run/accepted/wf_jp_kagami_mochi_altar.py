"""Kagami-mochi twin rice-cake New Year offering with daidai citrus."""
import sand3d as s3d

PINE = ("pine", "#C89D66")
CERAMIC = ("ceramic", "#F7F4EE")
ORANGE = ("glossy_plastic", "#E87A24")
LEAF = ("leaf", "#2E6B34")


def build():
    parts = []
    with s3d.facets(12):
        tray = s3d.at(s3d.material(s3d.box("sanbo_tray", 280, 280, 24), *PINE), z=0)
        parts.append(tray)
        for i, (mx, my, mz) in enumerate(((-42, 0, 24), (42, 0, 24), (0, 0, 74))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"mochi_cake_{i}", 110, 50), *CERAMIC), x=mx, y=my, z=mz))
        parts.append(s3d.at(s3d.material(s3d.sphere("daidai_citrus", 76), *ORANGE), z=124))
        parts.append(s3d.at(s3d.material(s3d.box("citrus_leaf", 28, 12, 10), *LEAF), x=24, z=186))
    return s3d.assembly("wf_jp_kagami_mochi_altar", *parts)
