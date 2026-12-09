"""Roadside gas-station price pylon with twin legs and three LED price readouts."""
import sand3d as s3d

CONCRETE = ("concrete", "#787A74")
RED = ("painted_metal", "#C82824")
LED = ("light", "#FF4238")

WIDTH = 1380
DEPTH = 420
HEIGHT = 3600


def build():
    parts = []
    # Concrete base seated at z=0
    base = s3d.at(s3d.material(s3d.box("pylon_concrete_base", WIDTH, DEPTH, 240), *CONCRETE), z=0)
    parts.append(base)

    # Twin-leg painted_metal frame (z=240..3600)
    for side, lx in [("left", -520), ("right", 520)]:
        leg = s3d.at(s3d.material(s3d.box(f"pylon_leg_{side}", 120, 160, 3360), *RED), x=lx, z=240)
        parts.append(leg)

    # Three stacked LED price readout panels
    for i in range(3):
        panel = s3d.at(s3d.material(s3d.box(f"pylon_led_panel_{i}", 1160, 120, 320), *LED), z=1240 + i * 760)
        parts.append(panel)

    return s3d.assembly("station_price_totem_pylon", *parts)
