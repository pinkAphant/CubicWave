"""Classic eGo-style painted metal battery with chrome collar, glass tank, and drip tip."""
import sand3d as s3d

METAL = ("painted_metal", "#3A4C6E")
CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")
RUBBER = ("rubber", "#22252A")

BATT_D = 14
BATT_H = 72
COLLAR_H = 8
TANK_H = 42
TIP_H = 24


def build():
    with s3d.facets(12):
        battery = s3d.at(s3d.material(s3d.cylinder("ego_battery", BATT_D, BATT_H), *METAL), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("chrome_collar", 16, COLLAR_H), *CHROME), z=BATT_H)
        tank = s3d.at(s3d.material(s3d.cylinder("glass_tank", 16, TANK_H), *GLASS), z=BATT_H + COLLAR_H)
        drip_tip = s3d.at(s3d.material(s3d.cone("conical_drip_tip", 14, TIP_H, d2=10), *RUBBER), z=BATT_H + COLLAR_H + TANK_H)

    return s3d.assembly("vape_pen_ego_cleartank", battery, collar, tank, drip_tip)
