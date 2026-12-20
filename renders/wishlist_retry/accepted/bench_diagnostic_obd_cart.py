"""Wheeled automotive diagnostic scan cart with monitor hood and OBD cable."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
DARK = ("painted_metal", "#22262C")
SCREEN = ("light", "#48E8FF")
RUBBER = ("rubber", "#1E2024")
CABLE = ("rubber", "#3A3F46")


def build():
    parts = []
    with s3d.facets(8):
        for wx in (-280, 280):
            for wy in (-230, 230):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 60, 36), *RUBBER), x=wx, y=wy, z=0))

    cabinet = s3d.at(s3d.material(s3d.box("obd_cabinet", 620, 520, 820), *BLUE), z=36)
    parts.append(cabinet)

    for dz in (220, 440, 660):
        parts.append(s3d.at(s3d.material(s3d.box(f"drawer_{dz}", 560, 20, 160), *DARK), y=-264, z=36 + dz))

    kb_shelf = s3d.at(s3d.material(s3d.box("keyboard_shelf", 540, 180, 24), *DARK), y=-320, z=760)
    parts.append(kb_shelf)

    monitor_post = s3d.at(s3d.material(s3d.box("monitor_post", 60, 60, 180), *DARK), y=120, z=856)
    monitor_box = s3d.at(s3d.material(s3d.box("monitor_hood", 480, 120, 344), *DARK), y=120, z=1036)
    screen = s3d.at(s3d.material(s3d.box("obd_screen", 420, 16, 280), *SCREEN), y=56, z=1068)
    parts.extend([monitor_post, monitor_box, screen])

    with s3d.facets(6):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.torus(f"obd_coil_{i}", 140, 16), *CABLE), x=320, y=80, z=420 + i * 24))

    return s3d.assembly("bench_diagnostic_obd_cart", *parts)
