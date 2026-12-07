"""Scholarly marble library owl atop a stack of carved books (760x760x1680 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8A8580")
MARBLE = ("marble", "#E4DFD4")
MARBLE2 = ("marble", "#CFC8B8")
BRASS = ("brass", "#D8A84E")


def build():
    base = s3d.chamfer(s3d.at(s3d.box("pedestal_base", 760, 760, 120), z=0), 12)
    shaft = s3d.at(s3d.box("pedestal_shaft", 660, 660, 660), z=120)
    cutters = []
    for off in (-160, 160):
        cutters.append(s3d.at(s3d.box("flute", 40, 30, 620), x=off, y=-330, z=140))
        cutters.append(s3d.at(s3d.box("flute", 40, 30, 620), x=off, y=330, z=140))
        cutters.append(s3d.at(s3d.box("flute", 30, 40, 620), x=-330, y=off, z=140))
        cutters.append(s3d.at(s3d.box("flute", 30, 40, 620), x=330, y=off, z=140))
    shaft = s3d.cut(shaft, *cutters)
    pedestal = s3d.material(s3d.join(base, shaft), *CONCRETE)

    parts = [pedestal]
    for i, (rz, mat) in enumerate(((8, MARBLE), (-6, MARBLE2), (10, MARBLE))):
        book = s3d.chamfer(s3d.at(s3d.box("book_slab", 560 - i * 20, 400, 87),
                                  rz=rz, z=780 + i * 87), 10)
        parts.append(s3d.material(book, *mat))

    with s3d.facets(12):
        body = s3d.at(s3d.sphere("owl_body", 460), z=1041)
        body = s3d.cut(body,
                       s3d.at(s3d.sphere("eye_sock", 120), x=-100, y=-180, z=1330),
                       s3d.at(s3d.sphere("eye_sock", 120), x=100, y=-180, z=1330))
        wing_l = s3d.at(s3d.box("owl_wing", 90, 300, 340), x=-200, y=20, z=1100, ry=8)
        wing_r = s3d.at(s3d.box("owl_wing", 90, 300, 340), x=200, y=20, z=1100, ry=-8)
        pupil_l = s3d.at(s3d.sphere("brass_pupil", 70), x=-100, y=-140, z=1350)
        pupil_r = s3d.at(s3d.sphere("brass_pupil", 70), x=100, y=-140, z=1350)
        beak = s3d.at(s3d.wedge("owl_beak", 60, 90, 90), y=-230, z=1260, rx=180)
        tuft_l = s3d.at(s3d.cone("ear_tuft", 70, 230), x=-110, z=1450)
        tuft_r = s3d.at(s3d.cone("ear_tuft", 70, 230), x=110, z=1450)

    parts.append(s3d.material(body, *MARBLE))
    parts += [s3d.material(p, *MARBLE2) for p in (wing_l, wing_r, beak)]
    parts += [s3d.material(p, *BRASS) for p in (pupil_l, pupil_r)]
    parts += [s3d.material(p, *MARBLE) for p in (tuft_l, tuft_r)]
    return s3d.assembly("statue_marble_owl_library", *parts)
