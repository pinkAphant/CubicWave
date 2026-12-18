"""Double-lid wicker picnic hamper with checkered cloth, baguettes, and pastel plates."""
import sand3d as s3d

OAK = ("oak", "#B5895A")
PINK = ("velvet", "#EC4899")
WHITE = ("ceramic", "#FAF7F2")
MINT = ("ceramic", "#A7E8BD")
BREAD = ("oak", "#D49E5A")

WIDTH = 440
DEPTH = 310
HEIGHT = 280


def build():
    parts = []
    # Hollowed oak woven basket (440 x 310 x 160)
    basket_outer = s3d.at(
        s3d.material(s3d.box("basket_body", WIDTH, DEPTH, 160), *OAK),
        z=0,
    )
    basket_cav = s3d.at(
        s3d.box("basket_cavity", WIDTH - 24, DEPTH - 24, 150),
        z=14,
    )
    basket = s3d.cut(basket_outer, basket_cav)
    parts.append(basket)

    # Pink velvet gingham liner seated inside basket cavity
    liner = s3d.at(
        s3d.material(s3d.box("pink_velvet_liner", WIDTH - 28, DEPTH - 28, 24), *PINK),
        z=14,
    )
    parts.append(liner)

    # Pastel plates & baguettes inside basket
    with s3d.facets(8):
        for idx, (px, py, mat) in enumerate(((-120, -60, MINT), (120, -60, WHITE), (0, 70, PINK))):
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"pastel_plate_{idx}", 100, 14), *mat),
                x=px,
                y=py,
                z=38,
            )
            parts.append(plate)
        for idx, bx in enumerate((-140, 0, 140)):
            baguette = s3d.at(
                s3d.material(s3d.cylinder(f"baguette_{idx}", 34, 220), *BREAD),
                x=bx,
                y=-125,
                z=180,
                rx=90,
            )
            parts.append(baguette)

    # Twin hinged oak lids propped open (top at z=280)
    lid_front = s3d.at(
        s3d.material(s3d.box("lid_front", WIDTH, 14, 120), *OAK),
        y=-148,
        z=160,
    )
    lid_back = s3d.at(
        s3d.material(s3d.box("lid_back", WIDTH, 14, 120), *OAK),
        y=148,
        z=160,
    )
    lid_group = s3d.group("twin_lids", lid_front, lid_back)
    parts.append(s3d.joint("lid_hinge", lid_group, on=s3d.bbox(basket, "+Y+Z"), kind="revolute", axis="X", range=(0, 90)))

    return s3d.assembly("easter_picnic_basket_spring", *parts)
