"""Stacked three-bale autumn photo pyramid with pumpkin and leaf garland."""
import sand3d as s3d

PINE = ("pine", "#CCA24B")
ORANGE = ("plastic", "#E86A1E")
LEAF = ("leaf", "#B84A24")

B = 480
H = 380


def build():
    parts = []
    with s3d.facets(8):
        for i, bx in enumerate((-240, 240)):
            parts.append(s3d.at(s3d.material(s3d.box(f"base_bale_{i}", B, B, H), *PINE), x=bx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("upper_bale", B, B, H), *PINE), z=H))

        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin", 220), *ORANGE), z=H * 2))
        for i, (lx, ly) in enumerate(((-120, -120), (120, -120), (-120, 120), (120, 120))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leaf_{i}", 120, 120, 24), *LEAF), x=lx, y=ly, z=H * 2))

    return s3d.assembly("sd_hay_bale_three_bale_pyramid", *parts)
