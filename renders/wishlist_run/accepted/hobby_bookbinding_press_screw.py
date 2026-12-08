"""Cast-iron and oak nipping bookbinding press with twin guide posts and brass screw wheel."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
FABRIC = ("fabric", "#B81D24")
STEEL = ("steel", "#23262C")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    # Oak base (340 x 240 x 36 at z=0)
    base = s3d.at(s3d.material(s3d.box("oak_base", 340, 240, 36), *OAK), z=0)
    parts.append(base)

    # Fabric hardcover book resting on base
    book = s3d.at(s3d.material(s3d.box("fabric_book", 210, 150, 44), *FABRIC), x=-10, y=0, z=36)
    parts.append(book)

    # Oak platen pressing down on book
    platen = s3d.at(s3d.material(s3d.box("oak_platen", 240, 170, 32), *OAK), x=-10, y=0, z=80)
    parts.append(platen)

    # Twin steel guide posts (z=36..290)
    with s3d.facets(8):
        for side, px in [("left", -135), ("right", 135)]:
            post = s3d.at(s3d.material(s3d.cylinder(f"guide_post_{side}", 24, 254), *STEEL), x=px, y=0, z=36)
            parts.append(post)

    # Central brass screw wheel + threaded rod connecting platen to wheel
    with s3d.facets(8):
        rod = s3d.at(s3d.material(s3d.cylinder("screw_rod", 24, 120), *BRASS), x=-10, y=0, z=112)
        wheel = s3d.at(s3d.material(s3d.cylinder("screw_wheel", 110, 20), *BRASS), x=-10, y=0, z=232)
        parts.extend([rod, wheel])

    return s3d.assembly("hobby_bookbinding_press_screw", *parts)
