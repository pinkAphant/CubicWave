"""Three-tier inflatable jack-o'-lantern tower with blower base and glowing eyes."""
import sand3d as s3d

BLOWER = ("plastic", "#23262B")
PUMPKIN = ("fabric", "#F26D1E")
VINE = ("leaf", "#3C6E2E")
EYE_GLOW = ("light", "#FFB42E")

WIDTH = 950
HEIGHT = 1950


def build():
    parts = []
    with s3d.facets(12):
        # Blower base seated at z=0
        blower = s3d.at(
            s3d.material(s3d.cylinder("yard_blower_base", 420, 220), *BLOWER),
            z=0,
        )
        parts.append(blower)

        # Three stacked faceted pumpkins diminishing upward
        p1 = s3d.at(
            s3d.material(s3d.sphere("yard_pumpkin_bottom", 950), *PUMPKIN),
            z=220,
        )
        p2 = s3d.at(
            s3d.material(s3d.sphere("yard_pumpkin_mid", 680), *PUMPKIN),
            z=780,
        )
        p3 = s3d.at(
            s3d.material(s3d.sphere("yard_pumpkin_top", 460), *PUMPKIN),
            z=1320,
        )
        parts.extend([p1, p2, p3])

    # Glowing eyes on bottom pumpkin (front -Y)
    for side, sx in [("left", -140), ("right", 140)]:
        eye = s3d.at(
            s3d.material(s3d.box(f"yard_eye_{side}", 90, 40, 90), *EYE_GLOW),
            x=sx,
            y=-440,
            z=620,
        )
        parts.append(eye)

    # Leaf vine collar between mid and top pumpkin
    with s3d.facets(8):
        collar = s3d.at(
            s3d.material(s3d.cylinder("yard_vine_collar", 340, 60), *VINE),
            z=1280,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("yard_top_stem", 60, 180), *VINE),
            z=1770,
        )
        parts.extend([collar, stem])

    return s3d.assembly("sd_yard_inflatable_stacked_pumpkin_trio", *parts)
