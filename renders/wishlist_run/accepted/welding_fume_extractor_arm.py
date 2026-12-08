"""Mobile welding fume-extractor filter cart with articulated snorkel arm."""
import sand3d as s3d

BLUE = ("painted_metal", "#385A78")
RUBBER = ("rubber", "#242628")
ALU = ("aluminium", "#969CA2")
STEEL = ("steel", "#34383E")

WIDTH = 640
DEPTH = 720
HEIGHT = 1950


def build():
    parts = []
    # 4 caster wheels (d=90, z=0..90)
    with s3d.facets(8):
        for wx in (-260, 260):
            for wy in (-300, 300):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 90, 44), *RUBBER),
                    x=wx - 22,
                    y=wy,
                    z=45,
                    ry=90,
                )
                parts.append(caster)

    # Main filter cabinet (640 x 620 x 1120 at z=90..1210)
    cab_outer = s3d.at(s3d.material(s3d.box("filter_cabinet", WIDTH, 620, 1120), *BLUE), z=90)
    parts.append(cab_outer)

    # Top counterbalanced rubber flex-duct boom (z=1210..1950)
    with s3d.facets(10):
        boom_v = s3d.at(
            s3d.material(s3d.cylinder("flex_boom_vertical", 110, 620), *RUBBER),
            x=180,
            y=120,
            z=1210,
        )
        boom_h = s3d.at(
            s3d.material(s3d.cylinder("flex_boom_horizontal", 110, 420), *RUBBER),
            x=180,
            y=120,
            z=1830,
            ry=-90,
        )
        parts.extend([boom_v, boom_h])

    # Flared aluminium capture hood at end of boom (z=1680..1950)
    with s3d.facets(14):
        hood = s3d.at(
            s3d.material(s3d.cone("capture_hood", 140, 270, d2=340), *ALU),
            x=-240,
            y=120,
            z=1680,
            ry=90,
        )
        parts.append(hood)

    return s3d.assembly("welding_fume_extractor_arm", *parts)
