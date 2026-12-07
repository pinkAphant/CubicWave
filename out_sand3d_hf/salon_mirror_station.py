"""Wall-mounted barbershop and salon styling mirror station."""
import sand3d as s3d

WALNUT = ("walnut", "#54341E")
MIRROR_GLASS = ("glass", "#CCE0E8")
SCONCE = ("light", "#FFF2D0")
CHROME = ("chrome", "#D2D7DC")
BARBICIDE = ("glass", "#2A8CE0")
DARK = ("plastic", "#24272C")


def build():
    parts = []

    # Lower support legs/back panel from z=0 to z=660
    lower_back = s3d.at(
        s3d.material(s3d.box("station_lower_back", 912, 24, 660), *WALNUT),
        x=0,
        y=204,
        z=0,
    )
    leg_l = s3d.at(
        s3d.material(s3d.box("station_leg_left", 48, 48, 660), *WALNUT),
        x=-436,
        y=-192,
        z=0,
    )
    leg_r = s3d.at(
        s3d.material(s3d.box("station_leg_right", 48, 48, 660), *WALNUT),
        x=436,
        y=-192,
        z=0,
    )
    parts.extend([lower_back, leg_l, leg_r])

    # Mirror frame & glass panel (z=780..1880)
    mirror_back = s3d.at(
        s3d.material(s3d.box("mirror_backing_board", 912, 24, 1092), *WALNUT),
        x=0,
        y=204,
        z=784,
    )
    frame_top = s3d.at(
        s3d.material(s3d.box("mirror_frame_top", 920, 42, 48), *WALNUT),
        x=0,
        y=198,
        z=1832,
    )
    frame_l = s3d.at(
        s3d.material(s3d.box("mirror_frame_left", 48, 42, 1052), *WALNUT),
        x=-436,
        y=198,
        z=780,
    )
    frame_r = s3d.at(
        s3d.material(s3d.box("mirror_frame_right", 48, 42, 1052), *WALNUT),
        x=436,
        y=198,
        z=780,
    )
    mirror_glass = s3d.at(
        s3d.material(s3d.box("mirror_glass_panel", 824, 12, 1032), *MIRROR_GLASS),
        x=0,
        y=190,
        z=800,
    )
    parts.extend([mirror_back, frame_top, frame_l, frame_r, mirror_glass])

    with s3d.facets(8):
        for side, sx in (("left", -404), ("right", 404)):
            sconce = s3d.at(
                s3d.material(s3d.cylinder(f"sconce_light_{side}", 48, 420), *SCONCE),
                x=sx,
                y=164,
                z=1160,
            )
            parts.append(sconce)

    # Projecting walnut styling counter box at z=660..800
    counter_top = s3d.at(
        s3d.material(s3d.box("styling_counter_top", 920, 424, 32), *WALNUT),
        x=0,
        y=-4,
        z=768,
    )
    counter_bot = s3d.at(
        s3d.material(s3d.box("styling_counter_bot", 920, 424, 24), *WALNUT),
        x=0,
        y=-4,
        z=660,
    )
    counter_l = s3d.at(
        s3d.material(s3d.box("styling_counter_left", 48, 424, 84), *WALNUT),
        x=-436,
        y=-4,
        z=684,
    )
    counter_r = s3d.at(
        s3d.material(s3d.box("styling_counter_right", 48, 424, 84), *WALNUT),
        x=436,
        y=-4,
        z=684,
    )
    counter_back = s3d.at(
        s3d.material(s3d.box("styling_counter_back", 824, 24, 84), *WALNUT),
        x=0,
        y=208,
        z=684,
    )
    parts.extend([counter_top, counter_bot, counter_l, counter_r, counter_back])

    with s3d.facets(8):
        holster = s3d.at(
            s3d.material(s3d.tube("dryer_holster_ring", 84, 62, 20), *CHROME),
            x=-330,
            y=-100,
            z=786,
        )
        barbicide_jar = s3d.at(
            s3d.material(s3d.cylinder("barbicide_comb_jar", 74, 180), *BARBICIDE),
            x=320,
            y=-40,
            z=800,
        )
        jar_lid = s3d.at(
            s3d.material(s3d.cylinder("barbicide_jar_lid", 78, 16), *CHROME),
            x=320,
            y=-40,
            z=980,
        )
        parts.extend([holster, barbicide_jar, jar_lid])

    # Sliding clipper/scissor drawer
    drawer_box = s3d.at(
        s3d.material(s3d.box("tool_drawer_box", 816, 400, 80), *WALNUT),
        x=0,
        y=-12,
        z=686,
    )
    drawer_pull = s3d.at(
        s3d.material(s3d.box("drawer_chrome_pull", 160, 18, 20), *CHROME),
        x=0,
        y=-214,
        z=716,
    )
    drawer_group = s3d.group("tool_drawer_group", drawer_box, drawer_pull)
    drawer_joint = s3d.joint(
        "tool_drawer_slide",
        drawer_group,
        on=s3d.bbox(counter_back, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 260),
    )

    return s3d.assembly("salon_mirror_station", *parts, drawer_joint)
