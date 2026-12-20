"""Napkin-lined wicker basket holding eight golden Parker House rolls."""
import sand3d as s3d

WICKER = ("oak", "#b5895a")
LINER = ("velvet", "#ea580c")
ROLL = ("oak", "#d9a05b")


def build():
    parts = []
    with s3d.facets(8):
        # Oval braided wicker basket (260 x 190 x 100)
        basket_outer = s3d.at(
            s3d.material(s3d.extrude("basket_outer", s3d.ellipse(260, 190), 100), *WICKER),
            z=0,
        )
        basket_cav = s3d.at(
            s3d.extrude("basket_cavity", s3d.ellipse(224, 154), 92),
            z=12,
        )
        basket = s3d.cut(basket_outer, basket_cav)
        parts.append(basket)

        # Checkered velvet liner resting inside the cavity floor
        liner = s3d.at(
            s3d.material(s3d.box("velvet_liner", 220, 150, 14), *LINER),
            z=12,
        )
        parts.append(liner)

        # 8 golden Parker House rolls (4 x 2 grid)
        for i in range(4):
            for j in range(2):
                rx = -75 + i * 50
                ry = -36 + j * 72
                roll = s3d.at(
                    s3d.material(s3d.sphere(f"parker_roll_{i}_{j}", 68), *ROLL),
                    x=rx,
                    y=ry,
                    z=26,
                )
                parts.append(roll)

    return s3d.assembly("thx_bread_basket_dinner_rolls", *parts)
