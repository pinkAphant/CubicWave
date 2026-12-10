"""Yokosuka cafe patio set with slatted pergola, bench, and potted shrub."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
LEAF = ("leaf", "#3A7A38")
TERRA = ("ceramic", "#B85C38")


def build():
    parts = []
    # Slatted pergola post seated at z=0
    post_base = s3d.at(s3d.material(s3d.box("pergola_post_base", 140, 140, 60), *HINOKI), x=-340, y=560, z=0)
    post = s3d.at(s3d.material(s3d.box("pergola_post", 90, 90, 1540), *HINOKI), x=-340, y=560, z=60)
    crossbeam = s3d.at(s3d.material(s3d.box("pergola_crossbeam", 850, 80, 70), *HINOKI), x=0, y=560, z=1530)
    parts.extend([post_base, post, crossbeam])

    # Low bench seated at z=0
    for bx in (-280, 280):
        for by in (320, 680):
            leg = s3d.at(s3d.material(s3d.box(f"bench_leg_{bx}_{by}", 56, 56, 380), *HINOKI), x=bx, y=by, z=0)
            parts.append(leg)
    seat = s3d.at(s3d.material(s3d.box("bench_seat", 720, 440, 56), *HINOKI), x=0, y=500, z=380)
    backrest = s3d.at(s3d.material(s3d.box("bench_backrest", 720, 48, 360), *HINOKI), x=0, y=700, z=436)
    parts.extend([seat, backrest])

    # Potted shrub seated at z=0
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 280), *TERRA), x=320, y=220, z=0)
        soil = s3d.at(s3d.material(s3d.cylinder("shrub_soil", 220, 24), *HINOKI), x=320, y=220, z=276)
        shrub = s3d.at(s3d.material(s3d.sphere("shrub_foliage", 340), *LEAF), x=320, y=220, z=290)
        parts.extend([pot, soil, shrub])

    return s3d.assembly("shenmue_yoko_cafe_patio_set", *parts)
