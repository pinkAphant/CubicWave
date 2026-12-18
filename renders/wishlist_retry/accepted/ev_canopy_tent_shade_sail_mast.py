"""2800x2800x2900 mm stylized low-poly canopy tent (shade sail mast) seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
FABRIC = ("fabric", "#E88420")


def build():
    parts = []
    with s3d.facets(12):
        for i, (mx, my) in enumerate(((-1320, -1320), (1320, -1320), (-1320, 1320), (1320, 1320))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("foot_%d" % i, 160, 40), *STEEL), x=mx, y=my, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder("mast_%d" % i, 72, 2860), *STEEL), x=mx, y=my, z=40))
    sail = s3d.at(s3d.material(s3d.wedge("shade_sail", 2640, 2640, 240, top=120), *FABRIC), z=2660)
    parts.append(sail)
    return s3d.assembly("ev_canopy_tent_shade_sail_mast", *parts)
