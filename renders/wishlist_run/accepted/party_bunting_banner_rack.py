"""Pastel triangle fabric bunting banner garland with 11 stitched pennants."""
import sand3d as s3d

WIDTH = 1400
CORD_D = 12
PEN_W = 110
PEN_H = 188
PASTELS = ("#ec4899", "#38bdf8", "#facc15", "#4ade80")


def build():
    parts = []
    with s3d.facets(8):
        cord = s3d.material(
            s3d.wire("white_fabric_cord", [(-WIDTH // 2, 0, PEN_H), (WIDTH // 2, 0, PEN_H)], CORD_D),
            "fabric",
            color="#faf7f2",
        )
        parts.append(cord)

    for i in range(11):
        px = -600 + i * 120
        color = PASTELS[i % len(PASTELS)]
        pennant = s3d.at(
            s3d.material(s3d.extrude(f"velvet_pennant_{i}", s3d.poly([(-PEN_W // 2, 0), (PEN_W // 2, 0), (0, -PEN_H)]), 10), "velvet", color=color),
            y=5,
            z=PEN_H,
            rx=90,
        )
        parts.append(pennant)

    return s3d.assembly("party_bunting_banner_rack", *parts)
