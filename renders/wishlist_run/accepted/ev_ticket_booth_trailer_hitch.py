"""Towable carnival ticket trailer with A-frame tongue, dual wheels, and striped awning."""
import sand3d as s3d

BODY = ("painted_metal", "#2A9D8F")
TRIM = ("painted_metal", "#E9C46A")
STEEL = ("steel", "#454B52")
RUBBER = ("rubber", "#1E2022")
GLASS = ("glass", "#BEE3F8")
AWNING_A = ("painted_metal", "#E76F51")
AWNING_B = ("painted_metal", "#F4F6F8")


def build():
    parts = []
    # Dual rubber wheels at z=0
    with s3d.facets(12):
        for side, wx in [("left", -1120), ("right", 1120)]:
            wheel = s3d.at(s3d.material(s3d.cylinder(f"trailer_wheel_{side}", 320, 120), *RUBBER), x=wx, y=0, z=160, ry=90)
            parts.append(wheel)

    axle = s3d.at(s3d.material(s3d.box("trailer_axle", 2240, 60, 60), *STEEL), x=0, y=0, z=130)
    parts.append(axle)

    # Main trailer body (2200 x 1400 x 1400 at z=160..1560)
    body_raw = s3d.at(s3d.material(s3d.box("trailer_body", 2200, 1400, 1400), *BODY), x=0, y=0, z=160)
    win_cut = s3d.at(s3d.box("serve_cut", 1200, 1440, 620), x=0, y=0, z=860)
    body = s3d.cut(body_raw, win_cut)
    parts.append(body)

    # Drop-down serving counter
    counter = s3d.at(s3d.material(s3d.box("serving_counter", 1280, 360, 44), *TRIM), x=0, y=-820, z=840)
    parts.append(counter)

    # Striped awning over serving window
    for i in range(6):
        sx = -550 + i * 220
        stripe = s3d.at(s3d.material(s3d.box(f"awning_stripe_{i}", 210, 480, 36), *(AWNING_A if i % 2 == 0 else AWNING_B)), x=sx, y=-900, z=1500, rx=-14)
        parts.append(stripe)

    # Folding A-frame tongue + hitch coupler extending to y=-1650
    tongue_l = s3d.at(s3d.material(s3d.box("tongue_bar_l", 44, 960, 44), *STEEL), x=-260, y=-1120, z=220, rz=-16)
    tongue_r = s3d.at(s3d.material(s3d.box("tongue_bar_r", 44, 960, 44), *STEEL), x=260, y=-1120, z=220, rz=16)
    coupler = s3d.at(s3d.material(s3d.box("hitch_coupler", 120, 160, 110), *STEEL), x=0, y=-1570, z=180)
    parts.extend([tongue_l, tongue_r, coupler])

    return s3d.assembly("ev_ticket_booth_trailer_hitch", *parts)
