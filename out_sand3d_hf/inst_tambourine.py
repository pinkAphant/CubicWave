"""Chunky birch frame acoustic tambourine with cream leather head and 8 brass jingle pairs."""
import math
import sand3d as s3d

BIRCH = ("birch", "#D9B582")
LEATHER = ("leather", "#EFE6D2")
BRASS = ("brass", "#E0B44A")

W, D, H = 260, 260, 56


def build():
    parts = []
    with s3d.facets(16):
        hoop = s3d.at(
            s3d.material(s3d.tube("birch_shell_hoop", 260, 220, 56), *BIRCH),
            z=0,
        )
        parts.append(hoop)

    with s3d.facets(12):
        head = s3d.at(
            s3d.material(s3d.cylinder("cream_leather_head", 224, 12), *LEATHER),
            z=42,
        )
        parts.append(head)

    # 8 evenly spaced paired brass jingle cymbal discs (box discs keep tri count <= 380)
    for idx in range(8):
        ang = idx * 45
        rad = math.radians(ang)
        jx = round(116 * math.cos(rad))
        jy = round(116 * math.sin(rad))
        j_low = s3d.at(
            s3d.material(s3d.box(f"brass_jingle_low_{idx+1}", 28, 28, 10), *BRASS),
            x=jx, y=jy, z=14, rz=ang,
        )
        j_high = s3d.at(
            s3d.material(s3d.box(f"brass_jingle_high_{idx+1}", 28, 28, 10), *BRASS),
            x=jx, y=jy, z=26, rz=ang,
        )
        parts.extend([j_low, j_high])

    return s3d.assembly("inst_tambourine", *parts)
