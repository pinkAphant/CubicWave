"""Scalloped silk festive bunting banner with 10 mirrored triangular pennants."""
import sand3d as s3d

WIDTH = 2200
DEPTH = 60
HEIGHT = 360

BRASS = ("brass", "#d6a84a")
MAGENTA = ("fabric", "#e0287a")
GOLD = ("fabric", "#f5c518")
TEAL = ("fabric", "#229c8b")


def build():
    parts = []
    # Braided brass cord along top (z=340..360)
    cord = s3d.at(
        s3d.material(s3d.box("braided_brass_cord", WIDTH, 16, 20), *BRASS),
        y=0,
        z=HEIGHT - 20,
    )
    parts.append(cord)

    # 10 mirrored triangular pennants (220 mm wide, 320 mm tall, 10 mm thick)
    colors = [MAGENTA, GOLD, TEAL]
    for i in range(10):
        cx = -990 + i * 220
        mat = colors[i % 3]
        pennant = s3d.at(
            s3d.material(s3d.wedge(f"pennant_{i}", 220, 10, 320), *mat),
            x=cx,
            y=0,
            z=0,
            rz=180,
        )
        parts.append(pennant)

    return s3d.assembly("wf_holi_festive_banner_bunting", *parts)
