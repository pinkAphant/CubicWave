"""Wall-mounted commercial stainless infrared salamander broiler with pull-out grate."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#C2C8CE")
EMITTER = ("light", "#FF6B2B")
KNOB_BLACK = ("plastic", "#202328")
CHROME = ("chrome", "#D4D9DF")

W, D, H = 900, 480, 460


def build():
    parts = []
    # Open-front brushed_steel cooking hood built from separate floor, back, left, right, top walls
    floor_tray = s3d.at(s3d.material(s3d.box("drip_tray_floor", 900, 480, 36), *BRUSHED), x=0, y=0, z=0)
    back_wall = s3d.at(s3d.material(s3d.box("broiler_back_wall", 892, 36, 388), *BRUSHED), x=0, y=222, z=36)
    left_wall = s3d.at(s3d.material(s3d.box("broiler_left_wall", 42, 472, 388), *BRUSHED), x=-429, y=0, z=36)
    right_wall = s3d.at(s3d.material(s3d.box("broiler_right_wall", 42, 472, 388), *BRUSHED), x=429, y=0, z=36)
    top_hood = s3d.at(s3d.material(s3d.box("broiler_top_hood", 900, 480, 40), *BRUSHED), x=0, y=0, z=420)
    parts.extend([floor_tray, back_wall, left_wall, right_wall, top_hood])

    # Top glowing orange ceramic broiler emitter bar
    emitter = s3d.at(s3d.material(s3d.box("infrared_emitter_bar", 760, 260, 24), *EMITTER), x=0, y=10, z=398)
    parts.append(emitter)

    # Side heat-control knobs on front face of right wall
    with s3d.facets(8):
        for k_i, kz in enumerate((180, 290)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"heat_control_knob_{k_i+1}", 36, 22), *KNOB_BLACK),
                x=429, y=-218, z=kz, rx=90,
            )
            parts.append(knob)

    # Pull-out chrome wire broiling grate on `broiler_rack_slide` (axis='-Y', range=(0, 260))
    rack_bars = []
    frame_l = s3d.at(s3d.material(s3d.box("grate_side_left", 16, 420, 16), *CHROME), x=-390, y=-10, z=160)
    frame_r = s3d.at(s3d.material(s3d.box("grate_side_right", 16, 420, 16), *CHROME), x=390, y=-10, z=160)
    frame_f = s3d.at(s3d.material(s3d.box("grate_front_bar", 780, 18, 24), *CHROME), x=0, y=-220, z=156)
    frame_b = s3d.at(s3d.material(s3d.box("grate_back_bar", 780, 16, 24), *CHROME), x=0, y=200, z=156)
    rack_bars.extend([frame_l, frame_r, frame_f, frame_b])
    for w_i in range(9):
        wx = -320 + w_i * 80
        wire = s3d.at(s3d.material(s3d.box(f"grate_wire_{w_i+1}", 10, 404, 10), *CHROME), x=wx, y=-10, z=163)
        rack_bars.append(wire)

    rack_group = s3d.group("broiler_grate_group", *rack_bars)
    rack_joint = s3d.joint(
        "broiler_rack_slide",
        rack_group,
        on=s3d.bbox(back_wall, "-Y"),
        kind="prismatic",
        axis="-Y",
        range=(0, 260),
    )
    parts.append(rack_joint)

    return s3d.assembly("diner_salamander_broiler", *parts)
