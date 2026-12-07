"""Graduated shelf lineup of 4 painted glossy-birch matryoshka nesting dolls."""
import sand3d as s3d

BIRCH = ("birch", "#D6B27E")
CREAM = ("glossy_plastic", "#F4ECE0")
CRIMSON = ("glossy_plastic", "#C9342C")
COBALT = ("glossy_plastic", "#2A5DA6")
MUSTARD = ("glossy_plastic", "#E5B23E")
EMERALD = ("glossy_plastic", "#2E7A50")

PLINTH_H = 10

# (name, x_center, diameter, height, scarf_material)
DOLLS = [
    ("crimson", -93, 84, 166, CRIMSON),
    ("cobalt", -10, 66, 128, COBALT),
    ("mustard", 57, 52, 96, MUSTARD),
    ("emerald", 115, 40, 68, EMERALD),
]


def build():
    parts = [
        s3d.at(s3d.material(s3d.box("matryoshka_plinth", 270, 84, PLINTH_H), *BIRCH), z=0)
    ]
    for name, cx, d, h, scarf_mat in DOLLS:
        with s3d.facets(12):
            r0 = s3d.at(s3d.circle(int(round(d * 0.65))), x=cx, z=PLINTH_H)
            r1 = s3d.at(s3d.circle(d), x=cx, z=PLINTH_H + int(round(h * 0.36)))
            r2 = s3d.at(s3d.circle(int(round(d * 0.72))), x=cx, z=PLINTH_H + int(round(h * 0.65)))
            r3 = s3d.at(s3d.circle(int(round(d * 0.36))), x=cx, z=PLINTH_H + h)
            body = s3d.material(s3d.loft(f"doll_body_{name}", r0, r1, r2, r3), *scarf_mat)
            parts.append(body)

        # Cream face and apron ovals (6-gon cylinders to stay well within tri_budget)
        with s3d.facets(6):
            face_d = max(14, int(round(d * 0.42)))
            face = s3d.at(
                s3d.material(s3d.cylinder(f"doll_face_{name}", face_d, 10), *CREAM),
                x=cx,
                y=-int(round(d * 0.30)),
                z=PLINTH_H + int(round(h * 0.64)),
                rx=90,
            )
            apron_d = max(16, int(round(d * 0.50)))
            apron = s3d.at(
                s3d.material(s3d.cylinder(f"doll_apron_{name}", apron_d, 10), *CREAM),
                x=cx,
                y=-int(round(d * 0.38)),
                z=PLINTH_H + int(round(h * 0.22)),
                rx=90,
            )
            parts.extend([face, apron])

    return s3d.assembly("decor_figurine_matryoshka_set", *parts)
