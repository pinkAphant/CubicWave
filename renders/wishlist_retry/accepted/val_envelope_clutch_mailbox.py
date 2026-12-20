"""Metric 240x160x210 mm tin Valentine card mailbox with raised heart flag seated at z=0."""
import sand3d as s3d

PINK = ("painted_metal", "#F472B6")
RED = ("plastic", "#DC2626")
CREAM = ("plastic", "#FDF2F8")


def build():
    parts = []
    # Hollowed tin postbox body (240 x 140 x 180 at y=+10)
    outer = s3d.at(s3d.material(s3d.box("mailbox_body", 240, 140, 180), *PINK), y=10, z=0)
    inner = s3d.at(s3d.box("mailbox_cavity", 216, 116, 156), y=10, z=12)
    parts.append(s3d.cut(outer, inner))

    # Hinged front door with mail slot + heart flag
    door = s3d.at(s3d.material(s3d.box("mailbox_door", 220, 12, 156), *PINK), y=-64, z=12)
    slot = s3d.at(s3d.box("mail_slot_cut", 140, 20, 18), y=-64, z=120)
    door = s3d.cut(door, slot)
    flag_post = s3d.at(s3d.material(s3d.box("flag_post", 10, 10, 42), *RED), x=95, y=-64, z=140)
    heart = s3d.at(s3d.material(s3d.box("heart_flag", 36, 10, 28), *RED), x=102, y=-64, z=182)
    door_grp = s3d.group("flap_group", door, flag_post, heart)
    parts.append(s3d.joint("flap_hinge", door_grp, on=s3d.bbox(parts[0], "-Y-Z"), kind="revolute", axis="X", range=(0, 95)))

    # Stuffed cream envelopes inside
    with s3d.facets(8):
        for i, ex in enumerate((-55, 0, 55)):
            parts.append(s3d.at(s3d.material(s3d.box(f"envelope_{i}", 48, 12, 68), *CREAM), x=ex, y=10, z=12))

    return s3d.assembly("val_envelope_clutch_mailbox", *parts)
