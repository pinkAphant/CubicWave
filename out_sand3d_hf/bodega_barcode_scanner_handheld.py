"""Handheld retail laser barcode scanner in weighted cradle (120x180x210mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
CRADLE = ("plastic", "#343840")
BODY = ("plastic", "#26292E")
TRIGGER = ("glossy_plastic", "#D9362C")
LASER = ("light", "#FF2828")


def build():
    with s3d.facets(12):
        base_pad = s3d.at(s3d.material(s3d.cylinder("weighted_base_pad", 120, 24), *RUBBER), x=0, y=28, z=0)
    cradle_neck = s3d.at(s3d.material(s3d.box("cradle_neck", 36, 40, 124), *CRADLE), x=0, y=38, z=20, rx=-14)
    grip = s3d.at(s3d.material(s3d.box("scanner_pistol_grip", 32, 38, 110), *BODY), x=0, y=20, z=95, rx=16)
    trigger = s3d.at(s3d.material(s3d.box("scanner_trigger", 18, 18, 28), *TRIGGER), x=0, y=-2, z=130, rx=16)
    head = s3d.at(s3d.material(s3d.chamfer(s3d.box("scanner_head_hood", 62, 94, 52), 4), *BODY), x=0, y=-32, z=148, rx=12)
    laser_win = s3d.at(s3d.material(s3d.box("laser_window", 44, 14, 28), *LASER), x=0, y=-76, z=150, rx=12)
    return s3d.assembly("bodega_barcode_scanner_handheld", base_pad, cradle_neck, grip, trigger, head, laser_win)
