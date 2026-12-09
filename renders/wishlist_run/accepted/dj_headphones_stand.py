"""Curved aluminium headphone stand holding padded leather DJ headphones."""
import sand3d as s3d

ALU = ("aluminium", "#9AA2AA")
LEATHER = ("leather", "#242629")
CHROME = ("chrome", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 140, 16), *ALU), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("stand_stem", 24, 220), *ALU), z=16)
        parts.extend([base, stem])

    # Curved top cradle arm
    cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 110, 44, 24), *ALU), z=236)
    parts.append(cradle)

    # Chrome yokes connecting cradle to earcups
    for side, sx in [("left", -1), ("right", 1)]:
        yoke = s3d.at(s3d.material(s3d.box(f"chrome_yoke_{side}", 16, 24, 60), *CHROME), x=sx * 62, z=190)
        parts.append(yoke)

    with s3d.facets(10):
        for side, sx in [("left", -1), ("right", 1)]:
            cup = s3d.at(s3d.material(s3d.cylinder(f"earcup_{side}", 84, 36), *LEATHER), x=sx * 52, z=160, ry=90)
            parts.append(cup)

    return s3d.assembly("dj_headphones_stand", *parts)
