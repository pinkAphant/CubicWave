"""Carved timber wall rack suspending 4 graduated alpine brass cowbells."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
BRASS = ("brass", "#C9983E")
RED = ("fabric", "#D62424")

WIDTH = 920
DEPTH = 260
HEIGHT = 640


def build():
    parts = []
    # Carved oak back wall plate (920 x 24 x 640 at y=+118..+142)
    back_plate = s3d.at(
        s3d.material(s3d.box("oak_back_plate", WIDTH, 24, HEIGHT), *OAK),
        x=0,
        y=118,
        z=0,
    )
    parts.append(back_plate)

    # Projecting oak top beam (920 x 236 x 48 at z=592..640)
    top_beam = s3d.at(
        s3d.material(s3d.box("oak_top_beam", WIDTH, 236, 48), *OAK),
        x=0,
        y=0,
        z=592,
    )
    parts.append(top_beam)

    # 4 graduated alpine brass cowbells on embroidered red fabric straps
    bell_specs = [
        (-330, 110, 140, 160),
        (-110, 130, 160, 180),
        (110, 150, 180, 200),
        (330, 170, 200, 220),
    ]
    for idx, (bx, drop, bw, bh) in enumerate(bell_specs, start=1):
        strap = s3d.at(
            s3d.material(s3d.box(f"embroidered_strap_{idx}", 24, 16, drop), *RED),
            x=bx,
            y=106,
            z=592 - drop,
        )
        with s3d.facets(8):
            bell = s3d.at(
                s3d.material(s3d.cone(f"brass_cowbell_{idx}", bw, bh, d2=int(bw * 0.45)), *BRASS),
                x=bx,
                y=90,
                z=592 - drop - bh,
            )
        parts.extend([strap, bell])

    return s3d.assembly("wf_euro_swiss_cowbell_rack", *parts)
