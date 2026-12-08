"""Heavy steel combination gun safe with brass 3-spoke vault handle."""
import sand3d as s3d

STEEL = ("painted_metal", "#2E3238")
BRASS = ("brass", "#C49A42")
DARK = ("steel", "#1E2024")


def build():
    parts = []
    # Thick-walled steel cabinet (680 x 560 x 1520)
    bot = s3d.at(s3d.material(s3d.box("safe_bottom", 680, 560, 48), *STEEL), z=0)
    top = s3d.at(s3d.material(s3d.box("safe_top", 680, 560, 48), *STEEL), z=1472)
    back = s3d.at(s3d.material(s3d.box("safe_back", 680, 48, 1424), *STEEL), y=256, z=48)
    left = s3d.at(s3d.material(s3d.box("safe_left", 48, 512, 1424), *STEEL), x=-316, y=-24, z=48)
    right = s3d.at(s3d.material(s3d.box("safe_right", 48, 512, 1424), *STEEL), x=316, y=-24, z=48)
    shelf = s3d.at(s3d.material(s3d.box("safe_shelf", 584, 480, 24), *DARK), y=10, z=760)
    parts.extend([bot, top, back, left, right, shelf])

    # Hinged front door with brass 3-spoke vault handle and combination dial
    door_panel = s3d.at(s3d.material(s3d.box("safe_door_panel", 580, 44, 1420), *STEEL), y=-256, z=50)
    with s3d.facets(14):
        dial = s3d.at(s3d.material(s3d.cylinder("combo_dial", 110, 36), *BRASS), x=0, y=-278, z=980, rx=90)
        hub = s3d.at(s3d.material(s3d.cylinder("vault_hub", 96, 48), *BRASS), x=0, y=-278, z=560, rx=90)
        spoke_1 = s3d.at(s3d.material(s3d.box("vault_spoke_1", 240, 24, 28), *BRASS), x=0, y=-310, z=546)
        spoke_2 = s3d.at(s3d.material(s3d.box("vault_spoke_2", 28, 24, 240), *BRASS), x=0, y=-310, z=440)
        spoke_3 = s3d.at(s3d.material(s3d.box("vault_spoke_3", 170, 24, 28), *BRASS), x=85, y=-310, z=620, ry=-35)
    door_grp = s3d.group("safe_door_group", door_panel, dial, hub, spoke_1, spoke_2, spoke_3)
    s3d.joint("safe_door_hinge", door_grp, on=s3d.bbox(left, "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 100))
    parts.append(door_grp)

    return s3d.assembly("wasteland_locked_gun_safe", *parts)
