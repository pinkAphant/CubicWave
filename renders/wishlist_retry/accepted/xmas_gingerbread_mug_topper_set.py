import sand3d as s3d

CERAMIC = ("ceramic", "#faf7f2")
OAK = ("oak", "#9e6234")
COCOA = ("velvet", "#5b3020")


def build():
    parts = []
    with s3d.facets(8):
        for side, x in (("left", -60), ("right", 60)):
            mug = s3d.at(s3d.material(s3d.cylinder(f"holiday_mug_{side}", 76, 80), *CERAMIC), x=x, z=0)
            parts.append(mug)
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cocoa_surface_{side}", 64, 10), *COCOA), x=x, z=72))
            parts.append(s3d.at(s3d.material(s3d.torus(f"mug_handle_{side}", 42, 10), *CERAMIC), x=x + (43 if x > 0 else -43), z=40, rx=90))
    for side, x in (("left", -60), ("right", 60)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cookie_cottage_{side}", 58, 52, 34), *OAK), x=x, z=80))
        parts.append(s3d.at(s3d.material(s3d.wedge(f"cookie_roof_{side}", 64, 58, 16), *OAK), x=x, z=114))
    return s3d.assembly("xmas_gingerbread_mug_topper_set", *parts)
