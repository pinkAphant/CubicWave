"""Classic chrome windproof flip-top lighter seated at z=0 with hinged lid open at 105 degrees, perforated chimney guard, and flint wheel."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
STEEL = ("brushed_steel", "#9AA2AA")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Main chrome body (38 x 14 x 42 at z=0)
    body = s3d.at(s3d.material(s3d.box("lighter_body", 38, 14, 42), *CHROME), z=0)
    parts.append(body)

    # Perforated chimney guard on top (z=42..58)
    guard = s3d.at(s3d.material(s3d.box("chimney_guard", 24, 10, 16), *STEEL), x=-4, z=42)
    parts.append(guard)

    # Brass flint wheel on +X side
    with s3d.facets(8):
        wheel = s3d.at(s3d.material(s3d.cylinder("flint_wheel", 10, 6), *BRASS), x=16, y=0, z=44, ry=90)
        parts.append(wheel)

    # Hinged lid open at 105 degrees on -X edge
    lid = s3d.at(s3d.material(s3d.box("flip_lid", 36, 14, 10), *CHROME), x=-19, z=42)
    lid = s3d.at(lid, ry=-105, anchor="+X-Z")
    parts.append(lid)

    return s3d.assembly("lighter_chrome_flip", *parts)
