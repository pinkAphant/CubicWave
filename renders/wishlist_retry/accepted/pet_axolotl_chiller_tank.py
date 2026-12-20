"""Cool-water axolotl aquarium with river rocks, PVC hide, and clip-on fan."""
import sand3d as s3d

GLASS = ("glass", "#d8f2fa")
WATER = ("water", "#8ed8f0")
ROCK = ("rock", "#6c727a")
PIPE = ("plastic", "#f4f4f0")
FAN = ("plastic", "#2d323a")


def build():
    parts = []
    # Smooth river pebbles at tank floor (z=12..32)
    with s3d.facets(6):
        for i, (rx, ry) in enumerate(((-180, -60), (-120, 40), (160, -50), (190, 60), (20, -80))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"river_rock_{i}", 48), *ROCK), x=rx, y=ry, z=12))

    # Glass tank walls (620 x 320 x 360)
    parts.append(s3d.at(s3d.material(s3d.box("tank_floor", 620, 320, 12), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tank_back", 620, 12, 348), *GLASS), y=154, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("tank_left", 12, 296, 348), *GLASS), x=-304, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("tank_right", 12, 296, 348), *GLASS), x=304, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("tank_front", 600, 12, 348), *GLASS), y=-154, z=12))

    # Water volume + PVC pipe hide + clip-on cooling fan
    parts.append(s3d.at(s3d.material(s3d.box("tank_water", 588, 284, 260), *WATER), z=14))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("pipe_hide", 110, 76, 180), *PIPE), x=120, y=20, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("fan_mount", 90, 24, 90), *FAN), x=-220, y=-166, z=220))
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_blade", 76, 16), *FAN), x=-220, y=-174, z=265, rx=90))

    return s3d.assembly("pet_axolotl_chiller_tank", *parts)
