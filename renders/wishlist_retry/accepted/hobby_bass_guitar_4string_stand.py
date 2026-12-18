"""Long-scale 4-string electric bass guitar on steel A-frame stand (360x290x1140 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#2357A8")
BLACK = ("plastic", "#1E2024")
CHROME = ("chrome", "#DCE2E8")
STEEL = ("steel", "#282C32")
WALNUT = ("walnut", "#5A3820")


def build():
    parts = []
    # Steel A-frame stand seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 240, 290, 24), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_upright", 40, 40, 220), *STEEL), y=60, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("stand_craddle", 180, 80, 30), *STEEL), y=20, z=220))

    # Offset bass body seated on cradle
    parts.append(s3d.at(s3d.material(s3d.box("bass_body", 360, 46, 420), *BLUE), y=-10, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("split_pickup", 120, 16, 48), *BLACK), y=-34, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("bridge", 110, 16, 40), *CHROME), y=-34, z=320))

    # Long neck + headstock
    parts.append(s3d.at(s3d.material(s3d.box("bass_neck", 56, 24, 520), *WALNUT), y=-10, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("headstock", 110, 20, 180), *BLUE), y=-10, z=1080))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"tuner_{i}", 24, 14, 24), *CHROME), x=64, y=-10, z=1090 + i * 40))
    return s3d.assembly("hobby_bass_guitar_4string_stand", *parts)
