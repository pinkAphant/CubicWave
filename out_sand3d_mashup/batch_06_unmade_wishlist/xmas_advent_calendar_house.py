"""Wooden house-shaped advent calendar with 24 little numbered drawer blocks (320x95x400 mm)."""
import sand3d as s3d

PINE = ("pine", "#C99A63")
RED = ("painted_metal", "#B82222")
GREEN = ("painted_metal", "#1F6B38")
GOLD = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("cal_body", 290, 90, 270), *PINE), 4),
        s3d.at(s3d.material(s3d.box("roof_l", 185, 100, 18), *RED), x=-72, z=270, ry=38),
        s3d.at(s3d.material(s3d.box("roof_r", 185, 100, 18), *RED), x=72, z=270, ry=-38),
    ]
    for r in range(4):
        for c in range(6):
            dx = -105 + c * 42
            dz = 26 + r * 54
            mat = RED if (r + c) % 2 == 0 else GREEN
            parts.append(s3d.at(s3d.material(s3d.box(f"drawer_{r}_{c}", 34, 16, 40), *mat), x=dx, y=-42, z=dz))
            parts.append(s3d.at(s3d.material(s3d.box(f"knob_{r}_{c}", 8, 8, 8), *GOLD), x=dx, y=-52, z=dz + 16))
    return s3d.assembly("xmas_advent_calendar_house", *parts)
