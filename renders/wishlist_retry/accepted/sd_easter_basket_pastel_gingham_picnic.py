"""Pastel Easter picnic hamper with twin hinged lids and leather strap."""
import sand3d as s3d

PINE = ("pine", "#C89E62")
GINGHAM = ("fabric", "#F4B8CC")
LEATHER = ("leather", "#8C5E3A")


def build():
    parts = []
    # Pine woven hamper base (460 x 340 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("hamper_base", 460, 340, 220), *PINE), z=0))
    # Pink gingham cloth lining visible at top
    parts.append(s3d.at(s3d.material(s3d.box("gingham_lining", 436, 316, 16), *GINGHAM), z=220))

    # Twin hinged lids (228 x 340 x 104 each)
    lid_l = s3d.at(s3d.material(s3d.box("lid_left", 228, 340, 104), *PINE), x=-115, z=236)
    lid_r = s3d.at(s3d.material(s3d.box("lid_right", 228, 340, 104), *PINE), x=115, z=236)
    parts.append(s3d.joint("lid_l_hinge", lid_l, on=s3d.bbox(parts[0], "-X+Z"), kind="revolute", axis="Y", range=(0, 95)))
    parts.append(s3d.joint("lid_r_hinge", lid_r, on=s3d.bbox(parts[0], "+X+Z"), kind="revolute", axis="Y", range=(-95, 0)))

    # Leather strap across front
    parts.append(s3d.at(s3d.material(s3d.box("leather_strap", 44, 16, 320), *LEATHER), y=-174, z=10))
    return s3d.assembly("sd_easter_basket_pastel_gingham_picnic", *parts)
