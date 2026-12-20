"""Roadside gas-station price pylon with twin legs and three LED readouts."""
import sand3d as s3d

WIDTH = 1380
DEPTH = 420
HEIGHT = 3600
CONCRETE = ("concrete", "#787A74")
RED = ("painted_metal", "#C82824")
LED = ("light", "#FF4238")


def build():
    base = s3d.at(s3d.material(s3d.box("pylon_concrete_base", WIDTH, DEPTH, 240), *CONCRETE), z=0)
    parts = [base]
    for side, x in (("left", -540), ("right", 540)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_frame_leg_{side}", 120, 120, 3240), *RED), x=x, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("pylon_crown_beam", WIDTH, 120, 120), *RED), z=3480))
    for i, z in enumerate((650, 1450, 2250)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pylon_led_panel_{i}", 960, 80, 500), *LED), z=z))
    return s3d.assembly("station_price_totem_pylon", *parts)
