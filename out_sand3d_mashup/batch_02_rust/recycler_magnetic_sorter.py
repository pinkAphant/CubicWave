"""Electromagnetic metal-sorting recycler with overhead magnet gantry 1840x1180x1980 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#465868")
STEEL = ("steel", "#383D42")
COIL = ("copper", "#BC7642")
LED = ("light", "#58D8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1840, 1180, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_housing", 1720, 1060, 1440), *BODY), x=0, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hopper_collar", 1540, 900, 380), *STEEL), x=0, z=1560))
    parts.append(s3d.at(s3d.material(s3d.wedge("output_chute", 440, 260, 240), *STEEL), x=0, y=-550, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 240, 70, 300), *STEEL), x=640, y=-560, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("power_led", 48, 20, 48), *LED), x=640, y=-604, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_l", 90, 90, 620), *STEEL), x=-580, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_r", 90, 90, 620), *STEEL), x=580, z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("magnet_bar", 1280, 220, 160), *COIL), z=1820))
    return s3d.assembly("recycler_magnetic_sorter", *parts)
