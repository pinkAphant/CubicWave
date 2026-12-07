"""Brass-framed Wardian glass terrarium on a walnut tray with moss mound and plum orchid foliage."""
import sand3d as s3d

WALNUT = ("walnut", "#462A22")
BRASS = ("brass", "#CFA34D")
GLASS = ("glass", "#DFF1F6")
SOIL = ("soil", "#3E2C23")
MOSS = ("moss", "#4E7A44")
LEAF = ("leaf", "#3B6B3B")
ORCHID = ("glossy_plastic", "#7F2B6B")

TRAY_W = 420
TRAY_D = 320
TRAY_H = 54
FRAME_H = 340


def build():
    parts = []
    # Hollowed walnut planter tray seated at z=0
    tray_raw = s3d.box("walnut_tray", TRAY_W, TRAY_D, TRAY_H)
    tray_hollow = s3d.at(s3d.material(s3d.shell(tray_raw, 18, open="+Z"), *WALNUT), z=0)
    parts.append(tray_hollow)

    # Soil bed & moss mound inside tray
    soil_bed = s3d.at(s3d.material(s3d.box("soil_bed", TRAY_W - 44, TRAY_D - 44, 34), *SOIL), z=18)
    parts.append(soil_bed)
    with s3d.facets(10):
        moss_mound = s3d.at(s3d.material(s3d.dome("moss_mound", 220, 48), *MOSS), x=-30, y=10, z=52)
        parts.append(moss_mound)

        # Plum orchid stem & blossoms
        stem = s3d.at(s3d.material(s3d.cylinder("orchid_stem", 14, 210), *LEAF), x=-30, y=10, z=90, ry=10)
        parts.append(stem)
        for i, (ox, oy, oz) in enumerate([(-18, 10, 200), (6, -6, 240), (2, 16, 272)]):
            bloom = s3d.at(s3d.material(s3d.sphere(f"plum_orchid_{i}", 44), *ORCHID), x=ox, y=oy, z=oz)
            parts.append(bloom)

    # Four brass corner posts + top perimeter frame + glass panes (open frame <= 0.58 fill)
    frame_z = TRAY_H
    for i, (px, py) in enumerate([
        (-TRAY_W // 2 + 24, -TRAY_D // 2 + 24),
        (TRAY_W // 2 - 24, -TRAY_D // 2 + 24),
        (-TRAY_W // 2 + 24, TRAY_D // 2 - 24),
        (TRAY_W // 2 - 24, TRAY_D // 2 - 24),
    ]):
        post = s3d.at(s3d.material(s3d.box(f"brass_post_{i}", 18, 18, FRAME_H), *BRASS), x=px, y=py, z=frame_z)
        parts.append(post)

    # Glass panes on front/back/left/right
    front_glass = s3d.at(s3d.material(s3d.box("front_glass_pane", TRAY_W - 66, 6, FRAME_H - 16), *GLASS), x=0, y=-TRAY_D // 2 + 24, z=frame_z + 8)
    back_glass = s3d.at(s3d.material(s3d.box("back_glass_pane", TRAY_W - 66, 6, FRAME_H - 16), *GLASS), x=0, y=TRAY_D // 2 - 24, z=frame_z + 8)
    left_glass = s3d.at(s3d.material(s3d.box("left_glass_pane", 6, TRAY_D - 66, FRAME_H - 16), *GLASS), x=-TRAY_W // 2 + 24, y=0, z=frame_z + 8)
    right_glass = s3d.at(s3d.material(s3d.box("right_glass_pane", 6, TRAY_D - 66, FRAME_H - 16), *GLASS), x=TRAY_W // 2 - 24, y=0, z=frame_z + 8)
    parts.extend([front_glass, back_glass, left_glass, right_glass])

    # Brass pitched roof frame
    roof_raw = s3d.wedge("terrarium_roof", TRAY_W - 24, TRAY_D - 24, 110, top=80)
    roof_cut = s3d.at(s3d.box("roof_hollow_cut", TRAY_W - 64, TRAY_D - 64, 90), z=-4)
    roof_frame = s3d.at(s3d.material(s3d.cut(roof_raw, roof_cut), *BRASS), z=frame_z + FRAME_H)
    parts.append(roof_frame)

    return s3d.assembly("plm_orchid_terrarium", *parts)
