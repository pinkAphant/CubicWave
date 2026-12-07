"""Joined pair of acoustic hand bongo drums (macho 170 mm & hembra 210 mm)."""
import math
import sand3d as s3d

OAK = ("oak", "#B57E46")
WALNUT = ("walnut", "#5E3A20")
LEATHER = ("leather", "#ECE2CC")
CHROME = ("chrome", "#D4D9DF")


def build():
    parts = []
    specs = [
        ("macho", -125, 170, 134),
        ("hembra", 105, 210, 168),
    ]
    with s3d.facets(12):
        for label, cx, d_top, d_bot in specs:
            shell = s3d.at(
                s3d.material(s3d.cone(f"{label}_oak_shell", d_bot, 166, d2=d_top - 10), *OAK),
                x=cx, z=0,
            )
            rim = s3d.at(
                s3d.material(s3d.cylinder(f"{label}_chrome_rim", d_top, 18), *CHROME),
                x=cx, z=164,
            )
            head = s3d.at(
                s3d.material(s3d.cylinder(f"{label}_leather_head", d_top - 16, 14), *LEATHER),
                x=cx, z=176,
            )
            parts.extend([shell, rim, head])

    bridge = s3d.at(
        s3d.material(s3d.box("walnut_center_bridge", 68, 44, 72), *WALNUT),
        x=-18, z=72,
    )
    parts.append(bridge)

    for label, cx, d_top, _ in specs:
        r = d_top // 2 - 4
        for i, deg in enumerate((45, 135, 225, 315)):
            rad = math.radians(deg)
            lx = cx + round(r * math.cos(rad))
            ly = round(r * math.sin(rad))
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"{label}_lug_{i}", 10, 10, 136), *CHROME),
                    x=lx, y=ly, z=32,
                )
            )

    return s3d.assembly("inst_drum_bongo_pair", *parts)
