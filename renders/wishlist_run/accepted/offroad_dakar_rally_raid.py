"""High-clearance Dakar rally-raid desert racer with roof scoop and side-exit exhausts."""
import sand3d as s3d

BODY_RED = ("painted_metal", "#D84824")
TRIM_DARK = ("painted_metal", "#22262C")
GLASS = ("glass", "#243848")
TIRE = ("rubber", "#1E2024")
RIM = ("aluminium", "#C4CCD4")
EXHAUST = ("chrome", "#D0D6DC")
LIGHT = ("light", "#F2E8B8")

WHEEL_D = 760
WHEEL_W = 260
AXLE_Y_FRONT = -1380
AXLE_Y_REAR = 1380
TRACK_X = 860


def _make_wheel(tag, side, wy):
    cx = side * TRACK_X
    cy = wy
    cz = WHEEL_D // 2
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{tag}_tire", WHEEL_D, WHEEL_W), *TIRE),
                      x=cx - WHEEL_W // 2, y=cy, z=cz, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{tag}_rim", 440, WHEEL_W + 16), *RIM),
                     x=cx - WHEEL_W // 2 - 8, y=cy, z=cz, ry=90)
    return [tire, rim]


def build():
    parts = []
    # High-clearance coupe-profile body (z = 320..1420)
    chassis = s3d.at(s3d.material(s3d.box("chassis_frame", 1640, 3820, 220), *TRIM_DARK), z=320)
    hood = s3d.at(s3d.material(s3d.box("hood_block", 1780, 1420, 420), *BODY_RED), y=-1180, z=540)
    cabin = s3d.at(s3d.material(s3d.box("cabin_block", 1620, 1560, 560), *BODY_RED), y=180, z=960)
    roof = s3d.at(s3d.material(s3d.box("roof_panel", 1520, 1360, 60), *BODY_RED), y=180, z=1520)
    windshield = s3d.at(s3d.material(s3d.box("windshield_glass", 1420, 40, 420), *GLASS), y=-600, z=1020)
    parts.extend([chassis, hood, cabin, roof, windshield])

    # Roof air scoop (z = 1580..1860)
    scoop = s3d.at(s3d.material(s3d.box("roof_air_scoop", 360, 520, 280), *TRIM_DARK), y=240, z=1580)
    parts.append(scoop)

    # Front bumper, skid plate, grille, headlights
    bumper = s3d.at(s3d.material(s3d.box("front_bumper", 1820, 220, 180), *TRIM_DARK), y=-1920, z=380)
    skid = s3d.at(s3d.material(s3d.box("front_skid_plate", 1480, 260, 40), *RIM), y=-1960, z=320)
    grille = s3d.at(s3d.material(s3d.box("front_grille", 920, 40, 240), *TRIM_DARK), y=-1895, z=640)
    parts.extend([bumper, skid, grille])
    for side in (-1, 1):
        hl = s3d.at(s3d.material(s3d.box(f"headlight_{side}", 220, 40, 140), *LIGHT), x=side * 620, y=-1895, z=680)
        parts.append(hl)

    # Dual side-exit exhausts + mudflaps
    for side in (-1, 1):
        exh = s3d.at(s3d.material(s3d.box(f"side_exhaust_{side}", 120, 480, 90), *EXHAUST), x=side * 900, y=680, z=420)
        flap_f = s3d.at(s3d.material(s3d.box(f"mudflap_f_{side}", 280, 24, 320), *TIRE), x=side * TRACK_X, y=-1000, z=0)
        flap_r = s3d.at(s3d.material(s3d.box(f"mudflap_r_{side}", 280, 24, 320), *TIRE), x=side * TRACK_X, y=1760, z=0)
        parts.extend([exh, flap_f, flap_r])

    # Four tall desert tires
    for tag, side, wy in [
        ("wheel_fl", -1, AXLE_Y_FRONT),
        ("wheel_fr", 1, AXLE_Y_FRONT),
        ("wheel_rl", -1, AXLE_Y_REAR),
        ("wheel_rr", 1, AXLE_Y_REAR),
    ]:
        parts.extend(_make_wheel(tag, side, wy))

    return s3d.assembly("offroad_dakar_rally_raid", *parts)
