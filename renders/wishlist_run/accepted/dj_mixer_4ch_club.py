"""Four-channel club DJ mixer with vertical faders, FX dials, and cyan LEDs."""
import sand3d as s3d

WIDTH = 330
DEPTH = 410
HEIGHT = 112

METAL = ("painted_metal", "#1e2228")
DARK = ("painted_metal", "#12151a")
CYAN = ("light", "#48e8ff")
SILVER = ("brushed_steel", "#b8c2cc")


def build():
    parts = []
    # Main mixer chassis (330 x 410 x 44)
    chassis = s3d.at(s3d.material(s3d.box("mixer_chassis", WIDTH, DEPTH, 44), *METAL), z=0)
    parts.append(chassis)

    # Four vertical fader tracks & caps
    with s3d.facets(6):
        for i in range(4):
            fx = -110 + i * 48
            track = s3d.at(s3d.material(s3d.box(f"fader_track_{i}", 10, 110, 10), *DARK), x=fx, y=-90, z=44)
            cap = s3d.at(s3d.material(s3d.box(f"fader_cap_{i}", 24, 18, 14), *SILVER), x=fx, y=-120 + i * 12, z=54)
            parts.extend([track, cap])

            # FX rotary dial bank
            dial = s3d.at(s3d.material(s3d.cylinder(f"fx_dial_{i}", 26, 22), *DARK), x=fx, y=60, z=44)
            # Cyan level LEDs
            led = s3d.at(s3d.material(s3d.box(f"level_led_{i}", 14, 14, 10), *CYAN), x=fx, y=150, z=44)
            parts.extend([dial, led])

    return s3d.assembly("dj_mixer_4ch_club", *parts)
