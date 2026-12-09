"""Three-tier brass mithai sweet platter stand with laddoos and barfi."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
SAFFRON = ("glossy_plastic", "#E89B2A")
BARFI = ("glossy_plastic", "#F2E6C9")
LEAF = ("brass", "#E8C860")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_base", 220, 24), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_rod", 28, 436), *BRASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tray_low", 320, 16), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tray_mid", 240, 16), *BRASS), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tray_top", 160, 16), *BRASS), z=360))
        parts.append(s3d.at(s3d.material(s3d.sphere("lad_1", 56), *SAFFRON), x=-60, y=-20, z=136))
        parts.append(s3d.at(s3d.material(s3d.sphere("lad_2", 56), *SAFFRON), x=0, y=20, z=136))
        parts.append(s3d.at(s3d.material(s3d.sphere("lad_3", 56), *SAFFRON), x=60, y=-20, z=136))
        parts.append(s3d.at(s3d.material(s3d.box("barfi_1", 56, 56, 32), *BARFI), x=-35, y=0, z=256))
        parts.append(s3d.at(s3d.material(s3d.box("barfi_2", 56, 56, 32), *BARFI), x=35, y=0, z=256))
        parts.append(s3d.at(s3d.material(s3d.box("barfi_leaf_1", 56, 56, 10), *LEAF), x=-35, y=0, z=288))
        parts.append(s3d.at(s3d.material(s3d.box("barfi_leaf_2", 56, 56, 10), *LEAF), x=35, y=0, z=288))
        parts.append(s3d.at(s3d.material(s3d.sphere("lad_top", 56), *SAFFRON), z=376))
    return s3d.assembly("wf_diwali_mithai_sweet_stand", *parts)
