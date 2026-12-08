"""Stylized low-poly festival pop-up acoustic merch kiosk with angled vinyl display wall (1900x1100x2300 mm)."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
DARK_METAL = ("painted_metal", "#1E2024")
VINYL_BLK = ("painted_metal", "#22252A")
VINYL_RED = ("painted_metal", "#C9382E")
VINYL_TEAL = ("painted_metal", "#2A8C82")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Slatted oak festival pop-up booth base & counter
    parts.append(s3d.at(s3d.material(s3d.box("booth_floor", 1900, 1100, 60), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_front", 1860, 120, 880), *OAK), y=-470, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1900, 320, 44), *OAK), y=-420, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 1860, 60, 2040), *OAK), y=520, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 60, 1040, 2040), *OAK), x=-920, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 60, 1040, 2040), *OAK), x=920, z=60))

    # Angled dark metal vinyl/poster display wall on back
    parts.append(s3d.at(s3d.material(s3d.box("display_wall", 1740, 40, 1100), *DARK_METAL), y=470, z=1020))
    for i, vx in enumerate((-620, -220, 180, 580)):
        mat = VINYL_BLK if i % 2 == 0 else (VINYL_RED if i == 1 else VINYL_TEAL)
        parts.append(s3d.at(s3d.material(s3d.box(f"vinyl_sleeve_{i}", 320, 24, 320), *mat), x=vx, y=436, z=1180))

    # Cash register on counter
    parts.append(s3d.at(s3d.material(s3d.box("cash_register", 280, 240, 180), *STEEL), x=560, y=-420, z=984))
    parts.append(s3d.at(s3d.material(s3d.box("register_drawer", 260, 220, 60), *BRASS), x=560, y=-440, z=1164))

    # Canopy roof & signboard
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1900, 1100, 80), *DARK_METAL), z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("front_sign", 1400, 40, 220), *BRASS), y=-530, z=2120))
    return s3d.assembly("ev_festival_booth_acoustic_merch_kiosk", *parts)
