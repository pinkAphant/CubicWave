"""Modular skatepark funbox with angled kicker ramps and central grind ledge."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
STEEL = ("steel", "#585E66")
COPING = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Central grind ledge block (1500 x 420 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("funbox_grind_ledge", 1500, 420, 220), *STEEL), y=240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("funbox_coping", 1500, 40, 40), *COPING), y=40, z=220))

    # Left & right angled kicker ramps (600 x 420 x 380)
    for side, sx in [("left", -450), ("right", 450)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"kicker_base_{side}", 600, 420, 120), *OAK), x=sx, y=-240, z=0))
        parts.append(s3d.at(s3d.material(s3d.wedge(f"kicker_ramp_{side}", 600, 420, 260), *OAK), x=sx, y=-240, z=120))

    return s3d.assembly("hobby_skate_funbox_kicker_pair", *parts)
