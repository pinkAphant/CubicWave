"""Miniature tin Valentine card mailbox with hinged front door and heart flag."""
import sand3d as s3d

PINK = ("painted_metal", "#F472B6")
RED = ("plastic", "#DC2626")
CREAM = ("plastic", "#FDF6EC")
DARK = ("painted_metal", "#33383F")

W, D, H = 240, 160, 210


def build():
    parts = []
    # Hollowed tin mailbox body (240 x 140 x 190 at y=+10, z=0..190)
    outer = s3d.at(s3d.material(s3d.box("mailbox_body", 240, 140, 190), *PINK), y=10, z=0)
    cavity = s3d.at(s3d.box("mailbox_cavity", 216, 116, 166), y=10, z=12)
    body = s3d.cut(outer, cavity)
    parts.append(body)

    # Stuffed cream envelopes inside mailbox
    for idx, (ex, ey, ez, rz) in enumerate([
        (-40, -10, 12, 12),
        (30, 20, 12, -18),
        (-10, 10, 34, 24),
    ]):
        env = s3d.at(s3d.material(s3d.box(f"envelope_{idx}", 96, 12, 64), *CREAM), x=ex, y=ey, z=ez, rz=rz)
        parts.append(env)

    # Hinged front door flap (216 x 12 x 166 at y=-66, z=12)
    door_panel = s3d.at(s3d.material(s3d.box("mailbox_door_panel", 216, 12, 166), *PINK), y=-66, z=12)
    door_slot = s3d.at(s3d.material(s3d.box("mailbox_door_slot", 140, 14, 18), *DARK), y=-66, z=136)
    door_grp = s3d.group("mailbox_door_group", door_panel, door_slot)
    parts.append(s3d.joint("flap_hinge", door_grp, on=s3d.bbox(body, "-Y-Z"), kind="revolute", axis="X", range=(0, 95)))

    # Raised red heart flag on top (z=190..210)
    flag_post = s3d.at(s3d.material(s3d.box("heart_flag_post", 16, 16, 20), *DARK), y=10, z=190)
    heart_l = s3d.at(s3d.material(s3d.box("heart_flag_left", 28, 16, 28), *RED), x=-14, y=10, z=182)
    heart_r = s3d.at(s3d.material(s3d.box("heart_flag_right", 28, 16, 28), *RED), x=14, y=10, z=182)
    parts.extend([flag_post, heart_l, heart_r])

    return s3d.assembly("val_envelope_clutch_mailbox", *parts)
