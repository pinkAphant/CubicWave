"""Cottage spring flower window box with daffodils and hyacinths (960x260x380mm)."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
IRON = ("painted_metal", "#2A2E34")
SOIL = ("soil", "#4E3828")
DAF = ("plastic", "#FFE048")
HYA = ("plastic", "#F498B8")
LEAF = ("leaf", "#3A7A38")


def build():
    parts = []
    # Planter trough (960 x 220 x 180)
    bot = s3d.at(s3d.material(s3d.box("box_bot", 960, 220, 20), *PINE), z=0)
    front = s3d.at(s3d.material(s3d.box("box_front", 960, 20, 160), *PINE), y=-100, z=20)
    back = s3d.at(s3d.material(s3d.box("box_back", 960, 20, 160), *PINE), y=100, z=20)
    side_l = s3d.at(s3d.material(s3d.box("box_side_l", 20, 180, 160), *PINE), x=-470, z=20)
    side_r = s3d.at(s3d.material(s3d.box("box_side_r", 20, 180, 160), *PINE), x=470, z=20)
    soil = s3d.at(s3d.material(s3d.box("soil_bed", 916, 176, 120), *SOIL), z=20)
    parts.extend([bot, front, back, side_l, side_r, soil])

    # Iron brackets
    for bx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"bracket_{bx}", 24, 12, 140), *IRON), x=bx, y=-116, z=20))

    # Daffodils & hyacinths (z=140..380)
    with s3d.facets(6):
        for i, fx in enumerate((-320, -160, 0, 160, 320)):
            mat = DAF if i % 2 == 0 else HYA
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stem_{i}", 14, 160), *LEAF), x=fx, z=140))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"flower_{i}", 64), *mat), x=fx, z=290))

    return s3d.assembly("sd_butterfly_trellis_window_box_daffodils", *parts)
