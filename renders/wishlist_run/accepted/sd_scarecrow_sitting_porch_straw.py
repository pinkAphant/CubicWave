"""Seated porch scarecrow on a straw bale with dangling legs and smiling head."""
import sand3d as s3d

PINE = ("pine", "#C9A24E")
FLANNEL = ("fabric", "#C45B28")
DENIM = ("fabric", "#3B5070")
BURLAP = ("fabric", "#C2A67D")
STRAW = ("pine", "#E0B94E")
EYE = ("glossy_plastic", "#22252A")

W, D, H = 620, 580, 960


def build():
    parts = []
    # Rectangular pine straw bale seat at z=0 (620 x 420 x 320)
    bale = s3d.at(s3d.material(s3d.box("pine_straw_bale_seat", 620, 420, 320), *PINE), y=60, z=0)
    parts.append(bale)

    # Dangling denim legs resting forward on floor
    for side, sx in [("left", -95), ("right", 95)]:
        leg = s3d.at(s3d.material(s3d.box(f"denim_leg_{side}", 110, 260, 110), *DENIM), x=sx, y=-120, z=0)
        parts.append(leg)

    # Floppy flannel shirt torso seated on bale
    torso = s3d.at(s3d.material(s3d.box("flannel_shirt_torso", 320, 220, 340), *FLANNEL), y=40, z=320)
    parts.append(torso)

    # Arms resting outward on bale top
    for side, sx in [("left", -210), ("right", 210)]:
        arm = s3d.at(s3d.material(s3d.box(f"flannel_arm_{side}", 100, 100, 240), *FLANNEL), x=sx, y=40, z=320)
        parts.append(arm)

    # Smiling burlap head at z=660..860
    head = s3d.at(s3d.material(s3d.box("burlap_head", 200, 180, 200), *BURLAP), y=40, z=660)
    parts.append(head)

    # Eyes & stitched smile on front (-Y)
    for side, sx in [("left", -44), ("right", 44)]:
        eye = s3d.at(s3d.material(s3d.box(f"scarecrow_eye_{side}", 24, 16, 24), *EYE), x=sx, y=-54, z=750)
        parts.append(eye)
    smile = s3d.at(s3d.material(s3d.box("stitched_smile", 76, 16, 16), *EYE), y=-54, z=700)
    parts.append(smile)

    # Straw hat crown + brim reaching z=960
    hat_brim = s3d.at(s3d.material(s3d.box("straw_hat_brim", 340, 300, 24), *STRAW), y=40, z=856)
    hat_crown = s3d.at(s3d.material(s3d.box("straw_hat_crown", 210, 200, 80), *STRAW), y=40, z=880)
    parts.extend([hat_brim, hat_crown])

    return s3d.assembly("sd_scarecrow_sitting_porch_straw", *parts)
