"""Two-wheeled fishmonger cart with zinc ice tray and painted fish."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
STEEL = ("steel", "#9AA4AE")
SNOW = ("snow", "#E8F4FC")
FISH = ("painted_metal", "#5888A8")
IRON = ("steel", "#3A3F45")

W, D, H = 1040, 1560, 1280


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{sx}", 420, 64), *IRON), x=sx * 488, z=210, ry=90)
            parts.append(wheel)
    body = s3d.at(s3d.material(s3d.box("pine_cart_body", 900, 1400, 420), *PINE), z=220)
    tray = s3d.at(s3d.material(s3d.box("zinc_ice_tray", 820, 1320, 180), *STEEL), z=640)
    ice = s3d.at(s3d.material(s3d.box("snow_ice_pile", 740, 1240, 120), *SNOW), z=820)
    parts.extend([body, tray, ice])
    for i, fx in enumerate((-220, 0, 220)):
        fish = s3d.at(s3d.material(s3d.box(f"painted_fish_{i}", 120, 320, 60), *FISH), x=fx, y=-120, z=940)
        parts.append(fish)
    for sx in (-1, 1):
        handle = s3d.at(s3d.material(s3d.box(f"push_handle_{sx}", 48, 220, 48), *PINE), x=sx * 380, y=790, z=620)
        parts.append(handle)
    return s3d.assembly("merchant_fishmonger_cart", *parts)
