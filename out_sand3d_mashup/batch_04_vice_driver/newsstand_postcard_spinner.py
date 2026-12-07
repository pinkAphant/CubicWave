"""Beach-promenade postcard & newspaper kiosk with twin spinner racks (1640x920x2080mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1B4965")
ACCENT = ("painted_metal", "#5FA8D3")
TRIM = ("painted_metal", "#FFD166")
GLASS = ("glass", "#DFF0F5")
STEEL = ("steel", "#262A30")
PAPER = ("plastic", "#F2EFE9")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Promenade kiosk with counter and twin postcard spinner racks
    parts.append(s3d.at(s3d.material(s3d.box("counter_1", 1100, 760, 940), *BODY), x=-220))
    parts.append(s3d.at(s3d.material(s3d.box("roof_2", 1640, 920, 120), *ACCENT), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("post_3", 70, 70, 1960), *STEEL), x=-740, y=340))
    parts.append(s3d.at(s3d.material(s3d.box("post_4", 70, 70, 1960), *STEEL), x=320, y=340))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spin_base_5", 240, 40), *STEEL), x=500, y=-100))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spin_pole_6", 32, 1620), *STEEL), x=500, y=-100, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("card_rack_7", 200, 200, 1080), *PAPER), x=500, y=-100, z=520))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spin_base_8", 240, 40), *STEEL), x=720, y=-100))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spin_pole_9", 32, 1620), *STEEL), x=720, y=-100, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("card_rack_10", 200, 200, 1080), *PAPER), x=720, y=-100, z=520))
    return s3d.assembly("newsstand_postcard_spinner", *parts)
