"""Low-profile tarmac baggage tow tractor seated at z=0."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE6D8")
DARK = ("painted_metal", "#2A2E34")
RUBBER = ("rubber", "#1E2024")
AMBER = ("light", "#FFAA28")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # 4 solid rubber tires (320 dia x 220 wide) at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tug_tire_{sx}_{sy}", 320, 220), *RUBBER),
                    x=sx * 560,
                    y=sy * 920,
                    z=160,
                    ry=90,
                )
                parts.append(tire)

    # Heavy-steel chassis (1340 x 2940 x 220 at z=120)
    chassis = s3d.at(
        s3d.material(s3d.box("tug_chassis", 1340, 2940, 220), *DARK),
        x=0,
        y=0,
        z=120,
    )
    parts.append(chassis)

    # Front engine cowling (1180 x 960 x 480 at z=340)
    cowling = s3d.at(
        s3d.material(s3d.box("tug_engine_cowling", 1180, 960, 480), *CREAM),
        x=0,
        y=-920,
        z=340,
    )
    parts.append(cowling)

    # Open-sided cab floor + rear luggage deck (1240 x 1100 x 120 at z=340)
    cab_floor = s3d.at(
        s3d.material(s3d.box("tug_cab_floor", 1240, 1100, 120), *CREAM),
        x=0,
        y=180,
        z=340,
    )
    parts.append(cab_floor)

    # Driver seat
    seat = s3d.at(
        s3d.material(s3d.box("tug_driver_seat", 460, 420, 380), *DARK),
        x=0,
        y=320,
        z=460,
    )
    parts.append(seat)

    # Rear pintle hitch (220 x 260 x 180 at y=1470 -> total Y = 2940 mm)
    hitch = s3d.at(
        s3d.material(s3d.box("tug_pintle_hitch", 220, 260, 180), *STEEL),
        x=0,
        y=1470,
        z=220,
    )
    parts.append(hitch)

    # Roof canopy (1280 x 1160 x 80 at z=1400 -> total Z = 1480 mm)
    roof = s3d.at(
        s3d.material(s3d.box("tug_roof_canopy", 1280, 1160, 80), *CREAM),
        x=0,
        y=180,
        z=1400,
    )
    parts.append(roof)

    # 4 canopy support posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"tug_canopy_post_{sx}_{sy}", 60, 60, 840), *STEEL),
                x=sx * 580,
                y=180 + sy * 520,
                z=460,
            )
            parts.append(post)

    # Amber roof beacon (140 x 140 x 120 at z=1360)
    beacon = s3d.at(
        s3d.material(s3d.box("tug_roof_beacon", 140, 140, 120), *AMBER),
        x=0,
        y=180,
        z=1360,
    )
    parts.append(beacon)

    return s3d.assembly("utility_airport_baggage_tug", *parts)
