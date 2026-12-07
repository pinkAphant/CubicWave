"""C12 3000x3000x680 mm curved 90-degree C-ledge street obstacle."""
import math
import sand3d as s3d

SLAB_CONC = ("concrete", "#D6D2C6")
LEDGE_CONC = ("concrete", "#C5C1B6")
CHROME = ("chrome", "#C8D0D8")


def _curved_bench_poly(r_inner, r_outer, segments=8, margin=0.0):
    pts = []
    a0 = margin
    a1 = (math.pi / 2.0) - margin
    for i in range(segments + 1):
        ang = a0 + (a1 - a0) * (i / segments)
        pts.append((round(-1200 + r_outer * math.cos(ang)), round(-1200 + r_outer * math.sin(ang))))
    for i in range(segments, -1, -1):
        ang = a0 + (a1 - a0) * (i / segments)
        pts.append((round(-1200 + r_inner * math.cos(ang)), round(-1200 + r_inner * math.sin(ang))))
    return s3d.poly(pts)


def build():
    base_slab = s3d.at(
        s3d.material(s3d.box("cledge_base_slab", 3000, 3000, 200), *SLAB_CONC),
        x=0,
        y=0,
        z=0,
    )
    bench = s3d.at(
        s3d.material(
            s3d.extrude("curved_grind_bench", _curved_bench_poly(1700, 2300, 8), 464),
            *LEDGE_CONC,
        ),
        z=200,
    )
    coping_outer = s3d.at(
        s3d.material(
            s3d.extrude("chrome_coping_outer", _curved_bench_poly(2260, 2310, 8, 0.02), 24),
            *CHROME,
        ),
        z=656,
    )
    coping_inner = s3d.at(
        s3d.material(
            s3d.extrude("chrome_coping_inner", _curved_bench_poly(1690, 1740, 8, 0.02), 24),
            *CHROME,
        ),
        z=652,
    )

    return s3d.assembly(
        "c12_skate_ledge_curved_3x3",
        base_slab,
        bench,
        coping_outer,
        coping_inner,
    )
