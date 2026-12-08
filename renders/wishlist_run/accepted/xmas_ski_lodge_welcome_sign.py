"""Crossed wooden skis backing a carved birch welcome plaque."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
RED = ("painted_metal", "#B82525")
BIRCH = ("birch", "#E6DFD3")
GREEN = ("painted_metal", "#246B3C")


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, angle) in enumerate(((-65, -12), (65, 12))):
            ski = s3d.at(s3d.material(s3d.box(f"vintage_ski_{i}", 48, 18, 280), *OAK), x=x, y=12 + i * 2, z=0)
            tip = s3d.at(s3d.material(s3d.box(f"red_ski_tip_{i}", 48, 20, 48), *RED), x=x, y=12 + i * 2, z=232)
            parts.extend((ski, tip))
        plaque = s3d.at(s3d.material(s3d.extrude("carved_birch_oval", s3d.ellipse(220, 150), 24), *BIRCH), y=-22, z=65, rx=90)
        parts.append(plaque)
        for i, z in enumerate((105, 145)):
            parts.append(s3d.at(s3d.material(s3d.box(f"welcome_letter_bar_{i}", 145, 10, 12), *GREEN), y=-46, z=z))
    return s3d.assembly("xmas_ski_lodge_welcome_sign", *parts)
