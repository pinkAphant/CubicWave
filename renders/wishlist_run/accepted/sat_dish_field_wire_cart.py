"""Two-wheel military field-wire spool handcart with copper twin-lead comms wire."""
import sand3d as s3d

FRAME = ("painted_metal", "#4C583E")
RUBBER = ("rubber", "#222426")
STEEL = ("steel", "#585C62")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    with s3d.facets(16):
        for side, sx in [("left", -1), ("right", 1)]:
            wheel = s3d.at(s3d.material(s3d.cylinder(f"spool_wheel_{side}", 240, 48), *RUBBER), x=sx * 366, z=120, ry=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{side}", 90, 60), *STEEL), x=sx * 360, z=120, ry=90)
            parts.extend([wheel, hub])

        # Axle and tubular frame rails
        axle = s3d.at(s3d.material(s3d.cylinder("spool_axle", 36, 780), *STEEL), x=-390, z=120, ry=90)
        parts.append(axle)

        for side, sx in [("left", -1), ("right", 1)]:
            rail = s3d.at(s3d.material(s3d.box(f"frame_rail_{side}", 32, 520, 32), *FRAME), x=sx * 220, z=130)
            strut = s3d.at(s3d.material(s3d.box(f"handle_strut_{side}", 32, 32, 798), *FRAME), x=sx * 220, y=240, z=162)
            parts.extend([rail, strut])

        cross = s3d.at(s3d.material(s3d.box("frame_crossbar", 472, 32, 32), *FRAME), z=130)
        handle = s3d.at(s3d.material(s3d.box("push_handle", 472, 32, 32), *FRAME), y=240, z=928)
        parts.extend([cross, handle])

        # Large steel spool drum wound with copper twin-lead comms wire
        with s3d.facets(12):
            flange_l = s3d.at(s3d.material(s3d.cylinder("spool_flange_l", 420, 24), *STEEL), x=-180, z=420, ry=90)
            flange_r = s3d.at(s3d.material(s3d.cylinder("spool_flange_r", 420, 24), *STEEL), x=156, z=420, ry=90)
            wire_core = s3d.at(s3d.material(s3d.cylinder("copper_wire_drum", 340, 312), *COPPER), x=-156, z=420, ry=90)
            parts.extend([flange_l, flange_r, wire_core])

    return s3d.assembly("sat_dish_field_wire_cart", *parts)
