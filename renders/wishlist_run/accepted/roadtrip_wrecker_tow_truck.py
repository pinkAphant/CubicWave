"""Heavy-duty sling wrecker tow truck with A-frame boom jib and amber lightbar."""
import sand3d as s3d

RED = ("painted_metal", "#C83428")
STEEL = ("steel", "#383C42")
AMBER = ("light", "#FFAA28")
TIRE = ("rubber", "#1E2024")
CHROME = ("chrome", "#D2D8DE")

W, L = 2240, 5920


def build():
    parts = []
    # 4 heavy rubber tires (2240 mm wide, facets(14))
    with s3d.facets(14):
        for sx in (-1, 1):
            for wy in (-1720, 1720):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{wy}", 820, 280), *TIRE), x=sx * 980, y=wy, z=410, ry=90))

    # Pickup cab chassis + bed (z=280..1080)
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 1960, L, 800), *RED), z=280))
    # Rear bed side walls & tailgate
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_l", 80, 2600, 480), *RED), x=-940, y=1560, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_r", 80, 2600, 480), *RED), x=940, y=1560, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("tailgate", 1960, 80, 480), *RED), y=2920, z=1080))
    # Front hood & windshield cab
    parts.append(s3d.at(s3d.material(s3d.box("hood", 1880, 1420, 260), *RED), y=-2180, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 1840, 1280, 560), *RED), y=-780, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1680, 60, 420), *CHROME), y=-1420, z=1180))

    # Roof amber lightbar (z=2380)
    parts.append(s3d.at(s3d.material(s3d.box("lightbar", 1480, 220, 180), *AMBER), y=-780, z=2200))

    # Rear steel A-frame boom jib + dual winch drums
    parts.append(s3d.at(s3d.material(s3d.box("boom_base", 1680, 420, 220), *STEEL), y=2280, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("boom_arm_l", 120, 1680, 160), *STEEL), x=-620, y=1880, z=1240, rx=-24))
    parts.append(s3d.at(s3d.material(s3d.box("boom_arm_r", 120, 1680, 160), *STEEL), x=620, y=1880, z=1240, rx=-24))
    parts.append(s3d.at(s3d.material(s3d.box("boom_crossbar", 1360, 140, 140), *STEEL), y=1180, z=1580))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("winch_l", 260, 320), *STEEL), x=-420, y=2280, z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("winch_r", 260, 320), *STEEL), x=420, y=2280, z=1300))

    return s3d.assembly("roadtrip_wrecker_tow_truck", *parts)
