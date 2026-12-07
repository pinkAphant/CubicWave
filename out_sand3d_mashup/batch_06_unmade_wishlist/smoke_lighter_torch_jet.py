"""Angled butane jet-torch lighter with safety trigger and fuel window (38x24x86 mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#23262C")
CHROME = ("chrome", "#D8DEE6")
FUEL = ("glass", "#48D1FF")
BTN = ("plastic", "#D42626")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("torch_body", 34, 22, 62), *BODY), 3),
        s3d.at(s3d.material(s3d.box("fuel_window", 8, 24, 26), *FUEL), x=8, z=18),
        s3d.at(s3d.material(s3d.box("torch_trigger", 14, 14, 20), *BTN), x=-16, z=40),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("torch_nozzle", 18, 24, 12), *CHROME), x=4, z=62, ry=-18))
    return s3d.assembly("smoke_lighter_torch_jet", *parts)
