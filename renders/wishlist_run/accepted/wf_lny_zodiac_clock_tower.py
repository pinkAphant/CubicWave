"""Festive plaza zodiac clock tower with stepped concrete base and illuminated dial."""
import sand3d as s3d

CONCRETE = ("concrete", "#888A88")
RED = ("painted_metal", "#B82020")
GOLD = ("brass", "#D4A446")
LIGHT = ("light", "#FFCF70")

WIDTH = 760
DEPTH = 760
HEIGHT = 2450


def build():
    parts = []
    # Stepped concrete base (760 x 760 x 240)
    step_1 = s3d.at(s3d.material(s3d.box("base_step_1", WIDTH, DEPTH, 120), *CONCRETE), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("base_step_2", 620, 620, 120), *CONCRETE), z=120)
    parts.extend([step_1, step_2])

    # Red 4-sided shaft (z=240..2040)
    with s3d.facets(8):
        shaft = s3d.at(
            s3d.material(s3d.cylinder("clock_shaft", 460, 1800), *RED),
            z=240,
        )
        parts.append(shaft)

    # Illuminated zodiac dial (d=520, protruding 30 mm front & back)
    with s3d.facets(12):
        dial = s3d.at(
            s3d.material(s3d.cylinder("zodiac_dial", 520, 30), *LIGHT),
            y=215,
            z=1780,
            rx=90,
        )
        parts.append(dial)

    # Gold clock hands & finial spire reaching z=2450
    hand_h = s3d.at(s3d.material(s3d.box("hour_hand", 24, 14, 110), *GOLD), y=-232, z=1840)
    hand_m = s3d.at(s3d.material(s3d.box("minute_hand", 14, 14, 160), *GOLD), x=45, y=-232, z=1840)
    with s3d.facets(6):
        finial = s3d.at(s3d.material(s3d.cone("tower_finial", 220, 370, d2=20), *GOLD), z=2080)
    parts.extend([hand_h, hand_m, finial])

    return s3d.assembly("wf_lny_zodiac_clock_tower", *parts)
