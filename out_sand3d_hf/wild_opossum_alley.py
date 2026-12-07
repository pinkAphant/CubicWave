"""Grumpy blunt-faceted alley opossum shuffling at z=0 (220x680x240mm)."""
import sand3d as s3d

FUR = ("fabric", "#CFCFC8")
DARK = ("rubber", "#3A3A3A")
PINK = ("glossy_plastic", "#E8A0A8")
EYE = ("glossy_plastic", "#141414")
EAR = ("fabric", "#4A4A48")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_leg_{sx}", 44, 70), *DARK), x=sx * 66, y=95, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rear_leg_{sx}", 44, 70), *DARK), x=sx * 66, y=-110, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ear_{sx}", 48, 20), *EAR), x=sx * 40, y=190, z=220))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 14, 14, 14), *EYE), x=sx * 34, y=222, z=175))
        body = s3d.at(s3d.material(s3d.cylinder("scruffy_body", 220, 300), *FUR), y=-60, z=110, rx=-90)
        rump = s3d.at(s3d.material(s3d.cylinder("rump", 170, 100), *FUR), y=-140, z=100, rx=-90)
        head = s3d.at(s3d.material(s3d.cylinder("pale_head", 130, 90), *FUR), y=165, z=130)
        snout = s3d.at(s3d.material(s3d.cone("white_snout", 70, 108, d2=18), *FUR), y=225, z=110, rx=-90)
        nose = s3d.at(s3d.material(s3d.cylinder("pink_nose", 22, 16), *PINK), y=333, z=110, ry=90)
        tail1 = s3d.at(s3d.material(s3d.cone("tail_seg1", 50, 136, d2=36), *PINK), y=-136, z=55, rx=90)
        tail2 = s3d.at(s3d.material(s3d.cone("tail_seg2", 36, 68, d2=14), *PINK), y=-270, z=45, rx=90)
    parts += [body, rump, head, snout, nose, tail1, tail2]
    return s3d.assembly("wild_opossum_alley", *parts)
