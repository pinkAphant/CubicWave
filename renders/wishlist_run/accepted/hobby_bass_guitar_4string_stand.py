"""Long-scale 4-string electric bass guitar on steel A-frame stand."""
import sand3d as s3d

STAND = ("steel", "#282C32")
BODY = ("painted_metal", "#2357A8")
PICKUP = ("plastic", "#1E2024")
CHROME = ("chrome", "#DCE2E8")
NECK = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")

W, D, H = 360, 290, 1140


def build():
    parts = []
    # Steel A-frame guitar stand seated at z=0
    base_bar = s3d.at(s3d.material(s3d.box("stand_base_bar", 320, 24, 24), *STAND), y=-110, z=0)
    cross_bar = s3d.at(s3d.material(s3d.box("stand_cross_bar", 24, 220, 24), *STAND), y=0, z=0)
    parts.extend([base_bar, cross_bar])
    for sx in (-1, 1):
        arm = s3d.at(s3d.material(s3d.box(f"stand_arm_{sx}", 24, 24, 260), *STAND), x=sx * 130, y=-110, z=24)
        cradle = s3d.at(s3d.material(s3d.box(f"stand_cradle_{sx}", 28, 120, 28), *STAND), x=sx * 130, y=-60, z=284)
        parts.extend([arm, cradle])

    # Offset bass body seated on stand cradle at z=280
    body = s3d.at(s3d.material(s3d.box("bass_body", 320, 44, 460), *BODY), y=-40, z=280)
    upper_bout = s3d.at(s3d.material(s3d.box("bass_upper_bout", 220, 40, 140), *BODY), x=40, y=-40, z=700)
    parts.extend([body, upper_bout])

    # Split-coil pickup, bridge, and 4 chrome clover-leaf tuners
    pickup = s3d.at(s3d.material(s3d.box("split_pickup", 110, 16, 64), *PICKUP), y=-68, z=520)
    bridge = s3d.at(s3d.material(s3d.box("chrome_bridge", 96, 18, 48), *CHROME), y=-68, z=380)
    parts.extend([pickup, bridge])
    for i in range(4):
        tuner = s3d.at(s3d.material(s3d.box(f"tuner_{i}", 28, 28, 28), *CHROME), x=-140, y=-40, z=860 + i * 44)
        parts.append(tuner)

    # Neck and headstock
    neck = s3d.at(s3d.material(s3d.box("bass_neck", 56, 24, 420), *NECK), y=-40, z=720)
    headstock = s3d.at(s3d.material(s3d.box("bass_headstock", 84, 20, 180), *NECK), x=-16, y=-40, z=1120)
    parts.extend([neck, headstock])

    return s3d.assembly("hobby_bass_guitar_4string_stand", *parts)
