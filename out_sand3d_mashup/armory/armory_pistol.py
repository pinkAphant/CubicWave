"""Stylized low-poly semi-auto pistol game prop with blowback slide."""
import sand3d as s3d

POLYMER = ("plastic", "#2A2E35")
SLIDE = ("brushed_steel", "#58626E")
STEEL = ("steel", "#3B424A")
CHROME = ("chrome", "#B8C2CC")
ACCENT = ("painted_metal", "#D97724")


def build():
    parts = []

    # Magazine baseplate seated squarely at z=0 (grip sits on top)
    mag_base = s3d.at(
        s3d.material(s3d.box("pistol_mag_base", 28, 44, 10), *POLYMER),
        y=46,
        z=0,
    )
    parts.append(mag_base)

    # Ergonomic angled grip block rising from mag base into lower frame (z=8..94)
    grip = s3d.at(
        s3d.material(s3d.box("pistol_grip", 28, 40, 88), *POLYMER),
        y=42,
        z=8,
        rx=-12,
    )
    grip_panel_l = s3d.at(
        s3d.material(s3d.box("pistol_grip_panel_l", 4, 32, 66), *STEEL),
        x=-14,
        y=41,
        z=18,
        rx=-12,
    )
    grip_panel_r = s3d.at(
        s3d.material(s3d.box("pistol_grip_panel_r", 4, 32, 66), *STEEL),
        x=14,
        y=41,
        z=18,
        rx=-12,
    )
    parts.extend([grip, grip_panel_l, grip_panel_r])

    # Lower receiver frame & dust cover (y=-104..+62, z=84..108)
    frame = s3d.at(
        s3d.material(s3d.box("pistol_frame", 28, 166, 24), *POLYMER),
        y=-21,
        z=84,
    )
    under_rail = s3d.at(
        s3d.material(s3d.box("pistol_under_rail", 22, 56, 8), *STEEL),
        y=-72,
        z=78,
    )
    parts.extend([frame, under_rail])

    # Trigger guard loop + stylized trigger blade
    guard_bottom = s3d.at(
        s3d.material(s3d.box("pistol_guard_bottom", 16, 46, 6), *POLYMER),
        y=-6,
        z=56,
    )
    guard_front = s3d.at(
        s3d.material(s3d.box("pistol_guard_front", 16, 8, 30), *POLYMER),
        y=-26,
        z=58,
        rx=-10,
    )
    trigger = s3d.at(
        s3d.material(s3d.box("pistol_trigger", 8, 10, 22), *ACCENT),
        y=0,
        z=64,
        rx=16,
    )
    parts.extend([guard_bottom, guard_front, trigger])

    # Top blowback slide with chamfered upper deck + sights on prismatic joint
    slide_main = s3d.at(
        s3d.material(s3d.box("pistol_slide_body", 30, 178, 28), *SLIDE),
        y=-25,
        z=106,
    )
    slide_top = s3d.at(
        s3d.material(s3d.box("pistol_slide_crown", 22, 176, 6), *SLIDE),
        y=-25,
        z=133,
    )
    eject_port = s3d.at(
        s3d.material(s3d.box("pistol_eject_port", 12, 34, 14), *CHROME),
        x=-10,
        y=-12,
        z=120,
    )
    rear_sight = s3d.at(
        s3d.material(s3d.box("pistol_rear_sight", 18, 10, 8), *STEEL),
        y=54,
        z=138,
    )
    front_sight = s3d.at(
        s3d.material(s3d.box("pistol_front_sight", 6, 10, 8), *ACCENT),
        y=-104,
        z=138,
    )
    slide_group = s3d.group(
        "pistol_slide_group",
        slide_main,
        slide_top,
        eject_port,
        rear_sight,
        front_sight,
    )
    parts.append(
        s3d.joint(
            "slide_blowback",
            slide_group,
            on=s3d.bbox(frame, "+Z"),
            kind="prismatic",
            axis="+Y",
            range=(0, 48),
        )
    )

    # Protruding stubby barrel muzzle crown (-Y forward)
    with s3d.facets(8):
        barrel = s3d.at(
            s3d.material(s3d.tube("pistol_barrel", 16, 10, 26), *CHROME),
            y=-102,
            z=120,
            rx=90,
        )
        parts.append(barrel)

    # Rear hammer spur
    hammer = s3d.at(
        s3d.material(s3d.box("pistol_hammer", 10, 14, 18), *STEEL),
        y=64,
        z=102,
        rx=-22,
    )
    parts.append(hammer)

    return s3d.assembly("armory_pistol", *parts)
