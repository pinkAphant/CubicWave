"""Rio Sambadrome golden phoenix parade float seated at z=0: swept brass wing-arches spanning 1350 mm over a tiered dancer deck."""
import sand3d as s3d

WIDTH = 2850
DEPTH = 1350
HEIGHT = 2650

BRASS = ("brass", "#E2B644")
CRIMSON = ("painted_metal", "#B81D24")
TEAL = ("painted_metal", "#1F7A8C")
GOLD = ("brass", "#F2CC54")


def build():
    parts = []
    # Swept brass wing-arches spanning 1350 mm depth over tiered dancer deck
    with s3d.facets(8):
        for sx in (-1, 1):
            arch = s3d.wire("phoenix_wing_arch_%d" % sx, [
                (sx * 1280, 0, 120),
                (sx * 1380, 0, 1150),
                (sx * 1180, 0, 1950),
                (sx * 620, 0, 2420),
                (0, 0, 2560),
            ], 95)
            parts.append(s3d.material(arch, *BRASS))

    # Tiered crimson & teal float deck seated at z=0
    deck_low = s3d.at(s3d.material(s3d.box("float_deck_lower", WIDTH, DEPTH, 260), *CRIMSON), z=0)
    deck_mid = s3d.at(s3d.material(s3d.box("float_deck_mid", 2200, 1080, 220), *TEAL), z=260)
    deck_top = s3d.at(s3d.material(s3d.box("float_deck_crown", 1400, 760, 180), *GOLD), z=480)
    parts.extend([deck_low, deck_mid, deck_top])

    # Central golden phoenix crest spire reaching z=2650
    with s3d.facets(8):
        spire_base = s3d.at(s3d.material(s3d.cylinder("phoenix_spire_base", 320, 420), *GOLD), z=660)
        spire = s3d.at(s3d.material(s3d.cone("phoenix_spire_crown", 260, 1570, d2=24), *BRASS), z=1080)
        parts.extend([spire_base, spire])

    return s3d.assembly("wf_carnival_float_golden_phoenix", *parts)
