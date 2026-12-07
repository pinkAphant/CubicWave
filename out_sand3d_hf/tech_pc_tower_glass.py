"""Modern matte-black steel gaming PC tower with glass side door."""
import sand3d as s3d

STEEL = ("steel", "#23262B")
DARK = ("plastic", "#17191D")
CYAN = ("light", "#38BDF8")
GLASS = ("glass", "#8FB8C8")


def build():
    parts = []

    # Hollowed main chamber: bottom, top, rear, right side, front frame
    bottom_plate = s3d.at(
        s3d.material(s3d.box("case_bottom_plate", 220, 450, 24), *STEEL),
        z=0,
    )
    top_plate = s3d.at(
        s3d.material(s3d.box("case_top_plate", 220, 450, 24), *STEEL),
        z=436,
    )
    rear_plate = s3d.at(
        s3d.material(s3d.box("case_rear_plate", 220, 22, 412), *STEEL),
        x=0,
        y=214,
        z=24,
    )
    right_plate = s3d.at(
        s3d.material(s3d.box("case_right_plate", 22, 406, 412), *STEEL),
        x=99,
        y=0,
        z=24,
    )
    front_bezel = s3d.at(
        s3d.material(s3d.box("case_front_bezel", 220, 24, 412), *DARK),
        x=0,
        y=-213,
        z=24,
    )
    psu_shroud = s3d.at(
        s3d.material(s3d.box("psu_shroud", 184, 390, 96), *DARK),
        x=0,
        y=10,
        z=24,
    )
    mobo_plate = s3d.at(
        s3d.material(s3d.box("motherboard_plate", 20, 310, 270), *DARK),
        x=78,
        y=30,
        z=135,
    )
    gpu_shroud = s3d.at(
        s3d.material(s3d.box("gpu_shroud_block", 120, 260, 44), *STEEL),
        x=24,
        y=20,
        z=220,
    )
    gpu_led = s3d.at(
        s3d.material(s3d.box("gpu_cyan_strip", 12, 240, 12), *CYAN),
        x=-34,
        y=20,
        z=236,
    )
    parts.extend([bottom_plate, top_plate, rear_plate, right_plate, front_bezel, psu_shroud, mobo_plate, gpu_shroud, gpu_led])

    # 3 glowing front intake fan rings
    with s3d.facets(12):
        for i in range(3):
            fan_ring = s3d.at(
                s3d.material(s3d.tube(f"front_fan_ring_{i}", 118, 96, 12), *CYAN),
                x=0,
                y=-214,
                z=96 + i * 130,
                rx=90,
            )
            parts.append(fan_ring)

    # Steel-framed tinted glass side door on revolute joint
    door_frame_t = s3d.at(
        s3d.material(s3d.box("door_frame_top", 16, 406, 22), *STEEL),
        x=-102,
        y=0,
        z=414,
    )
    door_frame_b = s3d.at(
        s3d.material(s3d.box("door_frame_bot", 16, 406, 22), *STEEL),
        x=-102,
        y=0,
        z=24,
    )
    door_glass = s3d.at(
        s3d.material(s3d.box("tinted_glass_panel", 8, 390, 368), *GLASS),
        x=-102,
        y=0,
        z=46,
    )
    door_group = s3d.group("glass_door_group", door_frame_t, door_frame_b, door_glass)

    door_joint = s3d.joint(
        "side_panel_hinge",
        door_group,
        on=s3d.bbox(front_bezel, "-X+Y"),
        kind="revolute",
        axis="Z",
        range=(0, 110),
    )

    return s3d.assembly("tech_pc_tower_glass", *parts, door_joint)
