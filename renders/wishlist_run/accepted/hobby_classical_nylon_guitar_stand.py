"""Classical nylon-string guitar with slotted headstock on brass stand."""
import sand3d as s3d

OAK = ("oak", "#C68642")
WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
STEEL = ("steel", "#23262C")
CHROME = ("chrome", "#D2D7DE")

WIDTH = 380
DEPTH = 300
HEIGHT = 1000


def build():
    parts = []
    # Weighted floor stand base seated at z=0
    base = s3d.at(s3d.material(s3d.box("stand_base", 240, 240, 24), *STEEL), z=0)
    stem = s3d.at(s3d.material(s3d.box("stand_stem", 44, 44, 220), *STEEL), z=24)
    cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 180, 120, 36), *STEEL), z=244)
    parts.extend([base, stem, cradle])

    # Oak guitar body seated on cradle at z=280
    with s3d.facets(12):
        lower_bout = s3d.at(
            s3d.material(s3d.cylinder("guitar_lower_bout", 380, 100), *OAK),
            x=0,
            y=50,
            z=470,
            rx=90,
        )
        upper_bout = s3d.at(
            s3d.material(s3d.cylinder("guitar_upper_bout", 290, 92), *OAK),
            x=0,
            y=46,
            z=680,
            rx=90,
        )
        soundhole = s3d.at(
            s3d.material(s3d.cylinder("soundhole_rosette", 110, 12), *WALNUT),
            x=0,
            y=-54,
            z=560,
            rx=90,
        )
        parts.extend([lower_bout, upper_bout, soundhole])

    # Walnut tie-block bridge
    bridge = s3d.at(s3d.material(s3d.box("tie_block_bridge", 140, 24, 48), *WALNUT), x=0, y=-56, z=420)
    parts.append(bridge)

    # Neck, fretboard, and slotted headstock
    neck = s3d.at(s3d.material(s3d.box("guitar_neck", 56, 28, 340), *OAK), x=0, y=0, z=740)
    fretboard = s3d.at(s3d.material(s3d.box("guitar_fretboard", 60, 16, 340), *WALNUT), x=0, y=-18, z=740)
    headstock = s3d.at(s3d.material(s3d.box("slotted_headstock", 110, 22, 180), *OAK), x=0, y=0, z=820)
    parts.extend([neck, fretboard, headstock])

    # Brass tuning rollers on headstock
    for i in range(3):
        rz = 850 + i * 44
        for sx in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"tuning_roller_{i}_{sx}", 24, 14, 14), *BRASS),
                    x=sx * 62,
                    y=0,
                    z=rz,
                )
            )

    return s3d.assembly("hobby_classical_nylon_guitar_stand", *parts)
