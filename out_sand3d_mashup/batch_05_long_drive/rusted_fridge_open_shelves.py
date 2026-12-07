"""Abandoned rusted refrigerator with door swung open 95 degrees revealing interior shelves (1080x1120x1580 mm)."""
import sand3d as s3d

BODY_WHT = ("painted_metal", "#C6BFB0")
LINER = ("plastic", "#D4D2CA")
WIRE = ("steel", "#7A8086")
RUST = ("steel", "#6E4028")


def build():
    parts = []
    outer = s3d.material(s3d.box("outer_shell", 740, 640, 1580), *BODY_WHT)
    cavity = s3d.at(s3d.box("cavity", 620, 580, 1340), y=-55, z=140)
    parts.append(s3d.cut(outer, cavity))
    # 4 interior wire shelves + bottom crisper bin
    for sz in (460, 740, 1020, 1280):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{sz}", 610, 480, 14), *WIRE), y=10, z=sz))
    parts.append(s3d.at(s3d.material(s3d.box("crisper", 580, 440, 220), *LINER), y=15, z=145))
    # Swung-open door hinged on +X front edge
    parts.append(s3d.at(s3d.material(s3d.box("open_door", 74, 720, 1460), *BODY_WHT), x=385, y=-670, z=80, rz=-12))
    parts.append(s3d.at(s3d.material(s3d.box("door_rack", 60, 620, 52), *RUST), x=335, y=-650, z=820, rz=-12))
    asm = s3d.assembly("rusted_fridge_open_shelves", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
