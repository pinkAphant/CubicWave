import sand3d as s3d

WIDTH = 165
DEPTH = 105
HEIGHT = 88
WALNUT = ("walnut", "#6B482C")
LIGHT = ("light", "#FF7A33")
FABRIC = ("fabric", "#3E424A")
RUBBER = ("rubber", "#26282C")


def build():
    cabinet = s3d.at(s3d.material(
        s3d.box("walnut_alarm_dock_cabinet", 165, 95, 58), *WALNUT), y=5, z=0)
    sloped_top = s3d.at(s3d.material(
        s3d.wedge("sloped_walnut_top", 165, 95, 30), *WALNUT), y=5, z=58)
    time_bar = s3d.at(s3d.material(
        s3d.box("front_orange_led_time_bar", 112, 10, 16), *LIGHT), y=-47, z=22)
    wireless_pad = s3d.at(s3d.material(
        s3d.box("top_fabric_wireless_charging_pad", 112, 54, 10), *FABRIC), y=-12, z=66, rx=16)
    snooze = s3d.at(s3d.material(
        s3d.box("tactile_snooze_button", 42, 18, 10), *RUBBER), y=36, z=76, rx=16)
    return s3d.assembly("qi_charger_clock_dock", cabinet, sloped_top, time_bar, wireless_pad, snooze)
