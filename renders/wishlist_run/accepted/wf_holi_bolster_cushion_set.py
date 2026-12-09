"""Embroidered silk floor-seating cushion and bolster set."""
import sand3d as s3d

VELVET = ("velvet", "#A61C4C")
GOLD = ("brass", "#D8A84E")
CREAM = ("fabric", "#F2E8D5")


def build():
    parts = []
    # Square velvet floor mat (880 x 680 x 120)
    mat = s3d.at(s3d.material(s3d.box("velvet_floor_mat", 880, 680, 120), *VELVET), z=0)
    parts.append(mat)

    # Two cylindrical gold-tasseled bolsters flanking left and right
    with s3d.facets(12):
        for side, bx in [("left", -340), ("right", 340)]:
            bolster = s3d.at(
                s3d.material(s3d.cylinder(f"velvet_bolster_{side}", 220, 460), *VELVET),
                x=bx,
                y=0,
                z=120,
            )
            parts.append(bolster)
            for end, ey in [("front", -230), ("back", 230)]:
                tassel = s3d.at(
                    s3d.material(s3d.cylinder(f"gold_tassel_{side}_{end}", 48, 60), *GOLD),
                    x=bx,
                    y=ey,
                    z=120,
                )
                parts.append(tassel)

    # Center embroidered cream silk medallion
    medallion = s3d.at(
        s3d.material(s3d.box("silk_medallion", 260, 260, 20), *CREAM),
        z=120,
    )
    parts.append(medallion)

    return s3d.assembly("wf_holi_bolster_cushion_set", *parts)
