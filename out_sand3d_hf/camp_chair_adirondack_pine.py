"""Iconic wide-arm slatted pine Adirondack porch chair (820x920x960 mm)."""
import sand3d as s3d

PINE = ("pine", "#B98A4E")
OAK = ("oak", "#8A6234")


def build():
    parts = []

    def slat(name, w, d, h, x, y, z, rx=0, mat=PINE):
        return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z, rx=rx), *mat)

    for sx in (-1, 1):
        parts.append(slat("front_leg", 70, 70, 560, sx * 335, -330, 0, mat=OAK))
        parts.append(slat("rear_runner", 70, 560, 80, sx * 335, 60, 68, rx=14, mat=OAK))
        parts.append(slat("back_stile", 60, 40, 760, sx * 300, 270, 204, rx=-12, mat=OAK))
        parts.append(slat("seat_rail", 60, 760, 40, sx * 280, -20, 430, mat=OAK))
        parts.append(slat("arm_paddle", 160, 800, 30, sx * 330, -60, 560))

    # 6 contoured seat slats sloping down toward the rear
    for i in range(6):
        parts.append(slat("seat_slat", 640, 100, 24, 0, -300 + i * 112, 460 - i * 11, rx=7))

    # fan of 7 tapered vertical backrest slats to a curved crest
    heights = (470, 515, 545, 570, 545, 515, 470)
    for i, hh in enumerate(heights):
        parts.append(slat("back_slat", 68, 24, hh, -270 + i * 90, 330, 400, rx=-12))
    parts.append(slat("crest_rail", 720, 30, 60, 0, 420, 895, rx=-12))

    return s3d.assembly("camp_chair_adirondack_pine", *parts)
