"""Upright steel appliance hand-truck dolly seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5888")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Two pneumatic wheels (d=220, z=0..220)
    with s3d.facets(10):
        for side, wx in [("left", -230), ("right", 230)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"pneumatic_wheel_{side}", 220, 50), *RUBBER),
                x=wx - 25,
                y=120,
                z=110,
                ry=90,
            )
            parts.append(wheel)

    # Bottom steel toe-plate lip (z=180..200)
    toe_plate = s3d.at(
        s3d.material(s3d.box("toe_plate", 460, 480, 20), *STEEL),
        x=0,
        y=0,
        z=180,
    )
    parts.append(toe_plate)

    # Vertical ladder frame rails (x=±200, y=+200, z=200..1260)
    for side, rx in [("left", -200), ("right", 200)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"frame_rail_{side}", 30, 30, 1060), *BLUE),
            x=rx,
            y=200,
            z=200,
        )
        parts.append(rail)

    # P-loop handle crossbar at top (z=1260..1280)
    crossbar = s3d.at(
        s3d.material(s3d.box("p_loop_crossbar", 430, 30, 20), *BLUE),
        x=0,
        y=200,
        z=1260,
    )
    parts.append(crossbar)

    # Mid crossbar for ladder frame stability
    mid_bar = s3d.at(
        s3d.material(s3d.box("mid_crossbar", 400, 24, 24), *BLUE),
        x=0,
        y=200,
        z=720,
    )
    parts.append(mid_bar)

    return s3d.assembly("cart_appliance_hand_truck", *parts)
