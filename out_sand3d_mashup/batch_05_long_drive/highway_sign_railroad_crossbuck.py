"""Weathered timber railroad crossing X-buck sign with lower red reflector plate (1180x160x2650 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
WHT = ("painted_metal", "#D4CFC2")
RED = ("painted_metal", "#B82A24")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("timber_post", 145, 145, 2580), *PINE))
    # Crossed white X-buck blades
    parts.append(s3d.at(s3d.material(s3d.box("blade_a", 1280, 26, 210), *WHT), y=-88, z=2120, ry=42))
    parts.append(s3d.at(s3d.material(s3d.box("blade_b", 1280, 26, 210), *WHT), y=-104, z=2120, ry=-42))
    parts.append(s3d.at(s3d.material(s3d.box("reflector", 240, 20, 240), *RED), y=-84, z=1340))
    asm = s3d.assembly("highway_sign_railroad_crossbuck", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
