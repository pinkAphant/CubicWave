import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 480, 55, 280
BRASS = ("brass", "#d4a843")
LIGHT_BRASS = ("brass", "#e5c158")
RED = ("velvet", "#dc2626")
DARK = ("walnut", "#3b2418")


def build():
    plaque = s3d.at(s3d.material(s3d.box("carved_plaque", 480, 12, 280), *DARK), z=0)
    parts = [plaque]
    with s3d.facets(8):
        bow = s3d.wire("winged_recurve_bow", [(-190, -9, 35), (-140, -9, 70), (-120, -9, 140), (-140, -9, 210), (-190, -9, 250), (-110, -9, 195), (-85, -9, 140), (-110, -9, 85), (-190, -9, 35)], 14)
        parts.append(s3d.material(bow, *BRASS))
        string = s3d.wire("taut_bow_string", [(-190, -9, 35), (-45, -9, 140), (-190, -9, 250)], 10)
        parts.append(s3d.material(string, *LIGHT_BRASS))
        shaft = s3d.wire("crossed_arrow_shaft", [(-185, -34, 65), (155, -34, 220)], 12)
        parts.append(s3d.material(shaft, *LIGHT_BRASS))
    heart = [(0, -32), (-30, -4), (-30, 18), (-15, 30), (0, 16), (15, 30), (30, 18), (30, 4)]
    head = s3d.at(s3d.material(s3d.extrude("heart_arrowhead", s3d.poly(heart), 14), *RED), x=170, y=-28, z=210, rx=90, ry=-25)
    parts.append(head)
    for i, z in enumerate((54, 70, 86)):
        feather = s3d.at(s3d.material(s3d.box(f"arrow_fletching_{i}", 52, 10, 12), *LIGHT_BRASS), x=-150+i*8, y=-34-i*4, z=z, ry=-25)
        parts.append(feather)
    left_wing = [(-130, 0), (-180, 20), (-155, 42), (-205, 55), (-160, 70), (-125, 60)]
    wing = s3d.at(s3d.material(s3d.extrude("bow_carved_wing", s3d.poly(left_wing), 10), *BRASS), y=-6, z=105, rx=90)
    parts.append(wing)
    for i, (x, z) in enumerate(((-80, 108), (80, 183))):
        parts.append(s3d.at(s3d.material(s3d.box(f"arrow_standoff_{i}", 24, 30, 24), *BRASS), x=x, y=-20, z=z))
    return s3d.assembly("val_cupid_bow_arrow_plaque", *parts)
