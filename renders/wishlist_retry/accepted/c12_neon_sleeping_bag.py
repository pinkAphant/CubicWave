"""Rust C12 neon skin sleeping bag seated at z=0: matte black with glowing cyan and magenta trim."""
import sand3d as s3d

BLACK = ("fabric", "#1A1C22")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
PILLOW = ("fabric", "#2A2E38")


def build():
    parts = []
    with s3d.facets(8):
        # main sleeping bag body along Y, z=0..220
        body = s3d.at(s3d.cylinder("bag_body", 220, 1700), y=850, z=110, rx=90)
        parts.append(s3d.material(body, *BLACK))
        # rolled-edge collar ring at the head end
        collar = s3d.at(s3d.torus("bag_collar", 220, 40), y=1720, z=110, rx=90)
        parts.append(s3d.material(collar, *CYAN))
        # glowing cyan baffle seam bands
        for i, y in enumerate((300, 700, 1100, 1500)):
            band = s3d.at(s3d.torus(f"baffle_band_{i}", 224, 16), y=y, z=110, rx=90)
            parts.append(s3d.material(band, *CYAN))
        # magenta zipper strip along the top ridge
        zip_strip = s3d.at(s3d.box("zipper_strip", 24, 1600, 14), y=800, z=216)
        parts.append(s3d.material(zip_strip, *MAGENTA))
        # pillow at the head end
        pillow = s3d.at(s3d.box("pillow", 420, 260, 90), y=1620, z=180)
        parts.append(s3d.material(pillow, *PILLOW))
    return s3d.assembly("c12_neon_sleeping_bag", *parts)
