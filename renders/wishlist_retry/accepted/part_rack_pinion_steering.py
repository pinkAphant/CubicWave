"""Rack-and-pinion steering assembly with rubber bellows boots and tie-rod ends."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#222428")
STEEL = ("steel", "#383C42")

LENGTH = 1180
WIDTH = 180
HEIGHT = 180


def build():
    with s3d.facets(10):
        # Main rack tube along X at z=90 (d=64)
        rack_tube = s3d.at(
            s3d.material(s3d.cylinder("rack_main_tube", 64, LENGTH), *ALU),
            x=-LENGTH // 2,
            z=90,
            ry=90,
        )

        # Pinion housing centered at x=0, z=0..180
        pinion_housing = s3d.at(
            s3d.material(s3d.box("pinion_housing", 110, 110, 180), *ALU),
            x=0,
            y=0,
            z=0,
        )

        # Pinion stub protruding +Y
        pinion_stub = s3d.at(
            s3d.material(s3d.cylinder("pinion_stub", 36, 70), *STEEL),
            x=0,
            y=55,
            z=90,
            rx=-90,
        )

        # Rubber accordion bellows boots at x=+-460
        boots = []
        for side in (-1, 1):
            boot = s3d.at(
                s3d.material(s3d.cylinder(f"bellows_boot_{side}", 96, 120), *RUBBER),
                x=side * 460 - 60,
                y=0,
                z=90,
                ry=90,
            )
            boots.append(boot)

        # Steel tie-rod ends at x=+-560 (spanning exact 1180 mm)
        tie_rods = []
        for side in (-1, 1):
            tie_rod = s3d.at(
                s3d.material(s3d.box(f"tie_rod_end_{side}", 60, 44, 44), *STEEL),
                x=side * 560 - 30,
                y=-22,
                z=68,
            )
            tie_rods.append(tie_rod)

    return s3d.assembly(
        "part_rack_pinion_steering",
        rack_tube,
        pinion_housing,
        pinion_stub,
        *boots,
        *tie_rods,
    )
