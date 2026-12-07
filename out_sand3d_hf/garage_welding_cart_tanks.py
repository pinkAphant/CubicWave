"""Wheeled shop welding cart with chained gas cylinders and cobalt MIG welder."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
RUBBER = ("rubber", "#1D1F22")
GREEN = ("painted_metal", "#236A3E")
MAROON = ("painted_metal", "#7A2428")
BRASS = ("brass", "#D6A84C")
COBALT = ("painted_metal", "#225EA8")


def build():
    parts = []
    with s3d.facets(12):
        wheel_l = s3d.at(s3d.material(s3d.cylinder("rear_wheel_l", 240, 56), *RUBBER), x=-380, y=340, z=120, ry=90)
        wheel_r = s3d.at(s3d.material(s3d.cylinder("rear_wheel_r", 240, 56), *RUBBER), x=324, y=340, z=120, ry=90)
        axle = s3d.at(s3d.material(s3d.cylinder("rear_wheel_axle", 36, 720), *STEEL), x=-360, y=340, z=104, ry=90)
        parts.extend([wheel_l, wheel_r, axle])

    with s3d.facets(8):
        caster_l = s3d.at(s3d.material(s3d.cylinder("front_caster_l", 80, 86), *STEEL), x=-240, y=-440, z=0)
        caster_r = s3d.at(s3d.material(s3d.cylinder("front_caster_r", 80, 86), *STEEL), x=240, y=-440, z=0)
        parts.extend([caster_l, caster_r])

    bed = s3d.at(s3d.material(s3d.box("cart_flatbed", 640, 960, 40), *STEEL), z=80)
    rear_cradle = s3d.at(s3d.material(s3d.box("tank_cradle_frame", 552, 40, 740), *STEEL), y=380, z=120)
    push_handle = s3d.at(s3d.material(s3d.box("cart_push_handle", 580, 32, 32), *STEEL), y=412, z=1060)
    handle_l = s3d.at(s3d.material(s3d.box("handle_upright_l", 32, 40, 240), *STEEL), x=-256, y=400, z=840)
    handle_r = s3d.at(s3d.material(s3d.box("handle_upright_r", 32, 40, 240), *STEEL), x=256, y=400, z=840)
    front_shelf = s3d.at(s3d.material(s3d.box("welder_shelf", 460, 440, 28), *STEEL), y=-200, z=320)
    shelf_post_l = s3d.at(s3d.material(s3d.box("shelf_post_l", 32, 32, 200), *STEEL), x=-200, y=-380, z=120)
    shelf_post_r = s3d.at(s3d.material(s3d.box("shelf_post_r", 32, 32, 200), *STEEL), x=200, y=-380, z=120)
    parts.extend([bed, rear_cradle, push_handle, handle_l, handle_r, front_shelf, shelf_post_l, shelf_post_r])

    with s3d.facets(12):
        o2_body = s3d.at(s3d.material(s3d.cylinder("oxygen_tank", 220, 1200), *GREEN), x=-140, y=240, z=120)
        o2_dome = s3d.at(s3d.material(s3d.dome("oxygen_dome", 220, 90), *GREEN), x=-140, y=240, z=1320)
        o2_reg = s3d.at(s3d.material(s3d.cylinder("oxygen_regulator", 48, 50), *BRASS), x=-140, y=240, z=1410)

        ac_body = s3d.at(s3d.material(s3d.cylinder("acetylene_tank", 200, 860), *MAROON), x=140, y=240, z=120)
        ac_dome = s3d.at(s3d.material(s3d.dome("acetylene_dome", 200, 80), *MAROON), x=140, y=240, z=980)
        ac_reg = s3d.at(s3d.material(s3d.cylinder("acetylene_regulator", 48, 50), *BRASS), x=140, y=240, z=1060)
        parts.extend([o2_body, o2_dome, o2_reg, ac_body, ac_dome, ac_reg])

    welder = s3d.at(s3d.material(s3d.box("mig_welder_unit", 340, 400, 340), *COBALT), y=-200, z=348)
    with s3d.facets(8):
        hose_coil = s3d.at(s3d.material(s3d.torus("torch_hose_coil", 160, 24), *RUBBER), x=-194, y=-200, z=520, ry=90)
        parts.extend([welder, hose_coil])

    return s3d.assembly("garage_welding_cart_tanks", *parts)
