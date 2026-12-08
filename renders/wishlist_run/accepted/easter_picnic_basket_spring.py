"""Double-lid wicker picnic hamper with checkered cloth, baguettes, and pastel plates."""
import sand3d as s3d

W, D, H = 440, 310, 280
WICKER = ("oak", "#b5895a")
LINER = ("velvet", "#ec4899")
BREAD = ("oak", "#d4a359")
PLATE_A = ("ceramic", "#f5f0e6")
PLATE_B = ("ceramic", "#bae6fd")


def build():
    parts = []
    # Woven basket base (440 x 260 x 140 at y=+25)
    basket_outer = s3d.at(
        s3d.material(s3d.box("basket_outer", 440, 260, 140), *WICKER),
        x=0,
        y=25,
        z=0,
    )
    basket_cav = s3d.at(
        s3d.box("basket_cav", 400, 220, 120),
        x=0,
        y=25,
        z=20,
    )
    basket = s3d.cut(basket_outer, basket_cav)
    parts.append(basket)

    # Pink velvet gingham liner inside basket
    liner = s3d.at(
        s3d.material(s3d.box("velvet_liner", 396, 216, 24), *LINER),
        x=0,
        y=25,
        z=20,
    )
    parts.append(liner)

    # Pastel plates resting inside basket
    with s3d.facets(8):
        for i, (px, mat) in enumerate(((-110, PLATE_A), (110, PLATE_B))):
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"pastel_plate_{i}", 130, 16), *mat),
                x=px,
                y=25,
                z=44,
            )
            parts.append(plate)

        # Twin baguettes resting across the open basket
        for i, bx in enumerate((-60, 60)):
            baguette = s3d.at(
                s3d.material(s3d.cylinder(f"baguette_{i}", 44, 260), *BREAD),
                x=bx,
                y=-105,
                z=110,
                rx=-90,
            )
            parts.append(baguette)

    # Lower front lid (closed flat across front y=-155..-105, z=140..160)
    lid_front = s3d.at(
        s3d.material(s3d.box("lid_front", 440, 50, 20), *WICKER),
        x=0,
        y=-130,
        z=140,
    )
    parts.append(lid_front)

    # Upper rear lid propped open at 45 deg via s3d.joint('lid_hinge', ...)
    lid_rear = s3d.at(
        s3d.material(s3d.box("lid_rear", 440, 130, 20), *WICKER),
        x=0,
        y=95,
        z=140,
    )
    parts.append(s3d.joint("lid_hinge", lid_rear, on=s3d.bbox(basket, "+Y+Z"), kind="revolute", axis="X", range=(0, 90)))

    return s3d.assembly("easter_picnic_basket_spring", *parts)
