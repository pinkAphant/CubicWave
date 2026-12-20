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
    cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 110, 44, 18), *ALU), z=236)
    parts.append(cradle)

    # Over-ear leather earcups
    for side, sx in [("left", -62), ("right", 62)]:
        cup = s3d.at(
            s3d.material(s3d.box(f"earcup_{side}", 36, 84, 96), *LEATHER),
            x=sx,
            z=140,
        )
        yoke = s3d.at(
            s3d.material(s3d.box(f"chrome_yoke_{side}", 12, 24, 100), *CHROME),
            x=sx + (20 if sx < 0 else -20),
            z=188,
        )
        parts.extend([cup, yoke])

    # Padded leather headband arch
    band = s3d.at(
        s3d.material(s3d.box("headband_arch", 124, 32, 24), *LEATHER),
        z=256,
    )
    parts.append(band)

    return s3d.assembly("dj_headphones_stand", *parts)
