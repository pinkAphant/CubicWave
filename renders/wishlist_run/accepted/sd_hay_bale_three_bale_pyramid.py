"""Stacked three-bale autumn photo pyramid with pumpkin and leaf garland."""
import sand3d as s3d

PINE = ("pine", "#CCA24B")
ORANGE = ("plastic", "#E86A1E")
LEAF = ("leaf", "#B84A24")

W, D, H = 960, 920, 760


def build():
    parts = []
    with s3d.facets(8):
        for i, bx in enumerate((-240, 240)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"base_bale_{i}", 460, 480), *PINE), x=bx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_bale", 460, 480), *PINE), x=0, y=0, z=280))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin", 160), *ORANGE), x=0, y=0, z=600))
        for i, (lx, ly) in enumerate(((-180, -120), (180, -120), (-120, 160), (120, 160))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leaf_{i}", 110, 70, 14), *LEAF), x=lx, y=ly, z=746))
    return s3d.assembly("sd_hay_bale_three_bale_pyramid", *parts)
