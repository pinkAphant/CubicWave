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
    # Carved oak wall beam at z=520..640 (depth 260)
    beam = s3d.at(s3d.material(s3d.box("oak_wall_beam", WIDTH, DEPTH, 120), *OAK), z=520)
    parts.append(beam)

    # 4 graduated alpine brass cowbells suspended on embroidered red fabric straps
    bell_specs = [
        (-330, 110, 120, 180),
        (-110, 92, 100, 155),
        (110, 76, 82, 130),
        (330, 60, 66, 110),
    ]
    with s3d.facets(8):
        for idx, (bx, bw, bh, bd) in enumerate(bell_specs, 1):
            strap = s3d.at(s3d.material(s3d.box(f"embroidered_strap_{idx}", 28, 24, 520 - bh), *RED), x=bx, y=0, z=bh)
            bell = s3d.at(s3d.material(s3d.cone(f"brass_cowbell_{idx}", bw, bh, d2=int(bw * 0.48)), *BRASS), x=bx, y=0, z=0)
            parts.extend([strap, bell])

    return s3d.assembly("wf_euro_swiss_cowbell_rack", *parts)
