"""Heavy-duty warehouse floor pallet platform weigh scale with readout column."""
import sand3d as s3d

DARK_STEEL = ("steel", "#383E46")
YELLOW = ("painted_metal", "#E8B820")
BRUSHED = ("brushed_steel", "#B4BCC4")
RED_LED = ("light", "#FF3B30")


def build():
    platform = s3d.at(s3d.material(s3d.box("weigh_platform", 1160, 1160, 96), *DARK_STEEL), x=-180, z=10)
    ramp = s3d.at(s3d.material(s3d.wedge("access_ramp_lip", 120, 1148, 88), *YELLOW), x=-720, z=0)
    curb_f = s3d.at(s3d.material(s3d.box("yellow_curb_front", 1160, 40, 110), *YELLOW), x=-180, y=-600, z=0)
    curb_b = s3d.at(s3d.material(s3d.box("yellow_curb_back", 1160, 40, 110), *YELLOW), x=-180, y=600, z=0)

    conduit = s3d.at(s3d.material(s3d.box("scale_conduit_bridge", 320, 48, 24), *DARK_STEEL), x=540, z=16)
    col_base = s3d.at(s3d.material(s3d.box("readout_col_base", 160, 180, 28), *BRUSHED), x=700, z=0)
    col_post = s3d.at(s3d.material(s3d.box("readout_column", 72, 72, 1080), *BRUSHED), x=700, z=28)
    head = s3d.at(s3d.material(s3d.box("digital_weight_head", 140, 240, 172), *BRUSHED), x=700, z=1108)
    led_disp = s3d.at(s3d.material(s3d.box("red_led_display", 20, 180, 64), *RED_LED), x=636, z=1160)

    return s3d.assembly(
        "ind_floor_platform_scale",
        platform, ramp, curb_f, curb_b,
        conduit, col_base, col_post, head, led_disp,
    )
