"""Coastal-teal Adirondack lounge chair with matching slatted ottoman (820x1460x960 mm)."""
import sand3d as s3d

TEAL = ("birch", "#2E7D7B")
TEAL_M = ("painted_metal", "#2E7D7B")


def build():
    parts = []

    def slat(name, w, d, h, x, y, z, rx=0, mat=TEAL):
        return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z, rx=rx), *mat)

    # chair frame (front toward -Y)
    for sx in (-1, 1):
        parts.append(slat("front_leg", 70, 70, 560, sx * 335, -420, 0, mat=TEAL_M))
        parts.append(slat("rear_runner", 70, 560, 80, sx * 335, 60, 68, rx=14, mat=TEAL_M))
        parts.append(slat("back_stile", 60, 40, 760, sx * 300, 270, 204, rx=-12, mat=TEAL_M))
        parts.append(slat("seat_rail", 60, 800, 40, sx * 280, -80, 430, mat=TEAL_M))
        parts.append(slat("arm_paddle", 160, 840, 30, sx * 330, -100, 560))

    # seat slats sloping down toward rear
    for i in range(6):
        parts.append(slat("seat_slat", 640, 92, 24, 0, -380 + i * 118, 460 - i * 10, rx=6))

    # fanned backrest slats with curved crest
    heights = (470, 515, 545, 570, 545, 515, 470)
    for i, hh in enumerate(heights):
        parts.append(slat("back_slat", 66, 24, hh, -270 + i * 90, 330, 400, rx=-12))
    parts.append(slat("crest_rail", 700, 30, 60, 0, 420, 895, rx=-12))

    # ottoman (y=340..940) linked to the chair runners
    for sx in (-1, 1):
        for oy in (420, 900):
            parts.append(slat("ottoman_leg", 50, 50, 300, sx * 330, oy, 0, mat=TEAL_M))
        parts.append(slat("ottoman_rail", 44, 580, 50, sx * 330, 630, 200, mat=TEAL_M))
        parts.append(slat("ottoman_link", 36, 200, 44, sx * 330, 300, 190, mat=TEAL_M))
    for i in range(5):
        parts.append(slat("ottoman_slat", 720, 95, 24, 0, 430 + i * 116, 250, rx=8))

    return s3d.assembly("camp_chair_adirondack_ottoman_set", *parts)
