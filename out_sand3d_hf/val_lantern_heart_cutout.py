import sand3d as s3d

WIDTH = 160
DEPTH = 160
HEIGHT = 310
METAL = ("painted_metal", "#faf7f2")
GLOW = ("light", "#ffb84d")


def build():
    parts = [s3d.at(s3d.material(s3d.box("lantern_base", 150, 150, 15), *METAL), z=0)]
    for i, (x, y) in enumerate([(-65, -65), (65, -65), (-65, 65), (65, 65)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"corner_pier_{i}", 10, 10, 190), *METAL), x=x, y=y, z=15))
    heart = [(0, -28), (-25, -7), (-32, 12), (-23, 28), (-10, 30), (0, 18), (10, 30), (23, 28), (32, 12), (25, -7)]
    for tag, y, angle in [("front", -65, 90)]:
        panel = s3d.at(s3d.box(f"{tag}_heart_panel", 120, 10, 150), y=y, z=35)
        cutter = s3d.at(s3d.extrude(f"{tag}_heart_cutter", s3d.poly(heart), 30), y=y + 15, z=90, rx=angle)
        panel = s3d.cut(panel, cutter)
        parts.append(s3d.material(panel, *METAL))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_lintel", 150, 150, 15), *METAL), z=205))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("pagoda_roof", 160, 55, d2=55), *METAL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_finial", 18, 15), *METAL), z=275))
    with s3d.facets(4):
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_glow", 55, 105), *GLOW), z=15))
    parts.append(s3d.material(s3d.wire("lantern_carry_handle", [(-30, 0, 275), (0, 0, 305), (30, 0, 275)], 10), *METAL))
    return s3d.assembly("val_lantern_heart_cutout", *parts)
