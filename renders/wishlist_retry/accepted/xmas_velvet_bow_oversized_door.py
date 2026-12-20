"""Oversized plush red velvet holiday door bow with sculpted loops and tails."""
import sand3d as s3d

VELVET = ("velvet", "#B82525")


def build():
    parts = []
    with s3d.facets(8):
        # Center puffed knot seated at z=0
        knot = s3d.at(
            s3d.material(s3d.sphere("velvet_center_knot", 108), *VELVET),
            y=-22,
            z=0,
        )
        parts.append(knot)

        # Two wide sculpted bow loops
        for side, sx in [("left", -1), ("right", 1)]:
            loop = s3d.at(
                s3d.material(s3d.sphere(f"velvet_bow_loop_{side}", 180), *VELVET),
                x=sx * 125,
                y=12,
                z=185,
                rx=18,
                ry=sx * -22,
            )
            parts.append(loop)

    # Two long pleated ribbon tails (14 mm thick)
    for side, sx in [("left", -1), ("right", 1)]:
        tail = s3d.at(
            s3d.material(s3d.box(f"velvet_ribbon_tail_{side}", 88, 14, 420), *VELVET),
            x=sx * 68,
            y=-18,
            z=0,
            ry=sx * 10,
        )
        parts.append(tail)

    return s3d.assembly("xmas_velvet_bow_oversized_door", *parts)
