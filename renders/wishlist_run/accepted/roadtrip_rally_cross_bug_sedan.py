"""Lifted Baja-style beetle coupe with exposed rear engine cage and roof lightbar."""
import sand3d as s3d

GOLD = ("painted_metal", "#D89828")
STEEL = ("steel", "#44484E")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243848")
LIGHT = ("light", "#FFE88A")
CHROME = ("chrome", "#C8D0D8")

WHEEL_D = 620
WHEEL_W = 240
AXLE_Y_FRONT = -1320
AXLE_Y_REAR = 1320
TRACK_X = 740


def _make_wheel(tag, sx, wy):
    with s3d.facets(14):
        tire = s3d.at(
            s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W), *RUBBER),
            x=sx * TRACK_X - WHEEL_W // 2,
            y=wy,
            z=WHEEL_D // 2,
            ry=90,
        )
        rim = s3d.at(
            s3d.material(s3d.cylinder(f"{tag}_rim", 360, WHEEL_W + 16), *CHROME),
            x=sx * TRACK_X - (WHEEL_W + 16) // 2,
            y=wy,
            z=WHEEL_D // 2,
            ry=90,
        )
    return [tire, rim]


def build():
    parts = []
    # Lower chassis pan (z=160..420)
    chassis = s3d.at(s3d.material(s3d.box("chassis_pan", 1560, 3960, 260), *GOLD), z=160)
    parts.append(chassis)

    # Front & rear beetle hood trunks
    front_hood = s3d.at(s3d.material(s3d.box("front_hood", 1520, 1180, 220), *GOLD), y=-1340, z=420)
    rear_trunk = s3d.at(s3d.material(s3d.box("rear_trunk", 1520, 1080, 240), *GOLD), y=1420, z=420)
    parts.extend([front_hood, rear_trunk])

    # Central coupe cabin with cut window openings
    cabin_outer = s3d.at(s3d.box("cabin_shell", 1480, 1640, 620), y=120, z=420)
    cabin_cav = s3d.at(s3d.box("cabin_cav", 1360, 1520, 540), y=120, z=460)
    cabin = s3d.material(s3d.cut(cabin_outer, cabin_cav), *GOLD)
    windshield = s3d.at(s3d.material(s3d.box("windshield_glass", 1340, 24, 420), *GLASS), y=-680, z=520)
    parts.extend([cabin, windshield])

    # Exposed rear engine cage (steel roll hoop + engine block)
    eng_block = s3d.at(s3d.material(s3d.box("rear_engine_block", 680, 520, 340), *STEEL), y=1440, z=660)
    hoop_l = s3d.at(s3d.material(s3d.box("engine_hoop_l", 44, 44, 480), *STEEL), x=-420, y=1560, z=660)
    hoop_r = s3d.at(s3d.material(s3d.box("engine_hoop_r", 44, 44, 480), *STEEL), x=420, y=1560, z=660)
    hoop_top = s3d.at(s3d.material(s3d.box("engine_hoop_top", 884, 44, 44), *STEEL), y=1560, z=1116)
    parts.extend([eng_block, hoop_l, hoop_r, hoop_top])

    # Roof lightbar
    lightbar = s3d.at(s3d.material(s3d.box("roof_lightbar", 1180, 80, 90), *LIGHT), y=-340, z=1040)
    parts.append(lightbar)

    # Bumpers & exhaust
    front_bmp = s3d.at(s3d.material(s3d.box("front_bumper", 1620, 120, 110), *STEEL), y=-1980, z=240)
    rear_bmp = s3d.at(s3d.material(s3d.box("rear_bumper", 1620, 120, 110), *STEEL), y=1980, z=240)
    parts.extend([front_bmp, rear_bmp])

    # 4 knobby tires
    for tag, sx, wy in [
        ("fl", -1, AXLE_Y_FRONT),
        ("fr", 1, AXLE_Y_FRONT),
        ("rl", -1, AXLE_Y_REAR),
        ("rr", 1, AXLE_Y_REAR),
    ]:
        parts.extend(_make_wheel(tag, sx, wy))

    return s3d.assembly("roadtrip_rally_cross_bug_sedan", *parts)
