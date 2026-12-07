"""34-inch faceted curved ultrawide studio monitor."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#C8CDD3")
BLACK = ("plastic", "#212429")
GLASS = ("glass", "#1A222C")


def build():
    # Aluminium V-shaped desk feet + central hub
    foot_hub = s3d.at(
        s3d.material(s3d.box("v_foot_hub", 104, 64, 18), *ALUMINIUM),
        x=0,
        y=60,
        z=8,
    )
    foot_l = s3d.at(
        s3d.material(s3d.box("v_foot_left", 28, 236, 14), *ALUMINIUM),
        x=-72,
        y=-10,
        z=0,
        rz=-30,
    )
    foot_r = s3d.at(
        s3d.material(s3d.box("v_foot_right", 28, 236, 14), *ALUMINIUM),
        x=72,
        y=-10,
        z=0,
        rz=30,
    )
    spine = s3d.at(
        s3d.material(s3d.box("monitor_spine_column", 62, 36, 270), *ALUMINIUM),
        x=0,
        y=60,
        z=14,
    )

    # 3-segment gently curved ultrawide panel as one seamless poly extrude
    panel_pts = [
        (-405, -10),
        (-200, 18),
        (200, 18),
        (405, -10),
        (405, 18),
        (200, 46),
        (-200, 46),
        (-405, 18),
    ]
    glass_pts = [
        (-394, -18),
        (-196, 10),
        (196, 10),
        (394, -18),
        (394, -6),
        (196, 22),
        (-196, 22),
        (-394, -6),
    ]
    curved_panel = s3d.at(
        s3d.material(s3d.extrude("panel_curved", s3d.poly(panel_pts), 360), *BLACK),
        z=90,
    )
    curved_glass = s3d.at(
        s3d.material(s3d.extrude("glass_curved", s3d.poly(glass_pts), 340), *GLASS),
        z=100,
    )

    panel_group = s3d.group(
        "ultrawide_panel_group",
        curved_panel,
        curved_glass,
    )
    tilt_joint = s3d.joint(
        "tilt_hinge",
        panel_group,
        on=s3d.bbox(spine, "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(-8, 18),
    )

    return s3d.assembly("tech_monitor_ultrawide", foot_hub, foot_l, foot_r, spine, tilt_joint)
