"""Stylized festival hydration water-refill trough with 4 gooseneck spouts."""
import sand3d as s3d

BLUE = ("painted_metal", "#2898D8")
STEEL = ("steel", "#C8D0D8")
DARK = ("painted_metal", "#22262C")
WHITE = ("painted_metal", "#F4F6F8")


def build():
    parts = []
    # 4 corner legs (z=0..860)
    for i, (lx, ly) in enumerate(((-880, -430), (880, -430), (-880, 430), (880, 430))):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 60, 60, 860), *DARK), x=lx, y=ly, z=0))

    # Open-top water trough basin (z=860..1120)
    trough_outer = s3d.at(s3d.material(s3d.box("trough_outer", 1850, 950, 260), *BLUE), z=860)
    trough_cut = s3d.at(s3d.box("trough_cut", 1730, 830, 220), z=920)
    parts.append(s3d.cut(trough_outer, trough_cut))

    # Drainage grate bars across trough floor
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"grate_{i}", 24, 830, 20), *STEEL), x=-700 + i * 280, z=920))

    # 4 gooseneck steel bottle spouts rising from rear rail
    for i in range(4):
        sx = -600 + i * 400
        parts.append(s3d.at(s3d.material(s3d.box(f"spout_post_{i}", 36, 36, 420), *STEEL), x=sx, y=380, z=1120))
        parts.append(s3d.at(s3d.material(s3d.box(f"spout_arm_{i}", 36, 220, 36), *STEEL), x=sx, y=280, z=1504))
        parts.append(s3d.at(s3d.material(s3d.box(f"spout_nozzle_{i}", 36, 36, 90), *STEEL), x=sx, y=180, z=1450))

    # White header signboard on rear posts (z=1720..2150)
    parts.append(s3d.at(s3d.material(s3d.box("sign_board", 1850, 40, 430), *WHITE), y=430, z=1720))

    return s3d.assembly("ev_festival_booth_hydration_water_station", *parts)
