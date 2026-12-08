"""Pocket-sized personal radiation chirper dosimeter with belt clip and alarm LED."""
import sand3d as s3d

WIDTH = 65
DEPTH = 26
HEIGHT = 92
CLIP_T = 12

GOLD = ("plastic", "#d4a624")
STEEL = ("steel", "#787e84")
DARK = ("plastic", "#22252a")
RED_LED = ("light", "#ff3828")


def build():
    parts = []
    # Main chamfered pager body (65 x 26 x 92 at z=0..92)
    body = s3d.at(
        s3d.material(s3d.box("pager_body", WIDTH, DEPTH, HEIGHT), *GOLD),
        z=0,
    )
    parts.append(body)

    # Recessed dark speaker grille on front (-Y)
    grille = s3d.at(
        s3d.material(s3d.box("speaker_grille", 42, 6, 24), *DARK),
        y=-12,
        z=56,
    )
    parts.append(grille)

    # Recessed red alarm LED on front (-Y)
    with s3d.facets(8):
        led = s3d.at(
            s3d.material(s3d.cylinder("alarm_led", 12, 6), *RED_LED),
            y=-12,
            z=24,
            rx=90,
        )
        parts.append(led)

    # Rear steel belt clip (+Y, total Y = 38 mm)
    clip_arm = s3d.at(
        s3d.material(s3d.box("belt_clip_arm", 18, CLIP_T, 68), *STEEL),
        y=17,
        z=18,
    )
    clip_hook = s3d.at(
        s3d.material(s3d.box("belt_clip_hook", 18, 10, 10), *STEEL),
        y=13,
        z=18,
    )
    parts.extend([clip_arm, clip_hook])

    return s3d.assembly("geiger_pocket_chirper_clip", *parts)
