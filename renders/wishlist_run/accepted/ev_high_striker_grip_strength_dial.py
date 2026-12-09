"""Vintage oak penny-arcade grip-tester high striker with brass handles and dial."""
import sand3d as s3d

OAK = ("oak", "#7C502C")
BRASS = ("brass", "#D4A83A")
STEEL = ("brushed_steel", "#B8C0C8")
DIAL_FACE = ("ceramic", "#F4F0E6")
NEEDLE = ("painted_metal", "#C82824")
BELL = ("brass", "#E0B43E")


def build():
    parts = []
    # Heavy oak base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth", 680, 620, 120), *OAK), z=0)
    parts.append(plinth)

    # Twin vertical oak side columns
    for side, sx in [("left", -270), ("right", 270)]:
        col = s3d.at(s3d.material(s3d.box(f"oak_column_{side}", 100, 120, 1320), *OAK), x=sx, z=120)
        parts.append(col)

    # Top crossbeam & striker tower mast
    crossbeam = s3d.at(s3d.material(s3d.box("top_crossbeam", 680, 140, 120), *OAK), z=1440)
    mast = s3d.at(s3d.material(s3d.box("striker_mast", 64, 64, 1320), *OAK), z=120)
    parts.extend([crossbeam, mast])

    # Circular analog needle gauge on front of mast
    with s3d.facets(12):
        gauge = s3d.at(s3d.material(s3d.cylinder("grip_gauge_dial", 220, 48), *DIAL_FACE), y=-44, z=1180, rx=90)
        needle = s3d.at(s3d.material(s3d.box("gauge_needle", 14, 16, 84), *NEEDLE), y=-54, z=1180)
        parts.extend([gauge, needle])

    # Twin brass squeeze handles on front of gauge
    for side, hx in [("left", -140), ("right", 140)]:
        handle = s3d.at(s3d.material(s3d.box(f"brass_squeeze_handle_{side}", 44, 44, 180), *BRASS), x=hx, y=-80, z=1090)
        parts.append(handle)

    # Striker head & top bell
    with s3d.facets(12):
        striker = s3d.at(s3d.material(s3d.cylinder("striker_head", 96, 120), *STEEL), z=1320)
        bell = s3d.at(s3d.material(s3d.cone("top_bell", 180, 120, d2=48), *BELL), z=1560)
        parts.extend([striker, bell])

    return s3d.assembly("ev_high_striker_grip_strength_dial", *parts)
