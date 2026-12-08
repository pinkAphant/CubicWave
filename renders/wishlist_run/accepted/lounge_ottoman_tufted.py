"""Round button-tufted velvet club ottoman pouf on a brushed brass base ring."""
import sand3d as s3d

VELVET = ("velvet", "#2C5868")
BRASS = ("brass", "#C9A24B")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(
            s3d.material(s3d.tube("brass_base_ring", 620, 560, 40), *BRASS),
            z=0,
        )
        pouf = s3d.at(
            s3d.material(s3d.cylinder("velvet_pouf", 680, 400), *VELVET),
            z=40,
        )
        s3d.chamfer(pouf, 40, edges="all")

    parts = [base_ring, pouf]
    with s3d.facets(6):
        for i, (bx, by) in enumerate([(-120, -120), (120, -120), (-120, 120), (120, 120)]):
            btn = s3d.at(
                s3d.material(s3d.cylinder(f"tuft_button_{i}", 36, 14), *VELVET),
                x=bx,
                y=by,
                z=436,
            )
            parts.append(btn)

    return s3d.assembly("lounge_ottoman_tufted", *parts)
