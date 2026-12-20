"""Scalloped silk festive bunting banner with 10 mirrored pennants."""
import sand3d as s3d

WIDTH = 2200
CORD_Z = 360
PEN_W = 180
PEN_H = 220
PITCH = 220

MAGENTA = ("fabric", "#e0287a")
GOLD = ("fabric", "#f5c518")
TEAL = ("fabric", "#229c8b")
BRASS = ("brass", "#d6a84a")


def build():
    parts = []
    with s3d.facets(8):
        cord = s3d.wire(
            "braided_brass_cord",
            [(-WIDTH // 2, 0, CORD_Z), (WIDTH // 2, 0, CORD_Z)],
            16,
        )
        parts.append(s3d.material(cord, *BRASS))

    for i in range(10):
        cx = -990 + i * PITCH
        mat = [MAGENTA, GOLD, TEAL][i % 3]
        pennant = s3d.at(
            s3d.extrude(f"pennant_{i + 1}", s3d.poly([(-PEN_W // 2, 0), (PEN_W // 2, 0), (0, -PEN_H)]), 10),
            x=cx,
            y=5,
            z=CORD_Z,
            rx=90,
        )
        parts.append(s3d.material(pennant, *mat))

    return s3d.assembly("wf_holi_festive_banner_bunting", *parts)
