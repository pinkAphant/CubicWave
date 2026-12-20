"""Classical nylon-string guitar with slotted headstock on brass stand."""
import sand3d as s3d

OAK = ("oak", "#C68642")
WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#D9AC3C")
STEEL = ("steel", "#23262C")
DARK = ("painted_metal", "#1E2024")


def build():
    parts = []
    with s3d.facets(8):
        # Weighted stand base seated at z=0
        stand_base = s3d.at(s3d.material(s3d.cylinder("stand_base", 240, 24), *BRASS), z=0)
        stand_post = s3d.at(s3d.material(s3d.cylinder("stand_post", 32, 320), *BRASS), z=24)
        stand_cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 160, 60, 40), *STEEL), y=-30, z=340)
        parts.extend([stand_base, stand_post, stand_cradle])

        # Classical guitar body (380x100x480)
        body = s3d.at(s3d.material(s3d.box("guitar_body", 380, 48, 480), *OAK), y=-30, z=360)
        soundhole = s3d.at(s3d.material(s3d.cylinder("soundhole_rosette", 110, 12), *DARK), y=-54, z=560, rx=90)
        bridge = s3d.at(s3d.material(s3d.box("walnut_tie_block", 160, 20, 48), *WALNUT), y=-58, z=430)
        parts.extend([body, soundhole, bridge])

        # Neck, fretboard, and slotted headstock
        neck = s3d.at(s3d.material(s3d.box("guitar_neck", 56, 24, 340), *WALNUT), y=-30, z=800)
        headstock = s3d.at(s3d.material(s3d.box("slotted_headstock", 84, 20, 160), *WALNUT), y=-30, z=900)
        parts.extend([neck, headstock])

        # Brass tuning rollers
        for i in range(3):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"brass_roller_{i}", 16, 24), *BRASS),
                x=-48, y=-30, z=930 + i * 42, ry=90,
            )
            parts.append(roller)

    return s3d.assembly("hobby_classical_nylon_guitar_stand", *parts)
