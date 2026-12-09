"""Retro cassette-tape styled Qi charger pad with twin spoked reel hubs."""
import sand3d as s3d

SHELL = ("plastic", "#E4DDD0")
STEEL = ("steel", "#454950")
ORANGE = ("painted_metal", "#D95B26")
LED = ("light", "#5CE0FF")


def build():
    parts = []
    # Main cassette shell (112 x 72 x 14 at z=0)
    shell = s3d.at(s3d.material(s3d.box("cassette_shell", 112, 72, 14), *SHELL), z=0)
    parts.append(shell)

    # Orange stripe label on top
    stripe = s3d.at(s3d.material(s3d.box("stripe_label", 96, 22, 4), *ORANGE), z=14)
    parts.append(stripe)

    # Twin steel spoked reel hubs (z=14..18)
    with s3d.facets(16):
        for side, hx in [("left", -26), ("right", 26)]:
            hub = s3d.at(s3d.material(s3d.cylinder(f"reel_hub_{side}", 36, 4), *STEEL), x=hx, y=4, z=14)
            parts.append(hub)

    # Cyan charge indicator LED
    led = s3d.at(s3d.material(s3d.box("charge_led", 10, 10, 4), *LED), x=42, y=-22, z=14)
    parts.append(led)

    return s3d.assembly("qi_charger_cassette_retro", *parts)
