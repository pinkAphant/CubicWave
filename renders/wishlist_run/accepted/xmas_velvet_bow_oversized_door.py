"""Oversized plush red velvet holiday door bow with loops and long tails."""
import sand3d as s3d

VELVET = ("velvet", "#B82525")


def build():
    parts = []
    with s3d.facets(8):
        # Center knot seated at z=0
        knot = s3d.at(
            s3d.material(s3d.cylinder("velvet_center_knot", 110, 110), *VELVET),
            x=0,
            y=-55,
            z=240,
            rx=90,
        )
        parts.append(knot)

        # Two wide sculpted bow loops
        for side, sx in [("left", -1), ("right", 1)]:
            loop = s3d.at(
                s3d.material(s3d.torus(f"velvet_bow_loop_{side}", 180, 64), *VELVET),
                x=sx * 120,
                y=0,
                z=240,
                ry=90 * sx,
            )
            parts.append(loop)

    # Two long pleated ribbon tails reaching z=0
    for side, sx in [("left", -1), ("right", 1)]:
        tail = s3d.at(
            s3d.material(s3d.box(f"velvet_ribbon_tail_{side}", 90, 18, 260), *VELVET),
            x=sx * 65,
            y=-10,
            z=0,
            ry=sx * 12,
        )
        parts.append(tail)

    return s3d.assembly("xmas_velvet_bow_oversized_door", *parts)
