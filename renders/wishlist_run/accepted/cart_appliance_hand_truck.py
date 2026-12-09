"""Upright steel appliance hand-truck dolly with P-loop handle and toe plate."""
import sand3d as s3d

PAINTED = ("painted_metal", "#2E5888")
STEEL = ("steel", "#383C42")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Two pneumatic rubber wheels at z=0..240 (ry=90 centers Z at 0)
    with s3d.facets(10):
        for side, wx in [("left", -240), ("right", 240)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"pneumatic_wheel_{side}", 240, 40), *RUBBER),
                x=wx - 20,
                z=120,
                ry=90,
            )
            parts.append(wheel)

    # Bottom steel toe-plate lip (z=20..40)
    toe_plate = s3d.at(s3d.material(s3d.box("toe_plate", 440, 480, 20), *STEEL), x=0, y=-240, z=20)
    parts.append(toe_plate)

    # Two vertical ladder frame rails (z=40..1280)
    for side, rx in [("left", -190), ("right", 190)]:
        rail = s3d.at(s3d.material(s3d.box(f"frame_rail_{side}", 32, 32, 1240), *PAINTED), x=rx, y=0, z=40)
        parts.append(rail)

    # Lower cross brace + upper P-loop handle crossbar (z=1248..1280)
    cross_low = s3d.at(s3d.material(s3d.box("cross_brace_low", 380, 28, 28), *PAINTED), x=0, y=0, z=220)
    cross_high = s3d.at(s3d.material(s3d.box("cross_brace_high", 380, 28, 32), *PAINTED), x=0, y=0, z=1248)
    parts.extend([cross_low, cross_high])

    return s3d.assembly("cart_appliance_hand_truck", *parts)
