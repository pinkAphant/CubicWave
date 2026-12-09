"""Rustic pine hinged cigar box with painted metal band trim and brass latch."""
import sand3d as s3d

PINE = ("pine", "#B48854")
RED_METAL = ("painted_metal", "#C84432")
BRASS = ("brass", "#C2983E")

W, D, H = 240, 180, 68


def build():
    parts = []
    # Hollowed pine box body (z=0..52)
    outer = s3d.at(s3d.material(s3d.box("cigar_box_body", W, D, 52), *PINE), z=0)
    inner = s3d.at(s3d.box("cigar_box_cavity", W - 20, D - 20, 44), z=10)
    parts.append(s3d.cut(outer, inner))

    # Red painted metal band trim around lower perimeter (z=12..24)
    band_f = s3d.at(s3d.material(s3d.box("metal_band_front", W + 8, 10, 12), *RED_METAL), y=-D // 2 - 1, z=12)
    band_b = s3d.at(s3d.material(s3d.box("metal_band_back", W + 8, 10, 12), *RED_METAL), y=D // 2 + 1, z=12)
    band_l = s3d.at(s3d.material(s3d.box("metal_band_left", 10, D + 8, 12), *RED_METAL), x=-W // 2 - 1, z=12)
    band_r = s3d.at(s3d.material(s3d.box("metal_band_right", 10, D + 8, 12), *RED_METAL), x=W // 2 + 1, z=12)
    parts.extend([band_f, band_b, band_l, band_r])

    # Hinged pine lid (z=52..68)
    lid = s3d.at(s3d.material(s3d.box("cigar_box_lid", W, D, 16), *PINE), z=52)
    parts.append(lid)

    # Brass front latch
    latch = s3d.at(s3d.material(s3d.box("brass_front_latch", 28, 10, 24), *BRASS), y=-D // 2 - 5, z=40)
    parts.append(latch)

    return s3d.assembly("cigar_box_wooden_empty", *parts)
