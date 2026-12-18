"""Road-cased touring haze machine with recessed fan louver, DMX panel, and butterfly clasps."""
import sand3d as s3d

CASE = ("painted_metal", "#1E2024")
TRIM = ("painted_metal", "#383E46")
FAN_DARK = ("painted_metal", "#121418")
DMX_SCREEN = ("light", "#38E8FF")
CLASP = ("brushed_steel", "#B8C0C8")
RUBBER = ("rubber", "#1C1E22")


def build():
    parts = []
    # Four rubber corner feet at z=0..24
    for i, (fx, fy) in enumerate(((-270, -240), (270, -240), (-270, 240), (270, 240))):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{i}", 48, 48, 24), *RUBBER), x=fx, y=fy, z=0))

    # Main flight case body (600 x 540 x 576 at z=24..600)
    body = s3d.at(s3d.material(s3d.box("flight_case_body", 600, 540, 576), *CASE), z=24)
    parts.append(body)

    # Top lid lip (z=600..624)
    lid = s3d.at(s3d.material(s3d.box("flight_case_lid", 612, 552, 24), *TRIM), z=600)
    parts.append(lid)

    # Recessed front fan louver + DMX control panel on -Y face
    fan_ring = s3d.at(s3d.material(s3d.box("fan_louver_ring", 220, 20, 220), *FAN_DARK), x=-130, y=-276, z=190)
    dmx_panel = s3d.at(s3d.material(s3d.box("dmx_control_panel", 180, 20, 140), *TRIM), x=150, y=-276, z=230)
    dmx_screen = s3d.at(s3d.material(s3d.box("dmx_led_screen", 120, 12, 44), *DMX_SCREEN), x=150, y=-284, z=300)
    parts.extend([fan_ring, dmx_panel, dmx_screen])

    # Two latching butterfly clasps on +Y face
    for i, cx in enumerate((-180, 180)):
        clasp = s3d.at(s3d.material(s3d.box(f"butterfly_clasp_{i}", 44, 16, 64), *CLASP), x=cx, y=278, z=540)
        parts.append(clasp)

    return s3d.assembly("ev_confetti_fog_haze_flight_case", *parts)
