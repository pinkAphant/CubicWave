"""20-ton red steel H-frame floor hydraulic shop press with adjustable bed and sliding ram."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#C42A24")
DARK_STEEL = ("steel", "#282C32")
CHROME = ("chrome", "#D2D7DE")
GAUGE_FACE = ("ceramic", "#F0EEE6")

W, D, H = 820, 620, 1860


def build():
    parts = []
    # Wide flanged floor feet at z=0 .. 44 (620 mm deep)
    for side, fx in (("left", -340), ("right", 340)):
        foot = s3d.at(s3d.material(s3d.box(f"floor_foot_plate_{side}", 140, 620, 44), *CRIMSON), x=fx, y=0, z=0)
        gusset_f = s3d.at(s3d.material(s3d.box(f"foot_gusset_front_{side}", 32, 164, 120), *CRIMSON), x=fx, y=-158, z=40)
        gusset_b = s3d.at(s3d.material(s3d.box(f"foot_gusset_back_{side}", 32, 164, 120), *CRIMSON), x=fx, y=158, z=40)
        # Vertical H-frame column (z=44..1860)
        col_f = s3d.at(s3d.material(s3d.box(f"frame_column_front_{side}", 72, 48, 1816), *CRIMSON), x=fx, y=-54, z=44)
        col_b = s3d.at(s3d.material(s3d.box(f"frame_column_back_{side}", 72, 48, 1816), *CRIMSON), x=fx, y=54, z=44)
        parts.extend([foot, gusset_f, gusset_b, col_f, col_b])

    # Top crosshead twin beams (z=1718..1852, proud on Y to avoid coplanar Z-fighting with columns)
    head_f = s3d.at(s3d.material(s3d.box("top_crosshead_front", 820, 56, 134), *CRIMSON), x=0, y=-54, z=1718)
    head_b = s3d.at(s3d.material(s3d.box("top_crosshead_back", 820, 56, 134), *CRIMSON), x=0, y=54, z=1718)
    head_plate = s3d.at(s3d.material(s3d.box("jack_mount_plate", 240, 156, 22), *DARK_STEEL), x=0, y=0, z=1704)
    parts.extend([head_f, head_b, head_plate])

    # Adjustable horizontal twin-beam bolster press bed at z=860 + pins + two steel arbor plates
    bed_f = s3d.at(s3d.material(s3d.box("bolster_bed_front", 800, 42, 110), *CRIMSON), x=0, y=-54, z=860)
    bed_b = s3d.at(s3d.material(s3d.box("bolster_bed_back", 800, 42, 110), *CRIMSON), x=0, y=54, z=860)
    parts.extend([bed_f, bed_b])

    with s3d.facets(8):
        for side, px in (("left", -340), ("right", 340)):
            pin = s3d.at(s3d.material(s3d.cylinder(f"bed_support_pin_{side}", 28, 190), *CHROME), x=px, y=95, z=846, rx=90)
            parts.append(pin)

    for side, ax in (("left", -90), ("right", 90)):
        arbor = s3d.at(s3d.material(s3d.box(f"steel_arbor_plate_{side}", 140, 180, 28), *DARK_STEEL), x=ax, y=0, z=970)
        parts.append(arbor)

    # Red hydraulic bottle jack + pressure gauge on top crosshead
    with s3d.facets(10):
        jack_body = s3d.at(s3d.material(s3d.cylinder("bottle_jack_cylinder", 120, 260), *CRIMSON), x=0, y=0, z=1444)
        gauge = s3d.at(s3d.material(s3d.cylinder("pressure_gauge_dial", 86, 28), *GAUGE_FACE), x=140, y=-76, z=1790, rx=90)
        pump_lever = s3d.at(s3d.material(s3d.cylinder("jack_pump_handle", 20, 320), *CHROME), x=50, y=0, z=1510, ry=45)
        parts.extend([jack_body, gauge, pump_lever])

    # Vertically sliding press ram plate on prismatic joint `press_ram_slide` (axis='-Z', range=(0, 180))
    with s3d.facets(8):
        ram_rod = s3d.at(s3d.material(s3d.cylinder("press_ram_piston", 52, 220), *CHROME), x=0, y=0, z=1230)
    ram_plate = s3d.at(s3d.material(s3d.box("press_ram_plate", 480, 124, 56), *DARK_STEEL), x=0, y=0, z=1180)
    ram_group = s3d.group("press_ram_group", ram_rod, ram_plate)

    ram_joint = s3d.joint(
        "press_ram_slide",
        ram_group,
        on=s3d.bbox(jack_body, "-Z"),
        kind="prismatic",
        axis="-Z",
        range=(0, 180),
    )
    parts.append(ram_joint)

    return s3d.assembly("garage_hydraulic_shop_press", *parts)
