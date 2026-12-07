"""Bagged-ice insulated storefront chest merchandiser seated at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#EFF2EC")
BLUE = ("painted_metal", "#2368B8")
DARK = ("painted_metal", "#2B2E33")
ICE = ("snow", "#E8F4F8")
CHROME = ("chrome", "#D4DCE0")


def build():
    # Hollowed white insulated body (1442 x 752 x 900 at y=14, z=0)
    outer = s3d.at(s3d.material(s3d.box("chest_body", 1442, 752, 900), *WHITE), y=14, z=0)
    cavity = s3d.at(s3d.box("ice_bin_cavity", 1300, 610, 680), y=14, z=220)
    body = s3d.cut(outer, cavity)

    # Blue ICE side stripe (1450 x 760) and lower compressor vent recess
    stripe = s3d.at(s3d.material(s3d.box("ice_blue_stripe", 1450, 760, 90), *BLUE), y=14, z=540)
    vent = s3d.at(s3d.material(s3d.box("compressor_vent", 360, 14, 180), *DARK), x=440, y=-362, z=60)

    parts = [body, stripe, vent]

    # Frosted white snow ice-bag pillows inside bin
    for ix in range(3):
        for iy in range(2):
            bag = s3d.at(
                s3d.material(s3d.box(f"ice_bag_{ix}_{iy}", 380, 260, 180), *ICE),
                x=-400 + ix * 400,
                y=-140 + iy * 300,
                z=220,
            )
            parts.append(bag)

    # Sloped insulated top lid with chrome latch handle hinged along back edge (spans 780 mm Y)
    lid = s3d.at(s3d.material(s3d.box("chest_top_lid", 1446, 760, 160), *WHITE), y=10, z=900)
    latch = s3d.at(s3d.material(s3d.box("lid_latch_handle", 180, 28, 40), *CHROME), y=-376, z=920)
    lid_grp = s3d.group("ice_chest_lid_group", lid, latch)
    hinge = s3d.joint(
        "ice_chest_lid",
        lid_grp,
        on=s3d.bbox(body, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 85),
    )

    return s3d.assembly("bodega_ice_chest_merchandiser", *parts, hinge)
