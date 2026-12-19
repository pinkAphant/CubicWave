"""Inlaid Middle Eastern oud pear-lute on stand seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
BIRCH = ("birch", "#D8B482")
EBONY = ("walnut", "#2A1B12")
BRASS = ("brass", "#C99F44")


def build():
    parts = []
    with s3d.facets(10):
        # Turned walnut stand base seated at z=0
        stand_base = s3d.at(
            s3d.material(s3d.cylinder("oud_stand_base", 220, 36), *WALNUT),
            y=40,
            z=0,
        )
        stand_stem = s3d.at(
            s3d.material(s3d.cylinder("oud_stand_stem", 44, 180), *WALNUT),
            y=40,
            z=36,
        )
        parts.extend([stand_base, stand_stem])

        # Striped birch and walnut ribbed pear-shaped bowl (z=200..620)
        bowl_lower = s3d.at(
            s3d.material(s3d.cylinder("oud_bowl_lower", 260, 220), *BIRCH),
            y=20,
            z=200,
        )
        bowl_upper = s3d.at(
            s3d.material(s3d.cylinder("oud_bowl_upper", 340, 200), *WALNUT),
            y=20,
            z=420,
        )
        parts.extend([bowl_lower, bowl_upper])

        # Soundboard face + triple rosettes
        soundboard = s3d.at(
            s3d.material(s3d.box("oud_soundboard", 280, 24, 360), *BIRCH),
            y=-140,
            z=280,
        )
        parts.append(soundboard)
        for idx, rz in enumerate((380, 440, 500)):
            rosette = s3d.at(
                s3d.material(s3d.cylinder(f"oud_rosette_{idx}", 64, 12), *EBONY),
                y=-152,
                z=rz,
                rx=90,
            )
            parts.append(rosette)

        # Neck + bent pegbox reaching z=980
        neck = s3d.at(
            s3d.material(s3d.box("oud_neck", 56, 28, 260), *WALNUT),
            y=-120,
            z=620,
        )
        pegbox = s3d.at(
            s3d.material(s3d.box("oud_pegbox", 64, 44, 120), *WALNUT),
            y=-100,
            z=860,
            rx=-20,
        )
        parts.extend([neck, pegbox])

    return s3d.assembly("wf_middle_east_oud_lute_stand", *parts)
