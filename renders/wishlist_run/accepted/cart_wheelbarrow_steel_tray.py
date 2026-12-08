"""Contractor steel-tray wheelbarrow with twin oak handles and front wheel."""
import sand3d as s3d

STEEL = ("painted_metal", "#2E5888")
OAK = ("oak", "#A67848")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Single front pneumatic wheel seated at z=0
    with s3d.facets(10):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("front_wheel", 280, 80), *RUBBER),
            x=-40,
            y=-620,
            z=140,
            ry=90,
        )
        parts.append(wheel)

    # Front axle bracket connecting wheel to tray
    axle = s3d.at(s3d.material(s3d.box("front_axle_bracket", 120, 80, 180), *STEEL), y=-580, z=120)
    parts.append(axle)

    # Twin oak handles + rear legs (y = -720 .. +740)
    for side, sx in [("left", -240), ("right", 240)]:
        handle = s3d.at(
            s3d.material(s3d.box(f"oak_handle_{side}", 44, 1460, 44), *OAK),
            x=sx,
            y=10,
            z=420,
            rx=4,
        )
        leg = s3d.at(
            s3d.material(s3d.box(f"rear_leg_{side}", 44, 44, 420), *OAK),
            x=sx,
            y=560,
            z=0,
        )
        parts.extend([handle, leg])

    # Tapered deep steel pan (640 mm wide)
    pan_outer = s3d.at(s3d.material(s3d.box("steel_pan_outer", 640, 760, 320), *STEEL), y=40, z=220)
    pan_cut = s3d.at(s3d.box("steel_pan_cut", 580, 700, 300), y=40, z=260)
    pan = s3d.cut(pan_outer, pan_cut)
    parts.append(pan)

    return s3d.assembly("cart_wheelbarrow_steel_tray", *parts)
