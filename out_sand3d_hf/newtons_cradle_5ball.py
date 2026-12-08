import sand3d as s3d

WIDTH = 148
DEPTH = 118
HEIGHT = 146
WALNUT = ("walnut", "#5C3C24")
CHROME = ("chrome", "#D4DAE0")
STEEL = ("chrome", "#E4E8EC")


def build():
    base = s3d.at(s3d.material(s3d.extrude("chamfered_walnut_base", s3d.rect(148, 118, chamfer=6), 12), *WALNUT), z=0)
    parts = [base]
    with s3d.facets(4):
        for y in (-10, 10):
            for x in (-62, 62):
                parts.append(s3d.at(s3d.material(s3d.cylinder("tubular_frame_leg", 10, 122), *CHROME), x=x, y=y, z=12))
            parts.append(s3d.at(s3d.material(s3d.box("tubular_frame_crossbar", 124, 10, 12), *CHROME), y=y, z=134))
    with s3d.facets(3):
        for i, x in enumerate((-44, -22, 0, 22, 44)):
            parts.append(s3d.at(s3d.material(s3d.sphere("steel_ball_%d" % (i + 1), 22), *STEEL), x=x, z=28))
    for x in (-44, -22, 0, 22, 44):
        for y in (-10, 10):
            parts.append(s3d.at(s3d.material(s3d.box("suspension_cord", 10, 10, 94), *CHROME), x=x, y=y, z=40))
    return s3d.assembly("newtons_cradle_5ball", *parts)
