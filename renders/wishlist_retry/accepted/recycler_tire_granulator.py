"""Heavy rubber-tire granulator mill with angled feed chute and cyclone dust pipe."""
import sand3d as s3d

STEEL = ("steel", "#34383C")
RUST = ("painted_metal", "#7A4528")
DRUM = ("steel", "#52565C")


def build():
    parts = []
    # Steel skid base (1250 x 950 x 120 at z=0)
    skid = s3d.at(s3d.material(s3d.box("skid_base", 1250, 950, 120), *STEEL), z=0)
    parts.append(skid)

    # Wide angled feed chute on left (-X)
    chute = s3d.at(
        s3d.material(s3d.box("feed_chute", 480, 520, 360), *RUST),
        x=-385,
        y=0,
        z=420,
        ry=-28,
    )
    parts.append(chute)

    # Bolted cylindrical rotor drum housing on right (+X)
    with s3d.facets(14):
        drum = s3d.at(
            s3d.material(s3d.cylinder("rotor_drum_housing", 560, 620), *DRUM),
            x=290,
            y=0,
            z=620,
        )
        parts.append(drum)

        # Side cyclone dust discharge pipe
        cyclone = s3d.at(
            s3d.material(s3d.cylinder("cyclone_dust_pipe", 220, 820), *DRUM),
            x=480,
            y=220,
            z=120,
        )
        parts.append(cyclone)

    # Support columns connecting chute and drum to skid base
    col_l = s3d.at(s3d.material(s3d.box("support_col_l", 140, 140, 420), *STEEL), x=-385, y=0, z=120)
    col_r = s3d.at(s3d.material(s3d.box("support_col_r", 140, 140, 520), *STEEL), x=290, y=0, z=120)
    parts.extend([col_l, col_r])

    return s3d.assembly("recycler_tire_granulator", *parts)
