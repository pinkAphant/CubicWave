"""Countertop 6-head fountain soda and ice dispenser seated at z=0."""
import sand3d as s3d

BLACK = ("plastic", "#22252A")
STEEL = ("brushed_steel", "#C2C8CE")
HEADER = ("light", "#FF5C5C")
PADDLES = ["#E63946", "#F4A261", "#2A9D8F", "#457B9D", "#9B5DE5", "#E9C46A"]


def build():
    # Drip tray base + slotted drain grate at z=0..90
    base = s3d.at(
        s3d.material(s3d.box("drip_tray_base", 680, 620, 80), *BLACK),
        z=0,
    )
    grate = s3d.at(
        s3d.material(s3d.box("drain_grate", 620, 220, 14), *STEEL),
        y=-180,
        z=76,
    )

    # Insulated ice-bin turret (z=80..740)
    turret = s3d.at(
        s3d.material(s3d.box("ice_bin_turret", 680, 400, 660), *BLACK),
        y=110,
        z=80,
    )
    trim_panel = s3d.at(
        s3d.material(s3d.box("front_steel_panel", 660, 16, 460), *STEEL),
        y=-96,
        z=90,
    )

    # Overhanging front nozzle valance (inset 4 mm from turret sides)
    valance = s3d.at(
        s3d.material(s3d.box("nozzle_valance", 672, 220, 130), *STEEL),
        y=-180,
        z=580,
    )

    # Illuminated red-and-white brand header panel seated solidly on ice_bin_turret (z=740..860)
    header = s3d.at(
        s3d.material(s3d.box("brand_header_panel", 660, 40, 120), *HEADER),
        y=-60,
        z=740,
    )

    parts = [base, grate, turret, trim_panel, valance, header]

    # 6 stepped black plastic valve nozzles with bright flavored push-lever paddles
    xs = [-270, -180, -90, 90, 180, 270]
    for i, (nx, hex_c) in enumerate(zip(xs, PADDLES)):
        nozzle = s3d.at(
            s3d.material(s3d.box(f"valve_nozzle_{i}", 42, 60, 70), *BLACK),
            x=nx,
            y=-220,
            z=510,
        )
        paddle = s3d.at(
            s3d.material(s3d.box(f"flavor_paddle_{i}", 36, 16, 86), "plastic", hex_c),
            x=nx,
            y=-190,
            z=440,
        )
        parts.extend([nozzle, paddle])

    # Central brushed_steel ice chute
    ice_chute = s3d.at(
        s3d.material(s3d.box("central_ice_chute", 84, 70, 110), *STEEL),
        x=0,
        y=-200,
        z=470,
    )
    parts.append(ice_chute)

    return s3d.assembly("bodega_fountain_soda_machine", *parts)
