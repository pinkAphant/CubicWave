"""Luminous golden-yellow faceted ornamental pond koi (180x440x145 mm, base at z=0).

Plump metallic-gold torpedo loft curving gently right with cream fan pectoral fins,
a swept dorsal sail, blunt snout with glossy black eyes, and a long split ribbon tail.
"""
import sand3d as s3d

GOLD = ("glossy_plastic", "#E8B73A")
GOLD_DARK = ("brass", "#C9922E")
CREAM = ("ceramic", "#F4EAD2")
EYE = ("glossy_plastic", "#101012")


def _sec(w, h, y, dx, z):
    return s3d.at(s3d.ellipse(w, h), x=dx, y=y, z=z, rx=90)


def build():
    secs = [(-175, 0, 24, 28, 24), (-160, 0, 34, 38, 28), (-105, 8, 78, 78, 46), (-45, 16, 124, 106, 56),
            (15, 18, 158, 116, 58), (75, 10, 140, 102, 54), (135, 0, 104, 78, 44),
            (190, -6, 58, 50, 34)]
    with s3d.facets(8):
        body = s3d.loft("gold_koi_body", *[_sec(w, h, y, dx, z)
                                           for y, dx, w, h, z in secs])
    body = s3d.material(body, *GOLD)

    fin_l = s3d.at(s3d.material(s3d.wedge("pectoral_fan", 12, 92, 50), *CREAM),
                   x=-55, y=36, z=12, ry=28, rz=30)
    fin_r = s3d.at(s3d.material(s3d.wedge("pectoral_fan", 12, 92, 50), *CREAM),
                   x=55, y=36, z=12, ry=-28, rz=-30)

    dorsal = s3d.at(s3d.material(s3d.wedge("dorsal_sail", 12, 130, 38), *CREAM),
                    x=8, y=0, z=107)

    eye_l = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=-32, y=164, z=48)
    eye_r = s3d.at(s3d.material(s3d.box("eye", 14, 14, 14), *EYE), x=32, y=164, z=48)

    ribbon_l = s3d.at(s3d.material(s3d.wedge("ribbon_tail", 10, 80, 60), *CREAM),
                      x=-2, y=-210, z=6, rz=6)
    ribbon_r = s3d.at(s3d.material(s3d.wedge("ribbon_tail", 10, 80, 60), *CREAM),
                      x=2, y=-210, z=10, rz=-6)

    return s3d.assembly("wild_koi_fish_gold",
                        body, fin_l, fin_r, dorsal, eye_l, eye_r,
                        ribbon_l, ribbon_r)
