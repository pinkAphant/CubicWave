"""Angled wooden cornhole board with folding legs and four beanbags."""
import sand3d as s3d

OAK = ("oak", "#A47647")
RED = ("velvet", "#DC2626")
BLUE = ("velvet", "#2563EB")


def build():
    parts = []
    with s3d.facets(8):
        deck = s3d.at(s3d.material(s3d.box("cornhole_oak_deck", 610, 1220, 24), *OAK), z=120, rx=12)
        deck = s3d.hole(deck, 150, on=(0, -405), depth=40)
        parts.append(deck)
        for x in (-245, 245):
            for y in (-430, 430):
                parts.append(s3d.at(s3d.material(s3d.box(f"cornhole_folding_leg_{x}_{y}", 34, 34, 120), *OAK), x=x, y=y, z=0))
        for i, (x, y, mat) in enumerate(((-180, -180, RED), (180, -180, BLUE), (-180, 180, BLUE), (180, 180, RED))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"plump_beanbag_{i}", 110), *mat), x=x, y=y, z=0))
    return s3d.assembly("party_cornhole_boards_pair", *parts)
