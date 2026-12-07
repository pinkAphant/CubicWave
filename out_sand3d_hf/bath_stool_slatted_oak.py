"""bath_stool_slatted_oak — 480x320x450 mm slatted oak spa bench, lower shelf, curved seat."""
import sand3d as s3d

OAK = ("oak", "#A47646")
RUBBER = ("rubber", "#25282C")

# gently arced seat-slat profile: (x=-z, y=y), 16 mm thick, 16 mm rise
SLAT = [(-450, -20), (-451, -10), (-452, 0), (-451, 10), (-450, 20),
        (-434, 20), (-435, 10), (-436, 0), (-435, -10), (-434, -20)]


def build():
    parts = []
    # four 40x40 oak legs, tops tucked just under the seat rails
    for sx, tagx in ((-1, "l"), (1, "r")):
        for sy, tagy in ((-1, "f"), (1, "b")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"leg_{tagx}{tagy}", 40, 40, 420), x=sx * 190, y=sy * 110, z=14), *OAK))
    # 14 mm black rubber foot pads (floor contact defines z=0)
    for sx, tagx in ((-1, "l"), (1, "r")):
        for sy, tagy in ((-1, "f"), (1, "b")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"foot_pad_{tagx}{tagy}", 60, 60, 14), x=sx * 210, y=sy * 110, z=0), *RUBBER))
    # lower slatted shelf at z=140..154 (clear 240 mm)
    for i in range(4):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"shelf_slat_{i}", 380, 48, 14), y=-72 + i * 48, z=140), *OAK))
    # side seat rails tying the slats, z=434..450
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"seat_rail_{tag}", 40, 300, 16), x=sx * 220, z=430), *OAK))
    # six softly curved slatted top-seat slats
    for i in range(6):
        slat = s3d.extrude(f"seat_slat_{i}", s3d.poly(SLAT), 440)
        slat = s3d.at(slat, ry=90, x=-220, y=-140 + i * 56)
        parts.append(s3d.material(slat, *OAK))
    return s3d.assembly("bath_stool_slatted_oak", *parts)
