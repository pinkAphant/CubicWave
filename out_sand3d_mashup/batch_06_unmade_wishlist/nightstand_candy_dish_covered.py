"""Lidded pedestal glass apothecary candy jar with finial knob and mints (135x135x185 mm)."""
import sand3d as s3d

GLASS = ("glass", "#EAF7FA")
MINT_W = ("glossy_plastic", "#F4F8F8")
MINT_G = ("glossy_plastic", "#42C486")


def build():
    parts = []
    with s3d.facets(10):
        jar_prof = s3d.poly([(44, 0), (48, 10), (18, 28), (18, 46), (64, 72), (64, 128), (56, 128), (56, 74), (10, 50), (0, 50), (0, 0)])
        parts.append(s3d.material(s3d.revolve("apothecary_jar", jar_prof), *GLASS))
        lid_prof = s3d.poly([(0, 128), (66, 128), (60, 148), (22, 162), (16, 178), (0, 184)])
        parts.append(s3d.material(s3d.revolve("apothecary_lid", lid_prof), *GLASS))
    with s3d.facets(8):
        for i, (mx, my, mz) in enumerate(((-18, -12, 66), (18, -8, 68), (0, 20, 70), (-12, 14, 88), (16, 10, 90), (0, -14, 92))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mint_{i}", 24), *(MINT_W if i % 2 == 0 else MINT_G)), x=mx, y=my, z=mz))
    return s3d.assembly("nightstand_candy_dish_covered", *parts)
