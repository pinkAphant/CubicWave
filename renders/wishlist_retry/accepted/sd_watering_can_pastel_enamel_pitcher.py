"""Pastel mint enamelware flower pitcher with daffodils, 320x220x340 mm."""
import sand3d as s3d

MINT = ("ceramic", "#A8E4CC")
DARK = ("ceramic", "#2F4858")
YELLOW = ("plastic", "#FFE048")
LEAF = ("leaf", "#4E8234")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pitcher_body", 150, 210, d2=210), *MINT), x=-55, z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("dark_rim", 210, 170, 20), *DARK), x=-55, z=206))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 20, 24, 150), *MINT), x=75, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("handle_top", 120, 24, 20), *MINT), x=20, z=200))
    for i, (dx, dy, h) in enumerate(((-20, 0, 130), (0, 20, 110), (20, -15, 120))):
        parts.append(s3d.at(s3d.material(s3d.box(f"stem_{i}", 10, 10, h), *LEAF), x=-55 + dx, y=dy, z=210))
        parts.append(s3d.at(s3d.material(s3d.box(f"bloom_{i}", 40, 40, 30), *YELLOW), x=-55 + dx, y=dy, z=210 + h))
    parts.append(s3d.at(s3d.material(s3d.box("bouquet_leaf", 80, 50, 10), *LEAF), x=-55, z=230))
    return s3d.assembly("sd_watering_can_pastel_enamel_pitcher", *parts)
