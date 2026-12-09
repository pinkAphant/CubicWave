"""Cast-iron 3-ton benchtop arbor press seated at z=0."""
import sand3d as s3d

PAINTED = ("painted_metal", "#384A5A")
STEEL = ("steel", "#585C62")
CHROME = ("chrome", "#B8C0C8")


def build():
    parts = []
    # Curved C-frame cast-iron body (320 x 480 x 620)
    base_plate = s3d.at(s3d.material(s3d.box("press_base_plate", 320, 480, 44), *PAINTED), z=0)
    rear_column = s3d.at(s3d.material(s3d.box("press_rear_column", 180, 120, 576), *PAINTED), y=160, z=44)
    top_arm = s3d.at(s3d.material(s3d.box("press_top_arm", 180, 360, 110), *PAINTED), y=40, z=510)
    parts.extend([base_plate, rear_column, top_arm])

    # Slotted rotary steel anvil plate
    anvil = s3d.at(s3d.material(s3d.box("rotary_anvil_plate", 240, 240, 28), *STEEL), y=-40, z=44)
    parts.append(anvil)

    # Square toothed ram + chrome guide rod
    with s3d.facets(12):
        ram = s3d.at(s3d.material(s3d.box("square_toothed_ram", 48, 48, 180), *STEEL), y=-40, z=330)
        guide_rod = s3d.at(s3d.material(s3d.cylinder("chrome_guide_rod", 32, 220), *CHROME), y=-40, z=290)
        parts.extend([ram, guide_rod])

    # Spoked lever bar
    with s3d.facets(8):
        lever_hub = s3d.at(s3d.material(s3d.cylinder("lever_hub", 44, 60), *STEEL), x=90, y=160, z=560, ry=90)
        lever_bar = s3d.at(s3d.material(s3d.cylinder("lever_bar", 18, 260), *CHROME), x=140, y=160, z=560, ry=90)
        parts.extend([lever_hub, lever_bar])

    return s3d.assembly("welding_bench_arbor_press", *parts)
