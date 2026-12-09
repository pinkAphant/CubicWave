"""Woven bamboo cylinder lantern with rice-paper tube and brass bail handle."""
import sand3d as s3d

BAMBOO = ("pine", "#C89D66")
PAPER = ("light", "#FFBE6B")
BRASS = ("brass", "#C9983E")


def build():
    parts = []
    with s3d.facets(12):
        # Vertical bamboo slat cage (260 x 260 x 420)
        for i in range(12):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"bamboo_slat_{i}", 22, 22, 420), *BAMBOO),
                    x=119,
                    z=0,
                    rz=i * 30,
                )
            )
        # Inner rice-paper light tube (d=210, z=10..410)
        paper_tube = s3d.at(
            s3d.material(s3d.cylinder("rice_paper_tube", 210, 400), *PAPER),
            z=10,
        )
        parts.append(paper_tube)

        # Brass bail handle arching over the top (z=420..540)
        for sx in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"bail_post_{sx}", 16, 16, 60), *BRASS),
                    x=sx * 122,
                    z=420,
                )
            )
        parts.append(
            s3d.at(
                s3d.material(s3d.box("bail_crossbar", 260, 18, 18), *BRASS),
                z=480,
            )
        )

    return s3d.assembly("wf_lny_lantern_bamboo_cylinder", *parts)
