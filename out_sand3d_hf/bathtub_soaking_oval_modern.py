"""Freestanding modern oval deep soaking bathtub with deck-mounted filler."""
import sand3d as s3d

TUB_WHITE = ("glossy_plastic", "#F7F8F9")
CHROME = ("chrome", "#D0D7DE")
BRUSHED = ("brushed_steel", "#AEB5BC")


def build():
    parts = []
    # Sculpted oval capsule tub (1720 x 800 x 600, facets(16)) with hollowed interior
    with s3d.facets(16):
        r0 = s3d.at(s3d.ellipse(1460, 640), z=0)
        r1 = s3d.at(s3d.ellipse(1720, 800), z=520)
        r2 = s3d.at(s3d.ellipse(1720, 800), z=600)
        tub_outer = s3d.material(s3d.loft("soaking_tub_outer", r0, r1, r2), *TUB_WHITE)

        c0 = s3d.at(s3d.ellipse(1280, 480), z=120)
        c1 = s3d.at(s3d.ellipse(1540, 640), z=600)
        tub_cav = s3d.loft("soaking_tub_cavity", c0, c1)
        tub = s3d.cut(tub_outer, tub_cav)
        parts.append(tub)

    # Central chrome pop-up drain + linear overflow slot
    with s3d.facets(8):
        drain = s3d.at(
            s3d.material(s3d.cylinder("tub_popup_drain", 68, 16), *CHROME),
            z=116,
        )
        parts.append(drain)

    overflow = s3d.at(
        s3d.material(s3d.box("tub_overflow_slot", 100, 32, 24), *CHROME),
        y=302,
        z=480,
    )
    parts.append(overflow)

    # Low deck-mounted brushed_steel filler spout with mixer lever on center rear +Y rim (<600 mm)
    with s3d.facets(8):
        filler_post = s3d.at(
            s3d.material(s3d.cylinder("tub_deck_filler_post", 44, 90), *BRUSHED),
            y=350,
            z=500,
        )
        parts.append(filler_post)
    filler_spout = s3d.at(
        s3d.material(s3d.box("tub_deck_filler_spout", 36, 150, 24), *BRUSHED),
        y=290,
        z=570,
    )
    mixer_lever = s3d.at(
        s3d.material(s3d.box("tub_mixer_lever", 20, 60, 14), *BRUSHED),
        x=26,
        y=350,
        z=580,
    )
    parts.extend([filler_spout, mixer_lever])

    return s3d.assembly("bathtub_soaking_oval_modern", *parts)
