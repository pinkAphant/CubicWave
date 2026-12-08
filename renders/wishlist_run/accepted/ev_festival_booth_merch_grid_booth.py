"""Open-front festival merch tent with rear wire gridwall and 6 displayed t-shirts."""
import sand3d as s3d

FRAME = ("painted_metal", "#1E2228")
GRID = ("steel", "#C4CCCD")
CANOPY = ("fabric", "#F2EFE8")
ACCENT = ("painted_metal", "#E63946")
SHIRT_COLORS = ["#E63946", "#F4F6F8", "#2A9D8F", "#E9C46A", "#264653", "#FF6B9E"]


def build():
    parts = []
    # 4 corner posts (2400 x 1400 x 2450)
    for name, px, py in [
        ("post_fl", -1160, -660),
        ("post_fr", 1160, -660),
        ("post_bl", -1160, 660),
        ("post_br", 1160, 660),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 80, 80, 2200), *FRAME), x=px, y=py, z=0))

    # Canopy roof + valance
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", 2400, 1400, 120), *CANOPY), z=2200)
    valance = s3d.at(s3d.material(s3d.box("front_valance", 2400, 30, 130), *ACCENT), y=-685, z=2190)
    parts.extend([roof, valance])

    # Rear wire gridwall (2000 x 40 x 1400 at y=660, z=700..2100)
    for gz in range(740, 2080, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"grid_h_{gz}", 2000, 24, 24), *GRID), y=660, z=gz))
    for gx in range(-960, 980, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"grid_v_{gx}", 24, 24, 1360), *GRID), x=gx, y=660, z=720))

    # Front counter
    counter = s3d.at(s3d.material(s3d.box("merch_counter", 2000, 480, 860), *FRAME), y=-380, z=0)
    counter_top = s3d.at(s3d.material(s3d.box("counter_top", 2060, 520, 40), *CANOPY), y=-380, z=860)
    parts.extend([counter, counter_top])

    # 6 displayed t-shirts on rear gridwall (3 cols x 2 rows)
    for idx, color in enumerate(SHIRT_COLORS):
        col = idx % 3
        row = idx // 3
        tx = -600 + col * 600
        tz = 1560 - row * 480
        shirt = s3d.at(s3d.material(s3d.box(f"tshirt_{idx}", 320, 24, 380), "fabric", color), x=tx, y=630, z=tz)
        parts.append(shirt)

    return s3d.assembly("ev_festival_booth_merch_grid_booth", *parts)
