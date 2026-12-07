"""Alert whitetail buck with a symmetric multi-tine antler rack, 680x1760x1680 mm."""
import sand3d as s3d

WIDTH = 680
DEPTH = 1760
HEIGHT = 1680
FAWN = ("leather", "#9C7047")
CREAM = ("fabric", "#E2D1AC")
WHITE = ("fabric", "#F4EDDA")
HOOF = ("rubber", "#2D2B28")
BONE = ("birch", "#D8C69E")
EYE = ("glossy_plastic", "#121516")


def build():
    parts = []
    for x, side in ((-145, "left"), (145, "right")):
        for y, end in ((-280, "front"), (420, "rear")):
            leg = s3d.loft(f"tapered_{end}_leg_{side}",
                           s3d.at(s3d.rect(48, 55), x=x, y=y, z=45),
                           s3d.at(s3d.rect(62, 75), x=x, y=y + (30 if end == "rear" else 0), z=470),
                           s3d.at(s3d.rect(92, 112), x=x, y=y + (20 if end == "rear" else 0), z=850))
            parts.append(s3d.material(leg, *FAWN))
            parts.append(s3d.at(s3d.material(s3d.box(f"planted_hoof_{end}_{side}", 66, 92, 45), *HOOF), x=x, y=y - 12, z=0))
    with s3d.facets(8):
        body = s3d.loft("streamlined_chamfered_chest_hindquarters",
                        s3d.at(s3d.ellipse(280, 650), y=80, z=720),
                        s3d.at(s3d.ellipse(420, 900), y=70, z=880),
                        s3d.at(s3d.ellipse(360, 840), y=85, z=1110),
                        s3d.at(s3d.ellipse(250, 610), y=60, z=1190))
    parts.append(s3d.material(body, *FAWN))
    parts.append(s3d.at(s3d.material(s3d.box("pale_cream_underbelly", 260, 590, 55), *CREAM), y=70, z=705))
    parts.append(s3d.at(s3d.material(s3d.wedge("white_tail_flag", 150, 360, 150), *WHITE), y=700, z=900))
    neck = s3d.loft("upright_alert_neck",
                    s3d.at(s3d.rect(270, 290), y=-285, z=960),
                    s3d.at(s3d.rect(205, 225), y=-390, z=1220),
                    s3d.at(s3d.rect(155, 175), y=-475, z=1390))
    parts.append(s3d.material(neck, *FAWN))
    parts.append(s3d.at(s3d.material(s3d.chamfer(s3d.box("buck_angular_head", 190, 260, 180), 25), *FAWN), y=-535, z=1260))
    parts.append(s3d.at(s3d.material(s3d.chamfer(s3d.box("buck_wedge_snout", 125, 245, 105), 20), *FAWN), y=-740, z=1260, rx=-8))
    parts.append(s3d.at(s3d.material(s3d.box("buck_dark_nose", 110, 35, 62), *HOOF), y=-862, z=1280))
    for sx, side in ((-1, "left"), (1, "right")):
        ear = s3d.extrude(f"large_oval_leaf_ear_{side}", s3d.poly([(-50, 0), (50, 0), (55, 115), (0, 230), (-55, 115)]), 28)
        parts.append(s3d.at(s3d.material(ear, *FAWN), x=sx * 120, y=-475, z=1260, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"buck_glossy_eye_{side}", 20, 18, 20), *EYE), x=sx * 94, y=-610, z=1360))
    with s3d.facets(6):
        beam = s3d.wire("right_main_antler_beam", [(65, -475, 1400), (145, -445, 1480), (220, -390, 1560), (329, -310, 1640)], 34)
        parts.append(s3d.material(beam, *BONE))
        parts.append(s3d.material(s3d.transform(s3d.copy(beam), mirror="x"), *BONE))
        for i, (x, y, z, dx, dy, dz) in enumerate(((140, -445, 1460, 20, -125, 115),
                                                  (215, -390, 1535, 35, -110, 125),
                                                  (275, -345, 1590, 40, 30, 84))):
            tine = s3d.wire(f"right_antler_tine_{i}", [(x, y, z), (x + dx, y + dy, z + dz)], 26)
            parts.append(s3d.material(tine, *BONE))
            parts.append(s3d.material(s3d.transform(s3d.copy(tine), mirror="x"), *BONE))
    return s3d.assembly("wild_forest_deer_buck", *parts)
