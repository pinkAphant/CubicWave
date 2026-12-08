"""salvage_battery_lantern_brick — 165x220x195 mm 6V square-battery camp lantern brick.

Red steel battery box with top chrome carry handle and a pivoting front sealed-beam
headlamp bezel (s3d.facets(14)).
"""
import sand3d as s3d

RED = ("painted_metal", "#c43228")
CHROME = ("chrome", "#cfd6dc")
LAMP = ("light", "#fff0b8")


def build():
    box = s3d.at(s3d.material(s3d.box("battery_box", 165, 120, 150), *RED), z=0)
    handle = s3d.at(s3d.material(s3d.box("carry_handle", 120, 16, 45), *CHROME), z=150)
    with s3d.facets(14):
        bezel = s3d.at(s3d.material(s3d.cylinder("headlamp_bezel", 90, 24), *CHROME),
                       y=-60, z=75, rx=90)
        lens = s3d.at(s3d.material(s3d.cylinder("headlamp_lens", 70, 12), *LAMP),
                      y=-84, z=75, rx=90)
    return s3d.assembly("salvage_battery_lantern_brick", box, handle, bezel, lens)
