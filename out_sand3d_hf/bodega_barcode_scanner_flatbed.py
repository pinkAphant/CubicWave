"""Countertop bi-optic flatbed barcode scanner and produce weigh platen (360x320x110mm)."""
import sand3d as s3d

DARK_GREY = ("painted_metal", "#3A3E44")
STEEL = ("brushed_steel", "#BCC4CC")
GLASS = ("glass", "#26343C")
RED_LIGHT = ("light", "#FF3030")


def build():
    plinth = s3d.at(s3d.material(s3d.chamfer(s3d.box("scanner_plinth", 360, 320, 50), 4), *DARK_GREY), x=0, y=0, z=0)
    weigh_plate = s3d.at(s3d.material(s3d.box("weigh_plate", 336, 210, 16), *STEEL), x=0, y=-42, z=50)
    scan_win = s3d.at(s3d.material(s3d.box("laser_scan_window", 150, 110, 12), *GLASS), x=0, y=-42, z=58)
    tower = s3d.at(s3d.material(s3d.chamfer(s3d.box("rear_hooded_tower", 260, 80, 62), 4), *DARK_GREY), x=0, y=110, z=48)
    emitter = s3d.at(s3d.material(s3d.box("red_scan_emitter", 130, 12, 16), *RED_LIGHT), x=0, y=68, z=76)
    return s3d.assembly("bodega_barcode_scanner_flatbed", plinth, weigh_plate, scan_win, tower, emitter)
