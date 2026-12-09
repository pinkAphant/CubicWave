"""Sidewalk coin-operated newspaper honor box with hinged front door."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
GLASS = ("glass", "#D8EEF4")
DARK = ("painted_metal", "#22252A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Base plinth at z=0
    plinth = s3d.at(s3d.material(s3d.box("honor_box_plinth", 480, 420, 40), *DARK), z=0)
    parts.append(plinth)

    # Main red steel pedestal box (z=40..820)
    body_outer = s3d.at(s3d.material(s3d.box("honor_box_body", 480, 420, 780), *RED), z=40)
    body_cav = s3d.at(s3d.box("honor_box_cavity", 420, 380, 720), z=70)
    body = s3d.cut(body_outer, body_cav)
    parts.append(body)

    # Top coin-mech turret (z=820..960)
    turret = s3d.at(s3d.material(s3d.box("coin_mech_turret", 440, 380, 140), *RED), z=820)
    parts.append(turret)

    # Static glass headline window on front (-Y)
    win_glass = s3d.at(s3d.material(s3d.box("headline_window_glass", 360, 12, 420), *GLASS), x=0, y=-204, z=340)
    parts.append(win_glass)

    # Spring-loaded front door on hinge `news_door_hinge` (axis='X', range=(0, 85))
    door_panel = s3d.at(s3d.material(s3d.box("news_door_panel", 400, 16, 260), *RED), x=0, y=-208, z=70)
    door_handle = s3d.at(s3d.material(s3d.box("news_door_handle", 24, 16, 60), *CHROME), x=160, y=-212, z=180)
    door_grp = s3d.group("news_door_group", door_panel, door_handle)
    parts.append(s3d.joint("news_door_hinge", door_grp, on=s3d.bbox(body, "-Y-Z"), kind="revolute", axis="X", range=(0, 85)))

    return s3d.assembly("vending_newspaper_honor_box", *parts)
