"""Kagami-mochi twin rice-cake New Year offering on a pine sanbo tray."""
import sand3d as s3d

PINE = ("pine", "#C89D66")
CERAMIC = ("ceramic", "#F7F4EE")
ORANGE = ("painted_metal", "#E87A24")


def build():
    parts = []
    # Pine sanbo tray at z=0 (280 x 280 x 24)
    tray = s3d.at(s3d.material(s3d.box("sanbo_tray", 280, 280, 24), *PINE), z=0)
    parts.append(tray)

    # Two stacked white ceramic mochi cakes (140 mm dia, 48 mm tall each)
    with s3d.facets(12):
        mochi_bot = s3d.at(s3d.material(s3d.cylinder("mochi_cake_bottom", 140, 48), *CERAMIC), z=24)
        mochi_top = s3d.at(s3d.material(s3d.cylinder("mochi_cake_top", 124, 48), *CERAMIC), z=72)
        parts.extend([mochi_bot, mochi_top])

        # Orange daidai citrus on top (z=120..220)
        daidai = s3d.at(s3d.material(s3d.sphere("daidai_citrus", 100), *ORANGE), z=120)
        parts.append(daidai)

    return s3d.assembly("wf_jp_kagami_mochi_altar", *parts)
