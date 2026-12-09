"""Woven willow bakery bread basket brimming with croissants and baguettes."""
import sand3d as s3d

WILLOW = ("oak", "#B58352")
LINER = ("fabric", "#F6F2E8")
DOUGH = ("oak", "#D49B58")
CRUST = ("oak", "#B87333")


def build():
    parts = []
    with s3d.facets(8):
        # Woven willow basket base and rim
        basket_base = s3d.at(s3d.material(s3d.cylinder("basket_base", 220, 24), *WILLOW), z=0)
        basket_rim = s3d.at(s3d.material(s3d.torus("basket_rim", 240, 24), *WILLOW), z=96)
        parts.extend([basket_base, basket_rim])

        # Vertical woven staves connecting base to rim
        for i in range(8):
            sx = -90 + i * 26
            stave = s3d.at(
                s3d.material(s3d.box(f"basket_stave_{i}", 14, 14, 96), *WILLOW),
                x=sx,
                y=-90,
                z=12,
            )
            parts.append(stave)

        # Cloth liner inside basket
        liner = s3d.at(s3d.material(s3d.cylinder("cloth_liner", 210, 16), *LINER), z=24)
        parts.append(liner)

        # 4 curved croissants resting on/over the basket rim
        croissant_specs = [
            (-60, -40, 10, -20),
            (50, -30, 14, 25),
            (-40, 50, 18, -15),
            (60, 40, 12, 30),
        ]
        for idx, (cx, cy, cz, rz) in enumerate(croissant_specs):
            croissant = s3d.at(
                s3d.material(s3d.cylinder(f"croissant_{idx}", 48, 110), *DOUGH),
                x=cx,
                y=cy,
                z=40 + cz,
                rx=90,
                rz=rz,
            )
            parts.append(croissant)

        # 2 crusty baguettes leaning across the basket
        for idx, bx in enumerate([-45, 45]):
            baguette = s3d.at(
                s3d.material(s3d.cylinder(f"baguette_{idx}", 44, 320), *CRUST),
                x=bx,
                y=-160,
                z=90,
                rx=-90,
            )
            parts.append(baguette)

    return s3d.assembly("food_croissant_bakery_basket", *parts)
