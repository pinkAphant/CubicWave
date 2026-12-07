"""mailbox_usps_blue_collection — classic dark-blue sidewalk postal collection drop box (580x620x1280 mm).

Four flared `steel` (#6A7076) corner legs with feet (z=0..304) carry a hollow heavy blue
`painted_metal` (#1F3C88) box body (540x540, z=280..1020) crowned by a vaulted half-cylinder
rain hood (z=1012..~1274) with a rear parapet reaching z=1280. The front hood houses a REAL
recessed pull-down mail drop chute with handle (s3d.joint('chute_hinge', axis='X',
range=(0, 55))); the back face has a REAL hinged carrier pickup door
(s3d.joint('rear_door_hinge', axis='Z', range=(0, 105))) with a `brass` (#C89B4A) lock cylinder.
"""
import sand3d as s3d

B = 540
BODY_Z0, BODY_Z1 = 280, 1020

BLUE = ("painted_metal", "#1F3C88")
STEEL = ("steel", "#6A7076")
BRASS = ("brass", "#C89B4A")


def build():
    legs = []
    for tag, sx, sy in (("fl", -1, -1), ("fr", 1, -1), ("bl", -1, 1), ("br", 1, 1)):
        leg = s3d.at(s3d.box(f"dropbox_leg_{tag}", 70, 70, BODY_Z0), x=sx * 230, y=sy * 230, z=24)
        foot = s3d.at(s3d.box(f"dropbox_foot_{tag}", 120, 120, 24), x=sx * 230, y=sy * 230, z=0)
        legs.append(s3d.material(s3d.join(leg, foot), *STEEL))

    body = s3d.at(s3d.box("dropbox_body", B, B, BODY_Z1 - BODY_Z0), z=BODY_Z0)
    body = s3d.cut(body, s3d.at(s3d.box("dropbox_body_well", B - 40, B - 40, 660), z=BODY_Z0 + 20))
    body = s3d.material(body, *BLUE)

    # vaulted half-cylinder rain hood (axis along Y), 20 mm shell, embedded 8 mm into the body top
    with s3d.facets(16):
        vault = s3d.tube("dropbox_hood_vault", 520, 480, B - 8)
        vault = s3d.at(vault, rx=90, y=(B - 8) / 2, z=BODY_Z1 - 256)
    vault = s3d.cut(vault, s3d.at(s3d.box("hood_lower_cut", B + 40, B + 40, 268), z=BODY_Z1 - 276))
    hood = s3d.material(vault, *BLUE)
    hood_back = s3d.material(s3d.at(s3d.box("dropbox_hood_back", B, 20, 264), y=255, z=1016), *BLUE)
    hood_front = s3d.material(s3d.at(s3d.box("dropbox_hood_front", B, 20, 204), y=-255, z=1016), *BLUE)

    # pull-down mail chute on the front hood face
    rail = s3d.material(s3d.at(s3d.box("chute_hinge_rail", 380, 24, 24), y=-262, z=1192), *BLUE)
    chute_panel = s3d.at(s3d.box("chute_panel", 360, 14, 168), y=-256, z=1024)
    chute_handle = s3d.at(s3d.box("chute_pull_handle", 200, 50, 24), y=-283, z=1048)
    chute = s3d.group("mail_drop_chute",
                      s3d.material(chute_panel, *BLUE),
                      s3d.material(chute_handle, *STEEL))
    s3d.joint("chute_hinge", chute, on=s3d.bbox(rail, "-Y-Z"),
              kind="revolute", axis="X", range=(0, 55))

    # rear carrier pickup door, hinged along its left edge (axis Z)
    jamb = s3d.material(s3d.at(s3d.box("rear_door_jamb", 30, 40, 620), x=-245, y=255, z=320), *BLUE)
    rear_panel = s3d.at(s3d.box("rear_door_panel", 460, 20, 620), y=280, z=320)
    lock = s3d.at(s3d.cylinder("rear_door_lock_cylinder", 34, 36), x=170, y=310, z=620, rx=90)
    rear_door = s3d.group("rear_pickup_door",
                          s3d.material(rear_panel, *BLUE),
                          s3d.material(lock, *BRASS))
    s3d.joint("rear_door_hinge", rear_door, on=s3d.bbox(jamb, "+X+Y-Z"),
              kind="revolute", axis="Z", range=(0, 105))

    return s3d.assembly("mailbox_usps_blue_collection",
                        *legs, body, hood, hood_back, hood_front,
                        rail, chute, jamb, rear_door)
