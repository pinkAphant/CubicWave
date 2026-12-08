"""Double-wide twin-window ticket booth with marquee sign (2200x1350x2550 mm)."""
import sand3d as s3d

PINE = ("pine", "#B8864B")
GLASS = ("glass", "#9EC4D8")
STEEL = ("steel", "#3A4048")
SIGN = ("light", "#FFE28A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_deck", 2200, 1350, 100), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 2200, 100, 2100), *PINE), y=625, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 100, 1250, 2100), *PINE), x=-1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 100, 1250, 2100), *PINE), x=1050, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("front_apron", 2200, 100, 900), *PINE), y=-625, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_l", 200, 100, 1200), *PINE), x=-1000, y=-625, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("front_pier_r", 200, 100, 1200), *PINE), x=1000, y=-625, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("front_lintel", 2200, 100, 300), *PINE), y=-625, z=2000))
    parts.append(s3d.at(s3d.material(s3d.box("counter_shelf", 2200, 300, 60), *STEEL), y=-625, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("teller_glass_l", 700, 20, 700), *GLASS), x=-500, y=-625, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("teller_glass_r", 700, 20, 700), *GLASS), x=500, y=-625, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2300, 1450, 100), *STEEL), z=2300))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_sign", 1800, 80, 250), *SIGN), y=-675, z=2300))
    return s3d.assembly("ev_ticket_booth_twin_window_kiosk", *parts)
