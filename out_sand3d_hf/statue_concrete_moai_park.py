"""Deadpan blunt-faceted monolithic concrete moai park head (1120x1280x2850 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#8F8A82")
ROCK = ("rock", "#8A4A3A")
MOSS = ("moss", "#4E6B34")


def build():
    pad = s3d.chamfer(s3d.at(s3d.box("collar_pad", 1120, 1280, 220), z=0), 16)
    parts = [s3d.material(pad, *CONCRETE)]
    tufts = [s3d.at(s3d.box("moss_tuft", 220, 220, 14), x=mx, y=my, z=214)
             for mx, my in ((-350, 300), (380, -280), (100, 480))]
    parts.append(s3d.material(s3d.join(tufts[0], tufts[1], tufts[2]), *MOSS))

    head = s3d.at(s3d.box("moai_head", 900, 800, 2430), z=220)
    head = s3d.chamfer(head, 60)
    head = s3d.cut(head,
                   s3d.at(s3d.box("socket_l", 220, 120, 180), x=-210, y=-390, z=2120),
                   s3d.at(s3d.box("socket_r", 220, 120, 180), x=210, y=-390, z=2120))
    parts.append(s3d.material(head, *CONCRETE))

    brow = s3d.at(s3d.box("brow_shelf", 940, 220, 160), y=-340, z=2330)
    nose = s3d.at(s3d.wedge("moai_nose", 180, 200, 430), y=-490, z=1720)
    lip = s3d.at(s3d.box("lip_ridge", 340, 70, 90), y=-410, z=1560)
    ear_l = s3d.at(s3d.box("moai_ear", 120, 150, 720), x=-470, z=1800)
    ear_r = s3d.at(s3d.box("moai_ear", 120, 150, 720), x=470, z=1800)
    face = s3d.join(brow, nose, lip, ear_l, ear_r)
    parts.append(s3d.material(face, *CONCRETE))

    with s3d.facets(10):
        topknot = s3d.at(s3d.cylinder("topknot_cap", 540, 200), x=25, z=2650)
    parts.append(s3d.material(topknot, *ROCK))

    return s3d.assembly("statue_concrete_moai_park", *parts)
