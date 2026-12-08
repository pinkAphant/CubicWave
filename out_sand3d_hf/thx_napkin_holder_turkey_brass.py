"""Cast-brass turkey napkin holder, 150 x 75 x 125 mm."""
import sand3d as s3d

W, D, H = 150, 75, 125
BRASS = ("brass", "#c99b45")
FABRIC = ("fabric", "#ea580c")


def build():
    base = s3d.at(s3d.material(s3d.box("rectangular_base", W, D, 10), *BRASS), z=0)
    outline = [(-65, 0), (-65, 58), (-58, 82), (-45, 102), (-27, 112),
               (-8, 115), (5, 103), (12, 82), (20, 72), (29, 79),
               (34, 93), (43, 91), (39, 76), (48, 66), (39, 55),
               (29, 54), (24, 28), (17, 0)]
    parts = [base]
    with s3d.facets(8):
        for side, y in enumerate((-27, 27)):
            turkey = s3d.extrude("pierced_turkey_%d" % side, s3d.poly(outline), 10)
            for x, z, dia in ((-35, 75, 24),):
                cutter = s3d.at(s3d.cylinder("piercing", dia, 20), x=x, y=z, z=-5)
                turkey = s3d.cut(turkey, cutter)
            turkey = s3d.at(turkey, y=y, z=10, rx=90)
            parts.append(s3d.material(turkey, *BRASS))
    napkins = s3d.at(s3d.material(s3d.box("dinner_napkin_stack", 88, 42, 62), *FABRIC), z=10)
    parts.append(napkins)
    return s3d.assembly("thx_napkin_holder_turkey_brass", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/thx_napkin_holder_turkey_brass.glb")
