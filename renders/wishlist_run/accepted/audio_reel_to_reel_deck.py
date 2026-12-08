"""Vintage walnut and brushed-steel reel-to-reel tape deck with twin 10-inch reels."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4A2E")
STEEL = ("brushed_steel", "#9AA2AA")
ALU = ("aluminium", "#C4CCD4")
DARK = ("painted_metal", "#22252A")
RED = ("plastic", "#C9342C")


def build():
    parts = []
    # Main walnut chassis (440 x 240 x 220 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("deck_chassis", 440, 240, 220), *WALNUT), z=0)
    parts.append(chassis)

    # Brushed steel front control fascia
    fascia = s3d.at(s3d.material(s3d.box("front_fascia", 410, 16, 180), *STEEL), y=-122, z=20)
    parts.append(fascia)

    # Twin 10-inch (254 mm) aluminium tape reels seated on top at z=220..480
    with s3d.facets(12):
        for side, rx in [("left", -110), ("right", 110)]:
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_{side}", 254, 24), *ALU),
                x=rx, y=20, z=220,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"reel_hub_{side}", 64, 36), *DARK),
                x=rx, y=20, z=244,
            )
            parts.extend([reel, hub])

    # Red record button & 3 chrome transport keys on fascia
    rec_btn = s3d.at(s3d.material(s3d.box("record_button", 28, 14, 28), *RED), x=-160, y=-132, z=50)
    parts.append(rec_btn)
    for i in range(3):
        key = s3d.at(
            s3d.material(s3d.box(f"transport_key_{i}", 36, 14, 24), *STEEL),
            x=-40 + i * 52, y=-132, z=50,
        )
        parts.append(key)

    return s3d.assembly("audio_reel_to_reel_deck", *parts)
