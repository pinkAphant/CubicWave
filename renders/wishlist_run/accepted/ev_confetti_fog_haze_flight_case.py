"""Road-cased touring haze machine with recessed fan louver and DMX panel."""
import sand3d as s3d

CASE = ("painted_metal", "#1E2024")
TRIM = ("painted_metal", "#383E46")
STEEL = ("brushed_steel", "#B8C0C8")
LED = ("light", "#FF428C")


def build():
    parts = []
    # Four rubber feet at z=0..24
    for i, (fx, fy) in enumerate(((-260, -230), (260, -230), (-260, 230), (260, 230))):
        parts.append(s3d.at(s3d.material(s3d.box("rubber_foot_%d" % i, 48, 48, 24), *STEEL), x=fx, y=fy, z=0))

    # Main flight case body (620 x 560 x 520 at z=24..544)
    body = s3d.at(s3d.material(s3d.box("flight_case_body", 620, 560, 520), *CASE), z=24)
    # Recessed front fan louver cavity
    body = s3d.cut(body, s3d.at(s3d.box("fan_recess", 280, 40, 280), x=-120, y=-270, z=140))
    parts.append(body)

    # Top lid rim (z=544..640)
    parts.append(s3d.at(s3d.material(s3d.box("flight_case_lid", 628, 568, 96), *CASE), z=544))

    # Recessed fan grille bars inside front cavity
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box("fan_louver_%d" % i, 260, 16, 16), *TRIM), x=-120, y=-264, z=170 + i * 52))

    # DMX control panel on front right
    parts.append(s3d.at(s3d.material(s3d.box("dmx_panel", 160, 24, 180), *TRIM), x=180, y=-284, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("dmx_led", 48, 16, 24), *LED), x=180, y=-292, z=340))

    # Latching butterfly clasps on front
    for i, cx in enumerate((-220, 220)):
        parts.append(s3d.at(s3d.material(s3d.box("butterfly_clasp_%d" % i, 44, 20, 64), *STEEL), x=cx, y=-286, z=500))

    return s3d.assembly("ev_confetti_fog_haze_flight_case", *parts)
