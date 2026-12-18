"""Vintage walnut and brushed steel reel-to-reel tape deck with twin 10-inch reels."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4A2E")
STEEL = ("brushed_steel", "#9AA2AA")
ALUM = ("aluminium", "#C4CCD4")
DARK = ("painted_metal", "#24262A")


def build():
    parts = []
    # Main walnut chassis (440 x 240 x 220 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("deck_chassis", 440, 240, 220), *WALNUT), z=0)
    parts.append(chassis)

    # Brushed steel front control fascia
    fascia = s3d.at(s3d.material(s3d.box("front_fascia", 410, 16, 190), *STEEL), y=-122, z=15)
    parts.append(fascia)

    # Twin 10-inch aluminium tape reels on top (z=220..480)
    with s3d.facets(8):
        for side, rx in [("left", -115), ("right", 115)]:
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_{side}", 210, 260), *ALUM),
                x=rx,
                y=20,
                z=220,
            )
            parts.append(reel)

    # 3 brushed steel transport control knobs on front fascia
    with s3d.facets(6):
        for i, kx in enumerate([-140, -90, -40]):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"transport_knob_{i}", 28, 24), *STEEL),
                x=kx,
                y=-128,
                z=55,
                rx=90,
            )
            parts.append(knob)

    return s3d.assembly("audio_reel_to_reel_deck", *parts)
