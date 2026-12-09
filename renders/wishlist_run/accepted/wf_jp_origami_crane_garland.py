"""Senbazuru thousand-paper-crane hanging garland with 6 beaded strands."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
CRANES = [
    ("crane_pink", ("fabric", "#E0287A")),
    ("crane_gold", ("fabric", "#F5C518")),
    ("crane_teal", ("fabric", "#229C8B")),
]

WIDTH = 260
DEPTH = 260
HEIGHT = 1100


def build():
    parts = []
    with s3d.facets(8):
        # Brass suspension ring at z=1080..1100
        ring = s3d.at(
            s3d.material(s3d.torus("brass_suspension_ring", 48, 12), *BRASS),
            z=HEIGHT - 12,
        )
        parts.append(ring)

        # 6 beaded strands radiating from center down to z=0
        for i in range(6):
            ang = math.radians(i * 60)
            sx = round(110 * math.cos(ang))
            sy = round(110 * math.sin(ang))
            strand_len = 1080 - (i % 3) * 40
            cord = s3d.at(
                s3d.material(s3d.cylinder(f"strand_cord_{i}", 10, strand_len), *BRASS),
                x=sx,
                y=sy,
                z=HEIGHT - strand_len,
            )
            parts.append(cord)

            # 3 folded paper cranes along the strand
            for j in range(3):
                cz = 120 + j * 280 + (i % 2) * 40
                cname, cmat = CRANES[(i + j) % 3]
                crane = s3d.at(
                    s3d.material(s3d.box(cname, 42, 42, 42), *cmat),
                    x=sx,
                    y=sy,
                    z=cz,
                    rz=i * 60 + j * 15,
                )
                parts.append(crane)

    return s3d.assembly("wf_jp_origami_crane_garland", *parts)
