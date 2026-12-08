"""Towable stainless hotdog vendor cart with steam-well lids, condiment shelf, striped umbrella, and tow tongue."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D6")
DARK = ("painted_metal", "#23282D")
RED = ("fabric", "#C82824")
CREAM = ("fabric", "#EAE6DC")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Four 10-facet wheels seated at z=0
    with s3d.facets(10):
        for i, (wx, wy) in enumerate(((-480, -720), (480, -720), (-480, 720), (480, 720))):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{i}", 220, 64), *RUBBER), x=wx - 32, y=wy, z=110, ry=90)
            parts.append(wheel)

    # Brushed steel insulated cart body (1040 x 1920 x 820 at z=220..1040)
    body = s3d.at(s3d.material(s3d.box("cart_body", 1040, 1920, 820), *STEEL), x=0, y=0, z=220)
    parts.append(body)

    # Countertop with 4 recessed steam-well lids
    counter = s3d.at(s3d.material(s3d.box("countertop", 1080, 1960, 40), *STEEL), x=0, y=0, z=1040)
    parts.append(counter)
    with s3d.facets(8):
        for i, sy in enumerate((-600, -200, 200, 600)):
            lid = s3d.at(s3d.material(s3d.cylinder(f"steam_well_lid_{i}", 220, 24), *DARK), x=-240, y=sy, z=1080)
            parts.append(lid)

    # Side condiment shelf on +X
    shelf = s3d.at(s3d.material(s3d.box("condiment_shelf", 220, 960, 32), *STEEL), x=620, y=0, z=920)
    parts.append(shelf)

    # Striped red and cream fabric umbrella on mast reaching z=2160
    with s3d.facets(8):
        mast = s3d.at(s3d.material(s3d.cylinder("umbrella_mast", 44, 1120), *DARK), x=320, y=480, z=1040)
        parts.append(mast)
        for i in range(8):
            panel = s3d.at(
                s3d.material(s3d.wedge(f"umbrella_panel_{i}", 1200, 1200, 160), *(RED if i % 2 == 0 else CREAM)),
                x=320, y=480, z=2000, rz=i * 45,
            )
            parts.append(panel)

    # Tow tongue extending to y=-1070 (total Y = 2140 mm)
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 60, 260, 48), *DARK), x=0, y=-1020, z=220)
    parts.append(tongue)

    return s3d.assembly("trailer_hotdog_street_cart", *parts)
