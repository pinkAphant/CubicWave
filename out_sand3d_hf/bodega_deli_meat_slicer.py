"""Commercial countertop tilted deli meat slicer seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C6CCD2")
RUBBER = ("rubber", "#1E2022")
STEEL = ("brushed_steel", "#DCE2E8")
BLACK = ("plastic", "#23262A")


def build():
    parts = []
    # 4 rubber feet at z=0 (spans y=-175..+175)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"rubber_foot_{sx}_{sy}", 50, 24), *RUBBER),
                        x=sx * 200,
                        y=sy * 150,
                        z=0,
                    )
                )

    # Contoured cast aluminium motor base (490 x 400 x 130 at z=24..154)
    motor_base = s3d.at(
        s3d.material(s3d.box("motor_base", 490, 396, 130), *ALU),
        x=15,
        y=4,
        z=24,
    )
    parts.append(motor_base)

    # Motor housing cylinder
    with s3d.facets(10):
        motor_cyl = s3d.at(
            s3d.material(s3d.cylinder("motor_housing", 150, 190), *ALU),
            x=20,
            y=40,
            z=180,
            ry=90,
        )
        parts.append(motor_cyl)

        # Thickness-adjust dial knob anchored into motor_base (-Y face)
        dial = s3d.at(
            s3d.material(s3d.cylinder("thickness_dial", 48, 30), *BLACK),
            x=-160,
            y=-176,
            z=100,
            rx=90,
        )
        parts.append(dial)

    # Angled circular rotary blade disc (d=280, h=14, facets(16)) inside thicker guard rim (offset Y=16)
    with s3d.facets(16):
        blade = s3d.at(
            s3d.material(s3d.cylinder("rotary_blade", 280, 14), *STEEL),
            x=10,
            y=10,
            z=246,
            rx=70,
        )
        guard_rim = s3d.at(
            s3d.material(s3d.tube("blade_guard_rim", 304, 272, 24), *ALU),
            x=10,
            y=16,
            z=246,
            rx=70,
        )
        parts.extend([blade, guard_rim])

    # Inclined brushed_steel food carriage chute with black plastic handle on prismatic joint
    chute_bed = s3d.at(
        s3d.material(s3d.box("carriage_chute", 210, 200, 24), *STEEL),
        x=-110,
        y=-110,
        z=166,
        rx=20,
    )
    chute_wall = s3d.at(
        s3d.material(s3d.box("carriage_backplate", 190, 20, 120), *STEEL),
        x=-110,
        y=-188,
        z=168,
        rx=20,
    )
    chute_handle = s3d.at(
        s3d.material(s3d.box("carriage_handle", 60, 100, 38), *BLACK),
        x=-230,
        y=-150,
        z=182,
    )
    carriage_grp = s3d.group("carriage_group", chute_bed, chute_wall, chute_handle)
    slide = s3d.joint(
        "carriage_slide",
        carriage_grp,
        on=s3d.bbox(motor_base, "-Y-Z"),
        kind="prismatic",
        axis="X",
        range=(-120, 120),
    )

    return s3d.assembly("bodega_deli_meat_slicer", *parts, slide)
