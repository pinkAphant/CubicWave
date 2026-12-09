"""sd_card_birdcage_wooden_mailbox_love — 260x440x340 mm wedding love-letter mailbox.

Pine arched-top mailbox (s3d.facets(8)) with a red flag, a hinged front door
(s3d.joint('mail_door_hinge', ...)) and pink fabric envelopes inside.
"""
import sand3d as s3d

PINE = ("pine", "#EAE4DC")
RED = ("painted_metal", "#C82238")
FABRIC = ("fabric", "#F4C8D4")

W, D, H = 260, 440, 340


def build():
    parts = []
    with s3d.facets(8):
        # arched-top mailbox body, open front (-Y)
        body = s3d.extrude("mailbox_body", s3d.polygon(8, 260), 400)
        body = s3d.at(body, rx=90, y=220, z=210)
        body = s3d.cut(body, s3d.at(s3d.box("front_cavity", 220, 200, 200), y=-120, z=110))
        parts.append(s3d.material(body, *PINE))

        # red flag on a side arm
        arm = s3d.at(s3d.box("flag_arm", 12, 12, 60), x=124, y=60, z=250)
        flag = s3d.at(s3d.box("red_flag", 10, 60, 40), x=125, y=60, z=290)
        parts.append(s3d.material(arm, *RED))
        parts.append(s3d.material(flag, *RED))

        # hinged front door with a heart cutout
        door = s3d.at(s3d.box("mail_door", 224, 16, 204), y=-204, z=108)
        heart = s3d.at(s3d.extrude("heart_cut", s3d.polygon(8, 60), 40), rx=90, y=-184, z=180)
        door = s3d.cut(door, heart)
        door = s3d.material(door, *PINE)
        s3d.joint("mail_door_hinge", door, on=s3d.bbox(body, "-X-Y-Z"),
                  kind="revolute", axis="Z", range=(0, 100))
        parts.append(door)

        # pink fabric envelopes inside
        for i, (ex, ey, ez) in enumerate(((-40, 20, 112), (30, 60, 112), (-10, 0, 140))):
            env = s3d.at(s3d.box(f"envelope_{i}", 110, 16, 70), x=ex, y=ey, z=ez)
            parts.append(s3d.material(env, *FABRIC))
    return s3d.assembly("sd_card_birdcage_wooden_mailbox_love", *parts)
