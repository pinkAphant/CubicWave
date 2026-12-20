"""cockpit_fuzzy_dice_hanger — 140x80x160 mm pair of retro plush fuzzy dice on cord.

Two `velvet` (#c82824) cubes with `plastic` (#eae8e0) recessed pips hanging from a
`fabric` (#eae8e0) cord (`s3d.facets(8)`).
"""
import sand3d as s3d

RED = ("velvet", "#c82824")
CREAM = ("plastic", "#eae8e0")
CORD = ("fabric", "#eae8e0")

DIE = 56
DIE_Z = 0
CORD_Z = 154


def die(name, x, pips):
    body = s3d.material(s3d.at(s3d.box(name, DIE, DIE, DIE), x=x, z=DIE_Z), *RED)
    cuts = []
    for i, (px, py) in enumerate(pips):
        cuts.append(s3d.at(s3d.box(f"{name}_pip_cut_{i}", 12, 12, 12),
                           x=x + px, y=py, z=DIE_Z + DIE - 6))
    body = s3d.cut(body, *cuts)
    return body


def build():
    parts = []
    with s3d.facets(8):
        for i, cx in enumerate((-35, 35)):
            cord = s3d.material(
                s3d.at(s3d.cylinder(f"cord_{i}", 10, CORD_Z - (DIE_Z + DIE)),
                       x=cx, z=DIE_Z + DIE), *CORD)
            parts.append(cord)
    parts.append(s3d.material(
        s3d.at(s3d.box("cord_bar", 140, 12, 10), z=CORD_Z), *CORD))
    parts.append(die("die_left", -35, [(0, -14), (0, 14)]))
    parts.append(die("die_right", 35, [(-14, -14), (0, 0), (14, 14)]))
    return s3d.assembly("cockpit_fuzzy_dice_hanger", *parts)
