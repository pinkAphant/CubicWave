"""Clean 24-inch flat LCD desktop monitor with articulated tilt hinge."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8BEC4")
BLACK = ("plastic", "#23262B")
GLASS = ("glass", "#1C242E")
LED = ("light", "#4ADE80")


def build():
    foot = s3d.at(
        s3d.material(s3d.box("monitor_steel_foot", 240, 190, 14), *STEEL),
        z=0,
    )
    neck = s3d.at(
        s3d.material(s3d.box("monitor_neck_column", 54, 34, 240), *STEEL),
        x=0,
        y=48,
        z=14,
        rx=6,
    )

    panel = s3d.at(
        s3d.material(s3d.box("lcd_panel_body", 560, 28, 330), *BLACK),
        x=0,
        y=16,
        z=80,
    )
    screen = s3d.at(
        s3d.material(s3d.box("lcd_glass_screen", 536, 10, 306), *GLASS),
        x=0,
        y=3,
        z=94,
    )
    status_led = s3d.at(
        s3d.material(s3d.box("status_led", 10, 10, 10), *LED),
        x=240,
        y=3,
        z=82,
    )
    panel_group = s3d.group("lcd_panel_group", panel, screen, status_led)

    tilt_joint = s3d.joint(
        "tilt_hinge",
        panel_group,
        on=s3d.bbox(neck, "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(-10, 22),
    )

    return s3d.assembly("tech_monitor_flat_24", foot, neck, tilt_joint)
