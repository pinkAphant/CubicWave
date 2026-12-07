"""90s twin-steamer corner hotdog cart with rectangular box awning (1840x1020x2360mm)."""
import sand3d as s3d

BODY = ("brushed_steel", "#B8C2CC")
ACC = ("painted_metal", "#1D4E89")
TRIM = ("painted_metal", "#E63946")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#181B20")
CHROME = ("chrome", "#D8E0E6")
GLASS = ("glass", "#DFF2F8")


def build():
    parts = []
    # Pneumatic wheels, undercarriage axle, and main insulated food cart body
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_1", 420, 64), *RUBBER), x=-520, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_2", 180, 74), *CHROME), x=-520, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_3", 420, 64), *RUBBER), x=-520, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_4", 180, 74), *CHROME), x=-520, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_5", 420, 64), *RUBBER), x=520, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_6", 180, 74), *CHROME), x=520, y=-450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_tire_7", 420, 64), *RUBBER), x=520, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub_8", 180, 74), *CHROME), x=520, y=450, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_9", 1480, 840, 80), *STEEL), z=210))
    parts.append(s3d.at(s3d.material(s3d.box("cart_body_10", 1480, 840, 680), *BODY), z=290))
    parts.append(s3d.at(s3d.material(s3d.box("side_band_11", 1504, 864, 180), *ACC), z=540))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top_12", 1540, 900, 48), *CHROME), z=970))
    parts.append(s3d.at(s3d.material(s3d.box("steamer_lid_l_13", 420, 520, 64), *CHROME), x=-340, z=1018))
    parts.append(s3d.at(s3d.material(s3d.box("steamer_lid_r_14", 420, 520, 64), *CHROME), x=140, z=1018))
    parts.append(s3d.at(s3d.material(s3d.box("condiment_rack_15", 320, 560, 120), *TRIM), x=540, z=1018))
    parts.append(s3d.at(s3d.material(s3d.box("sneeze_glass_16", 1360, 20, 320), *GLASS), y=-430, z=1018))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l_17", 220, 36, 36), *CHROME), x=-840, y=-280, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r_18", 220, 36, 36), *CHROME), x=-840, y=280, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip_19", 38, 620, 38), *RUBBER), x=-940, z=920))
    # Four-post rectangular vending canopy
    parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_20", 36, 1140), *CHROME), x=-680, y=-360, z=970))
    parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_21", 36, 1140), *CHROME), x=-680, y=360, z=970))
    parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_22", 36, 1140), *CHROME), x=680, y=-360, z=970))
    parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_23", 36, 1140), *CHROME), x=680, y=360, z=970))
    parts.append(s3d.at(s3d.material(s3d.box("awning_roof_24", 1760, 1120, 160), *ACC), z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("awning_valance_25", 1780, 1140, 80), *TRIM), z=2060))
    return s3d.assembly("hotdog_cart_chicago_awning", *parts)
