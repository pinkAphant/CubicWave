"""Stylized low-poly carnival funnel cake stand with twin fryer vats and exhaust hood."""
import sand3d as s3d

RED = ("painted_metal", "#D8382C")
STEEL = ("steel", "#B8C0C8")
WHITE = ("painted_metal", "#F4F4F0")
DARK = ("painted_metal", "#22262C")
OIL = ("light", "#FFAA2B")

WIDTH = 2200
DEPTH = 1400
HEIGHT = 2450


def build():
    parts = []
    # Striped fairground booth base (2200 x 1400 x 920)
    parts.append(s3d.at(s3d.material(s3d.box("booth_base", WIDTH, DEPTH, 920), *RED), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", WIDTH, DEPTH, 60), *WHITE), z=920))
    for sx in (-770, -385, 0, 385, 770):
        parts.append(s3d.at(s3d.material(s3d.box(f"stripe_{sx}", 180, 24, 860), *WHITE), x=sx, y=-700, z=30))

    # Twin deep-fryer vats + glowing oil + steel exhaust hood (z=980..2450)
    with s3d.facets(12):
        for side, fx in [("left", -480), ("right", 480)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"fryer_vat_{side}", 560, 520, 260), *STEEL), x=fx, y=0, z=980))
            parts.append(s3d.at(s3d.material(s3d.box(f"fryer_oil_{side}", 480, 440, 40), *OIL), x=fx, y=0, z=1240))
        parts.append(s3d.at(s3d.material(s3d.box("exhaust_hood", 1600, 680, 320), *STEEL), x=0, y=80, z=1520))
        parts.append(s3d.at(s3d.material(s3d.box("hood_chimney", 420, 420, 610), *DARK), x=0, y=120, z=1840))

    # Powdered-sugar shaker shelf
    parts.append(s3d.at(s3d.material(s3d.box("shaker_shelf", 1200, 220, 40), *WHITE), x=0, y=480, z=1240))
    for i, sx in enumerate((-360, -120, 120, 360)):
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sugar_shaker_{i}", 90, 160), *WHITE), x=sx, y=480, z=1280))

    return s3d.assembly("ev_carnival_kiosk_funnel_cake_stand", *parts)
