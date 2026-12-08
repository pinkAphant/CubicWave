"""Orange-and-white rental moving box trailer with tandem axles and hinged rear door."""
import sand3d as s3d

CREAM = ("painted_metal", "#eae6dc")
ORANGE = ("painted_metal", "#d86224")
RUBBER = ("rubber", "#1e2024")
STEEL = ("steel", "#3a3f45")

W, L, H = 1980, 4240, 2140


def build():
    parts = []
    # Chassis frame at z=220..320
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1760, 3960, 100), *STEEL), z=220)
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 80, 420, 80), *STEEL), x=0, y=-2020, z=240)
    parts.extend([chassis, tongue])

    # Tandem rubber wheels (d=620, centers at z=310)
    with s3d.facets(10):
        for side in (-1, 1):
            for wy in (-420, 420):
                wh = s3d.at(
                    s3d.material(s3d.cylinder("trailer_wheel", 620, 140), *RUBBER),
                    x=side * 880, y=wy, z=310, ry=90,
                )
                parts.append(wh)

        # Rounded-edge cream box body (z=320..2140)
        body_outer = s3d.at(s3d.material(s3d.box("trailer_body", W, L, H - 320), *CREAM), z=320)
        body_outer = s3d.chamfer(body_outer, 48)
        body_cav = s3d.at(s3d.box("trailer_cavity", W - 80, L - 80, H - 400), z=360)
        body = s3d.cut(body_outer, body_cav)
        parts.append(body)

        # Orange lower stripe band
        stripe = s3d.at(s3d.material(s3d.box("orange_stripe", W + 16, L + 16, 260), *ORANGE), z=420)
        stripe_cav = s3d.at(s3d.box("stripe_cav", W - 40, L - 40, 300), z=400)
        parts.append(s3d.cut(stripe, stripe_cav))

    # Hinged rear door on -Y end
    door_panel = s3d.at(s3d.material(s3d.box("rear_door_panel", W - 100, 40, H - 400), *ORANGE), y=-2080, z=360)
    door_group = s3d.group("rear_door_group", door_panel)
    s3d.joint("rear_door_hinge", door_group, on=s3d.bbox(body, "-X-Y-Z"), axis="Z", range=(0, 110))
    parts.append(door_group)

    return s3d.assembly("trailer_uhaul_moving_box", *parts)
