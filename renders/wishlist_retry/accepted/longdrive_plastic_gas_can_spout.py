"""240x340x410 mm 5-gallon red plastic gasoline can seated at z=0: stepped tank with
top carry handle, rear vent cap, and a yellow flexible pour nozzle."""
import sand3d as s3d

RED = ("plastic", "#c82824")
YELLOW = ("plastic", "#e4b424")


def build():
    with s3d.facets(10):
        lower = s3d.material(s3d.chamfer(s3d.box("tank_lower", 240, 220, 200), 12), *RED)
        upper = s3d.material(s3d.chamfer(s3d.box("tank_upper", 220, 200, 120), 12), *RED)
        handle = s3d.material(s3d.box("handle_grip", 200, 34, 26), *RED)
        post_l = s3d.material(s3d.box("handle_post_left", 30, 34, 64), *RED)
        post_r = s3d.material(s3d.box("handle_post_right", 30, 34, 64), *RED)
        vent = s3d.material(s3d.cylinder("vent_cap", 40, 24), *RED)
        neck = s3d.material(s3d.cylinder("spout_neck", 44, 40), *YELLOW)
        spout = s3d.material(s3d.cone("spout_cone", 40, 110, d2=24), *YELLOW)
        tip = s3d.material(s3d.cylinder("spout_tip", 24, 30), *YELLOW)
    parts = [lower, upper, handle, post_l, post_r, vent, neck, spout, tip]
    s3d.at(lower, z=0)
    s3d.at(upper, z=200)
    s3d.at(handle, z=384)
    s3d.at(post_l, x=-85, z=320)
    s3d.at(post_r, x=85, z=320)
    s3d.at(vent, x=70, y=118, z=260, rx=90)
    s3d.at(neck, x=-60, y=-40, z=320)
    s3d.at(spout, x=-60, y=-40, z=360)
    s3d.at(tip, x=-60, y=-40, z=470)
    return s3d.assembly("longdrive_plastic_gas_can_spout", *parts)
