"""Red steel toy wagon loaded with hay and pumpkins."""
import sand3d as s3d

RED = ("painted_metal", "#B82525")
RUBBER = ("rubber", "#1E2226")
OAK = ("oak", "#D9A05B")
PUMPKIN = ("painted_metal", "#E07B24")
GOURD = ("painted_metal", "#4E7A3A")

W, D, H = 580, 320, 340


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-220, -130), (-220, 130), (220, -130), (220, 130))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 120, 36), *RUBBER), x=wx, y=wy, z=60, rx=90))
    bed = s3d.at(s3d.material(s3d.box("wagon_bed", 520, 240, 120), *RED), z=100)
    parts.append(bed)
    parts.append(s3d.at(s3d.material(s3d.box("wagon_side_l", 520, 20, 120), *RED), y=-110, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("wagon_side_r", 520, 20, 120), *RED), y=110, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("wagon_end_l", 20, 200, 120), *RED), x=-250, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("wagon_end_r", 20, 200, 120), *RED), x=250, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("pull_handle", 20, 20, 200), *RED), x=260, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("hay_load", 460, 180, 60), *OAK), z=220))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_1", 110), *PUMPKIN), x=-120, z=230))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_2", 90), *PUMPKIN), x=20, z=250))
        parts.append(s3d.at(s3d.material(s3d.sphere("gourd_3", 70), *GOURD), x=140, z=270))
    return s3d.assembly("thx_wagon_mini_hay_pumpkins", *parts)
