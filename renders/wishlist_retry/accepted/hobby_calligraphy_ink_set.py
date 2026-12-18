"""Wooden calligraphy box set with dip pen, inkwells, and wax seal (240x160x65 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
GLASS = ("glass", "#23262C")
OAK = ("oak", "#9C6B3B")
BRASS = ("brass", "#E0B43E")
WAX = ("glossy_plastic", "#B81D24")


def build():
    parts = []
    # Open walnut tray (240 x 160 x 24)
    tray_outer = s3d.at(s3d.box("tray_outer", 240, 160, 24), z=0)
    tray_cut = s3d.at(s3d.box("tray_cut", 220, 140, 18), z=8)
    parts.append(s3d.material(s3d.cut(tray_outer, tray_cut), *WALNUT))

    # Glass ink bottle seated on tray floor (z=8)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ink_bottle", 56, 48), *GLASS), x=-72, y=24, z=8))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ink_bottle_neck", 28, 16), *BRASS), x=-72, y=24, z=56))

    # Oak oblique penholder + brass nib
    parts.append(s3d.at(s3d.material(s3d.box("penholder", 14, 110, 12), *OAK), x=18, y=-10, z=8, rz=18))
    parts.append(s3d.at(s3d.material(s3d.wedge("brass_nib", 12, 26, 10), *BRASS), x=-12, y=-64, z=10, rz=18))

    # Red wax seal stamp
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wax_stamp_base", 34, 14), *WAX), x=76, y=-34, z=8))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wax_stamp_handle", 20, 32), *OAK), x=76, y=-34, z=22))

    return s3d.assembly("hobby_calligraphy_ink_set", *parts)
