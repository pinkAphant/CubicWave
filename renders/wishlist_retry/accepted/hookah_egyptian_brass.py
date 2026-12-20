"""Traditional Egyptian brass hookah with bell-shaped glass vase and leather hose."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
GLASS = ("glass", "#cde8f2")
CLAY = ("ceramic", "#9c342b")
LEATHER = ("leather", "#6a3228")


def build():
    parts = []
    with s3d.facets(12):
        # Turned brass base foot & bell-shaped glass vase
        foot = s3d.at(s3d.material(s3d.cylinder("hookah_base_foot", 240, 24), *BRASS), z=0)
        vase = s3d.at(s3d.material(s3d.cone("glass_vase", 120, 260, d2=210), *GLASS), z=24)
        vase_top = s3d.at(s3d.material(s3d.cylinder("vase_neck", 110, 40), *GLASS), z=284)
        parts.extend([foot, vase, vase_top])

        # Brass stem shaft, ash tray, and clay shisha bowl
        stem = s3d.at(s3d.material(s3d.cylinder("hookah_stem", 48, 340), *BRASS), z=324)
        tray = s3d.at(s3d.material(s3d.cylinder("ash_tray", 180, 18), *BRASS), z=420)
        bowl_neck = s3d.at(s3d.material(s3d.cone("clay_bowl", 48, 90, d2=96), *CLAY), z=630)
        parts.extend([stem, tray, bowl_neck])

    # Draped leather hose connecting vase to mouthpiece
    hose_pts = [
        (0, 0, 120),
        (130, -40, 80),
        (220, 20, 110),
        (180, 80, 260),
        (120, 60, 340),
    ]
    with s3d.facets(6):
        hose = s3d.material(s3d.wire("leather_hose", hose_pts, 26), *LEATHER)
        parts.append(hose)

    return s3d.assembly("hookah_egyptian_brass", *parts)
