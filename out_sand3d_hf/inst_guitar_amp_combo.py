"""Vintage tweed guitar vacuum-tube combo amplifier."""
import sand3d as s3d

TWEED = ("fabric", "#C8A972")
LEATHER = ("leather", "#3A271C")
OXBLOOD = ("fabric", "#6E2E2B")
BRASS = ("brass", "#D8A84E")
CHROME = ("chrome", "#D8DDE3")
RUBBER = ("rubber", "#23262A")
KNOB = ("plastic", "#2A2421")
RUBY = ("light", "#FF3B30")


def build():
    parts = []

    # 4 rubber feet at z=0..18
    for ix, fx in enumerate((-250, 250)):
        for iy, fy in enumerate((-90, 90)):
            foot = s3d.at(
                s3d.material(s3d.box(f"rubber_foot_{ix}_{iy}", 36, 36, 18), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            parts.append(foot)

    # Tweed cabinet body (inset 4mm inside leather corner guards so corners sit proud)
    cab_back = s3d.at(
        s3d.material(s3d.box("tweed_cabinet_body", 572, 224, 460), *TWEED),
        x=0,
        y=24,
        z=18,
    )
    frame_top = s3d.at(
        s3d.material(s3d.box("tweed_frame_top", 572, 24, 92), *TWEED),
        x=0,
        y=-100,
        z=386,
    )
    frame_bot = s3d.at(
        s3d.material(s3d.box("tweed_frame_bot", 572, 24, 34), *TWEED),
        x=0,
        y=-100,
        z=18,
    )
    frame_left = s3d.at(
        s3d.material(s3d.box("tweed_frame_left", 32, 24, 334), *TWEED),
        x=-270,
        y=-100,
        z=52,
    )
    frame_right = s3d.at(
        s3d.material(s3d.box("tweed_frame_right", 32, 24, 334), *TWEED),
        x=270,
        y=-100,
        z=52,
    )
    grille = s3d.at(
        s3d.material(s3d.box("oxblood_speaker_grille", 516, 14, 334), *OXBLOOD),
        x=0,
        y=-96,
        z=52,
    )
    logo_bar = s3d.at(
        s3d.material(s3d.box("brass_logo_bar", 96, 10, 20), *BRASS),
        x=0,
        y=-106,
        z=342,
    )
    parts.extend([cab_back, frame_top, frame_bot, frame_left, frame_right, grille, logo_bar])

    # Dark leather corner guards (proud by 4mm on X, Y, Z)
    for ix, cx in enumerate((-272, 272)):
        for iy, cy in enumerate((-100, 122)):
            guard = s3d.at(
                s3d.material(s3d.box(f"leather_corner_{ix}_{iy}", 36, 36, 36), *LEATHER),
                x=cx,
                y=cy,
                z=446,
            )
            parts.append(guard)

    # Top leather strap handle
    handle = s3d.at(
        s3d.material(s3d.box("top_strap_handle", 190, 26, 24), *LEATHER),
        x=0,
        y=10,
        z=476,
    )
    parts.append(handle)

    # Top/front chrome control panel with 6 knobs, toggle switch, ruby pilot light
    ctrl_panel = s3d.at(
        s3d.material(s3d.box("chrome_control_panel", 500, 16, 62), *CHROME),
        x=0,
        y=-116,
        z=404,
    )
    parts.append(ctrl_panel)

    with s3d.facets(8):
        for i in range(6):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"chicken_head_knob_{i}", 22, 16), *KNOB),
                x=-185 + i * 58,
                y=-124,
                z=435,
                rx=90,
            )
            parts.append(knob)

        pilot = s3d.at(
            s3d.material(s3d.cylinder("ruby_pilot_light", 18, 16), *RUBY),
            x=196,
            y=-124,
            z=435,
            rx=90,
        )
        parts.append(pilot)

    toggle = s3d.at(
        s3d.material(s3d.box("power_toggle_switch", 12, 18, 22), *CHROME),
        x=154,
        y=-124,
        z=424,
    )
    parts.append(toggle)

    return s3d.assembly("inst_guitar_amp_combo", *parts)
