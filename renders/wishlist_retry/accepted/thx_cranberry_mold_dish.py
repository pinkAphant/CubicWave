"""Cut-glass cranberry serving dish with ribbed jelly and knife."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
JELLY = ("glass", "#991b1b")
STEEL = ("chrome", "#d8e0e6")
WALNUT = ("walnut", "#5b3520")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("scalloped_serving_boat", 195, 42), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jelly_log", 72, 95), *JELLY), x=-22, z=20))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jelly_ridge_{i}", 80, 10), *JELLY), x=-22, z=28 + i * 20))
        parts.append(s3d.at(s3d.material(s3d.box("knife_blade", 18, 115, 10), *STEEL), x=62, y=-12, z=20))
        parts.append(s3d.at(s3d.material(s3d.box("knife_handle", 22, 65, 16), *WALNUT), x=62, y=77, z=20))
    return s3d.assembly("thx_cranberry_mold_dish", *parts)
