"""Wooden calligraphy box set with dip pen, inkwells, and wax seal (240x160x65 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
GLASS = ("glass", "#23262C")
OAK = ("oak", "#9C6B3B")
BRASS = ("brass", "#E0B43E")
WAX = ("glossy_plastic", "#B81D24")


def build():
    parts = []
    # Shallow walnut tray (240 x 160 x 22)
    tray = s3d.at(s3d.material(s3d.box("walnut_tray", 240, 160, 22), *WALNUT), z=0)
    parts.append(tray)

    # Glass ink bottle seated on tray
    with s3d.facets(8):
        ink_bottle = s3d.at(s3d.material(s3d.cylinder("glass_ink_bottle", 56, 48), *GLASS), x=-72, y=24, z=22)
        parts.append(ink_bottle)

    # Oak oblique penholder + brass nib
    holder = s3d.at(s3d.material(s3d.box("oak_penholder", 16, 130, 12), *OAK), x=18, y=-4, z=22, rz=18)
    nib = s3d.at(s3d.material(s3d.wedge("brass_nib", 12, 24, 10), *BRASS), x=4, y=-68, z=24, rz=18)
    parts.extend([holder, nib])

    # Red wax seal stamp
    with s3d.facets(8):
        wax_stamp = s3d.at(s3d.material(s3d.cylinder("wax_seal_stamp", 34, 36), *WAX), x=76, y=28, z=22)
        parts.append(wax_stamp)

    return s3d.assembly("hobby_calligraphy_ink_set", *parts)
