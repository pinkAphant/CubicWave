"""Low long corrugated iron roadside storage locker with overhead sliding door track (2600x1250x1680 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#8D939A")
RUST = ("steel", "#6D4128")
STEEL = ("steel", "#3E4246")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("skid_l", 2560, 110, 70), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("locker_body", 2520, 1160, 1520), *GALV), z=70))
    # Overhead sliding track + offset rusted sliding door panel
    parts.append(s3d.at(s3d.material(s3d.box("slide_track", 2560, 46, 42), *STEEL), y=-600, z=1530))
    parts.append(s3d.at(s3d.material(s3d.box("slide_door", 1180, 34, 1440), *RUST), x=-420, y=-604, z=85))
    parts.append(s3d.at(s3d.material(s3d.box("roof_cap", 2620, 1280, 32), *RUST), z=1590, rx=-4))
    asm = s3d.assembly("corrugated_shack_storage_locker", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
