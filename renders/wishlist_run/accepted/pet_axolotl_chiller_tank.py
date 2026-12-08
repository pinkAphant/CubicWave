"""Cool-water axolotl aquarium with river rocks, PVC hide, and clip-on fan."""
import sand3d as s3d

GLASS = ("glass", "#d8f2fa")
WATER = ("water", "#86d9f0")
ROCK = ("rock", "#6c727a")
PIPE = ("plastic", "#f4f4f0")
FAN = ("plastic", "#23262c")
FAN_LED = ("light", "#48e8ff")


def build():
    parts = []
    # Glass tank (620 x 320 x 360)
    parts.append(s3d.at(s3d.material(s3d.box("tank_floor", 620, 320, 16), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_back", 620, 16, 344), *GLASS), y=152, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_left", 16, 288, 344), *GLASS), x=-302, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_right", 16, 288, 344), *GLASS), x=302, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("tank_front", 588, 16, 344), *GLASS), y=-152, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("chiller_water", 584, 284, 240), *WATER), z=16))

    # Smooth river rocks
    with s3d.facets(6):
        for i, (rx, ry) in enumerate(((-180, -40), (-110, 20), (140, -30), (190, 40))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"river_rock_{i}", 64), *ROCK), x=rx, y=ry, z=16))

    # PVC pipe hide tunnel
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("pvc_hide", 110, 84, 160), *PIPE), x=40, y=20, z=16))

    # Clip-on cooling fan on top-right
    parts.append(s3d.at(s3d.material(s3d.box("fan_clip", 48, 48, 24), *FAN), x=240, y=110, z=336))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_hub", 72, 20), *FAN), x=240, y=110, z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_led_ring", 76, 8), *FAN_LED), x=240, y=110, z=352))

    return s3d.assembly("pet_axolotl_chiller_tank", *parts)
