"""Nylon-string classical acoustic guitar lying flat on its back at z=0."""
import sand3d as s3d

CEDAR = ("pine", "#CC9258")
WALNUT = ("walnut", "#633D22")
DARK = ("walnut", "#2A1B12")
IVORY = ("plastic", "#F2EFE4")


def _classical_profile():
    pts = [
        (0, -240),
        (135, -228),
        (185, -155),
        (178, -60),
        (120, 15),
        (140, 105),
        (132, 185),
        (65, 232),
        (0, 240),
        (-65, 232),
        (-132, 185),
        (-140, 105),
        (-120, 15),
        (-178, -60),
        (-185, -155),
        (-135, -228),
    ]
    return s3d.poly(pts)


def build():
    prof = _classical_profile()
    body_back = s3d.at(
        s3d.material(s3d.extrude("classical_body_back", prof, 86), *WALNUT),
        x=0,
        y=-255,
        z=0,
    )
    soundboard = s3d.at(
        s3d.material(s3d.extrude("cedar_soundboard", prof, 14), *CEDAR),
        x=0,
        y=-255,
        z=86,
    )
    parts = [body_back, soundboard]

    with s3d.facets(12):
        soundhole = s3d.at(
            s3d.material(s3d.cylinder("sound_hole_recess", 90, 12), *DARK),
            x=0,
            y=-165,
            z=92,
        )
        rosette = s3d.at(
            s3d.material(s3d.tube("rosette_ring", 108, 92, 10), *WALNUT),
            x=0,
            y=-165,
            z=98,
        )
        parts.extend([soundhole, rosette])

    bridge = s3d.at(
        s3d.material(s3d.box("tied_walnut_bridge", 142, 30, 14), *WALNUT),
        x=0,
        y=-345,
        z=100,
    )
    neck = s3d.at(
        s3d.material(s3d.box("classical_neck", 52, 340, 22), *WALNUT),
        x=0,
        y=155,
        z=76,
    )
    fretboard = s3d.at(
        s3d.material(s3d.box("wide_fretboard", 54, 420, 12), *DARK),
        x=0,
        y=115,
        z=98,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("slotted_headstock", 74, 180, 18), *WALNUT),
        x=0,
        y=405,
        z=70,
        rx=-6,
    )
    parts.extend([bridge, neck, fretboard, headstock])

    with s3d.facets(6):
        for side, bx in (("left", -46), ("right", 26)):
            for i in range(3):
                btn = s3d.at(
                    s3d.material(s3d.cylinder(f"tuning_button_{side}_{i}", 14, 20), *IVORY),
                    x=bx,
                    y=360 + i * 38,
                    z=74 - i * 4,
                    ry=90,
                )
                parts.append(btn)

    return s3d.assembly("inst_guitar_classical_layflat", *parts)
