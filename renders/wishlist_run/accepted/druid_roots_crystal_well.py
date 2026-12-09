"""Root-Wrapped Crystal Well with hovering water crystal."""
import sand3d as s3d

ROCK = ("rock", "#6E7274")
BARK = ("bark", "#5A3E28")
LIGHT = ("light", "#58E8FF")


def build():
    parts = []
    with s3d.facets(10):
        curb = s3d.at(s3d.material(s3d.tube("well_curb", 1080, 760, 420), *ROCK), z=0)
        parts.append(curb)
        water = s3d.at(s3d.material(s3d.cylinder("well_water", 740, 220), *LIGHT), z=120)
        parts.append(water)
        crystal = s3d.at(s3d.material(s3d.cone("water_crystal", 260, 520, d2=0), *LIGHT), z=620)
        parts.append(crystal)

    # Four thick bark roots strangling the curb
    for i in range(4):
        ang = i * 90
        root = s3d.at(
            s3d.material(s3d.box(f"well_root_{i}", 140, 140, 480), *BARK),
            x=0,
            y=520,
            z=0,
            rz=ang,
        )
        # Rotate around center
        import math
        rad = math.radians(ang)
        rx = -round(520 * math.sin(rad))
        ry = round(520 * math.cos(rad))
        root = s3d.at(root, x=rx, y=ry)
        parts.append(root)

    return s3d.assembly("druid_roots_crystal_well", *parts)
