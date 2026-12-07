"""Dreadnought acoustic guitar in an oak folding X-cradle floor stand."""
import sand3d as s3d

OAK = ("oak", "#A87A46")
BIRCH = ("birch", "#E3C28A")
WALNUT = ("walnut", "#6B4426")
DARK = ("walnut", "#2B1B12")
TORTOISE = ("plastic", "#5E2417")
BRASS = ("brass", "#D8A84E")
RUBBER = ("rubber", "#23262A")


def _dreadnought_profile():
    pts = [
        (0, -250),
        (140, -242),
        (195, -170),
        (188, -70),
        (134, 10),
        (148, 105),
        (138, 195),
        (68, 245),
        (0, 250),
        (-68, 245),
        (-138, 195),
        (-148, 105),
        (-134, 10),
        (-188, -70),
        (-195, -170),
        (-140, -242),
    ]
    return s3d.poly(pts)


def build():
    parts = []

    # Oak floor stand at z=0 (430 x 380 mm footprint)
    for side, sx in (("left", -1), ("right", 1)):
        skid = s3d.at(
            s3d.material(s3d.box(f"stand_skid_{side}", 24, 380, 22), *OAK),
            x=sx * 203,
            y=0,
            z=0,
        )
        upright = s3d.at(
            s3d.material(s3d.box(f"stand_upright_{side}", 24, 24, 240), *OAK),
            x=sx * 203,
            y=68,
            z=22,
        )
        cradle_arm = s3d.at(
            s3d.material(s3d.box(f"cradle_arm_{side}", 26, 130, 22), *OAK),
            x=sx * 130,
            y=15,
            z=128,
        )
        cradle_pad = s3d.at(
            s3d.material(s3d.box(f"cradle_pad_{side}", 28, 110, 18), *RUBBER),
            x=sx * 130,
            y=10,
            z=150,
        )
        parts.extend([skid, upright, cradle_arm, cradle_pad])

    crossbar = s3d.at(
        s3d.material(s3d.box("stand_crossbar", 426, 26, 26), *OAK),
        x=0,
        y=68,
        z=116,
    )
    back_rest = s3d.at(
        s3d.material(s3d.box("stand_back_rest", 240, 24, 26), *RUBBER),
        x=0,
        y=56,
        z=240,
    )
    parts.extend([crossbar, back_rest])

    # Dreadnought body resting upright in cradle (rx=90: local +Y -> +Z, +Z -> -Y)
    prof = _dreadnought_profile()
    body_back = s3d.at(
        s3d.material(s3d.extrude("guitar_body_back", prof, 94), *WALNUT),
        x=0,
        y=60,
        z=418,
        rx=90,
    )
    soundboard = s3d.at(
        s3d.material(s3d.extrude("guitar_soundboard", prof, 14), *BIRCH),
        x=0,
        y=-34,
        z=418,
        rx=90,
    )
    parts.extend([body_back, soundboard])

    with s3d.facets(12):
        soundhole = s3d.at(
            s3d.material(s3d.cylinder("sound_hole_recess", 96, 12), *DARK),
            x=0,
            y=-40,
            z=470,
            rx=90,
        )
        rosette = s3d.at(
            s3d.material(s3d.tube("rosette_trim", 116, 98, 10), *WALNUT),
            x=0,
            y=-46,
            z=470,
            rx=90,
        )
        parts.extend([soundhole, rosette])

    bridge = s3d.at(
        s3d.material(s3d.box("walnut_bridge", 148, 16, 36), *WALNUT),
        x=0,
        y=-50,
        z=310,
    )
    pickguard = s3d.at(
        s3d.material(s3d.box("tortoise_pickguard", 76, 12, 124), *TORTOISE),
        x=58,
        y=-54,
        z=390,
    )
    neck = s3d.at(
        s3d.material(s3d.box("guitar_neck", 46, 22, 310), *WALNUT),
        x=0,
        y=-20,
        z=650,
    )
    fretboard = s3d.at(
        s3d.material(s3d.box("fretboard", 48, 12, 370), *DARK),
        x=0,
        y=-34,
        z=590,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("headstock", 74, 18, 120), *WALNUT),
        x=0,
        y=-20,
        z=940,
    )
    parts.extend([bridge, pickguard, neck, fretboard, headstock])

    with s3d.facets(6):
        for side, tx in (("left", -44), ("right", 20)):
            for row in range(3):
                tuner = s3d.at(
                    s3d.material(s3d.cylinder(f"tuner_{side}_{row}", 14, 24), *BRASS),
                    x=tx,
                    y=-20,
                    z=965 + row * 34,
                    ry=90,
                )
                parts.append(tuner)

    return s3d.assembly("inst_guitar_acoustic_stand", *parts)
