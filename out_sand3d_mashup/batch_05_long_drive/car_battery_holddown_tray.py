"""12V battery seated inside a rusted steel engine-bay tray with J-bolts and crossbar (295x205x230 mm)."""
import sand3d as s3d

TRAY_RUST = ("steel", "#6E4028")
CASE = ("plastic", "#262A30")
BLUE_TOP = ("plastic", "#2C588C")
STEEL = ("steel", "#7D8389")


def build():
    parts = []
    # Rusted steel tray with upturned lip
    parts.append(s3d.material(s3d.box("tray_base", 295, 205, 10), *TRAY_RUST))
    for sy in (-98, 98):
        parts.append(s3d.at(s3d.material(s3d.box(f"lip_y_{sy}", 295, 8, 32), *TRAY_RUST), y=sy, z=10))
    for sx in (-143, 143):
        parts.append(s3d.at(s3d.material(s3d.box(f"lip_x_{sx}", 8, 205, 32), *TRAY_RUST), x=sx, z=10))
    # Battery seated on tray
    parts.append(s3d.at(s3d.material(s3d.box("bat_body", 260, 175, 185), *CASE), z=10))
    parts.append(s3d.at(s3d.material(s3d.box("bat_top", 264, 179, 18), *BLUE_TOP), z=190))
    # J-bolts and top hold-down crossbar
    with s3d.facets(8):
        for sy in (-96, 96):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"jbolt_{sy}", 10, 212), *STEEL), y=sy, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("hold_bar", 28, 208, 12), *TRAY_RUST), z=208))
    asm = s3d.assembly("car_battery_holddown_tray", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
