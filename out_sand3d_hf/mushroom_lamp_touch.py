"""Mid-century chrome trumpet and opal mushroom touch lamp."""
import sand3d as s3d

CHROME = ("chrome", "#D6DCE2")
OPAL = ("light", "#FFF0D4")


def build():
    parts = []
    with s3d.facets(12):
        trumpet = s3d.poly([(0, 0), (64, 0), (64, 14), (42, 28), (25, 52), (15, 90), (13, 151), (0, 151)])
        parts.append(s3d.material(s3d.revolve("chrome_trumpet_stem", trumpet), *CHROME))
        parts.append(s3d.material(s3d.at(s3d.cylinder("opal_cap_neck", 34, 20), z=145), *OPAL))
        cap = s3d.poly([(0, 0), (78, 0), (82, 10), (77, 28), (63, 47), (40, 62), (0, 70)])
        parts.append(s3d.material(s3d.at(s3d.revolve("broad_opal_dome", cap), z=165), *OPAL))
    return s3d.assembly("mushroom_lamp_touch", *parts)
