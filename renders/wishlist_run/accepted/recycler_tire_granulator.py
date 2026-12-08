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
        s3d.material(s3d.box("feed_chute", 420, 560, 360), *RUST),
        x=-380,
        y=0,
        z=420,
        ry=-28,
    )
    parts.append(chute)

    # Central rotor drum housing (cylindrical, facets(14))
    with s3d.facets(14):
        drum = s3d.at(
            s3d.material(s3d.cylinder("rotor_drum", 620, 720), *DRUM),
            x=120,
            y=0,
            z=620,
            ry=90,
        )
        # Side cyclone dust discharge pipe
        cyclone = s3d.at(
            s3d.material(s3d.cylinder("cyclone_pipe", 260, 1180), *DRUM),
            x=420,
            y=280,
            z=120,
        )
        parts.extend([drum, cyclone])

    # Support pedestal connecting skid to drum
    pedestal = s3d.at(s3d.material(s3d.box("drum_pedestal", 520, 480, 500), *STEEL), x=120, y=0, z=120)
    parts.append(pedestal)

    return s3d.assembly("recycler_tire_granulator", *parts)
