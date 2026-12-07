"""Heavy HQM armored vault tool cupboard with dual locking bars 980x640x1820 mm."""
import sand3d as s3d

BODY = ("steel", "#3A3F45")
PLATE = ("brushed_steel", "#5A626A")
BOLT = ("chrome", "#AEB6BE")
LED = ("light", "#28D958")
KEYPAD = ("plastic", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 980, 640, 60), *PLATE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_floor", 980, 640, 36), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_back", 980, 36, 1720), *BODY), y=302, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_l", 36, 640, 1720), *BODY), x=-472, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_side_r", 36, 640, 1720), *BODY), x=472, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("cab_top", 1000, 660, 40), *BODY), z=1780))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_1", 908, 580, 28), *BODY), y=10, z=662))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_2", 908, 580, 28), *BODY), y=10, z=1229))
    parts.append(s3d.at(s3d.material(s3d.box("door_main", 896, 32, 1616), *BODY), y=-304, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_top", 856, 22, 55), *PLATE), y=-326, z=1602))
    parts.append(s3d.at(s3d.material(s3d.box("door_brace_bot", 856, 22, 55), *PLATE), y=-326, z=156))
    for sx in (-494, 494):
        for sz in (100, 1690):
            parts.append(s3d.at(s3d.material(s3d.box(f"brace_{sx}_{sz}", 22, 90, 80), *PLATE), x=sx, y=-275, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_box", 110, 44, 155), *KEYPAD), x=245, y=-342, z=844))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_led", 42, 14, 24), *LED), x=245, y=-364, z=956))
    parts.append(s3d.at(s3d.material(s3d.box("armor_cap", 1010, 670, 50), *PLATE), z=1820))
    parts.append(s3d.at(s3d.material(s3d.box("armor_rib_1", 1016, 60, 26), *BOLT), y=-120, z=1870))
    parts.append(s3d.at(s3d.material(s3d.box("armor_rib_2", 1016, 60, 26), *BOLT), y=120, z=1870))
    return s3d.assembly("tc_armored_vault", *parts)
