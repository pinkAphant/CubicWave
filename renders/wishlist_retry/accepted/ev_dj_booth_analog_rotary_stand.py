"""Minimalist oak and steel DJ booth with brass rotary mixer and twin CDJ decks."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
STEEL = ("steel", "#2C3036")
BRASS = ("brass", "#C89838")
DARK = ("painted_metal", "#181B20")
SCREEN = ("light", "#48E8FF")


def build():
    parts = []
    # Four steel legs seated at z=0
    for lx in (-560, 560):
        for ly in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.box(f"booth_leg_{lx}_{ly}", 44, 44, 860), *STEEL), x=lx, y=ly, z=0))

    # Oak tabletop (1200 x 640 x 48 at z=860..908)
    parts.append(s3d.at(s3d.material(s3d.box("oak_tabletop", 1200, 640, 48), *OAK), z=860))

    # Twin CDJ decks + central brass rotary mixer (total height 980 mm)
    for side, dx in [("left", -340), ("right", 340)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"cdj_deck_{side}", 320, 420, 48), *DARK), x=dx, y=20, z=908))
        parts.append(s3d.at(s3d.material(s3d.box(f"cdj_screen_{side}", 140, 120, 12), *SCREEN), x=dx, y=-60, z=956))

    mixer = s3d.at(s3d.material(s3d.box("brass_rotary_mixer", 260, 420, 72), *BRASS), z=908)
    parts.append(mixer)

    return s3d.assembly("ev_dj_booth_analog_rotary_stand", *parts)
