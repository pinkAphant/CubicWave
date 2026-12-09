"""Royal cobalt and leaf-gold surface-to-air missile launcher."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("painted_metal", "#E0B441")
STEEL = ("steel", "#343A40")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#78D8E8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("launcher_base", 1200, 1200, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal", 420, 420, 620), *COBALT), z=120))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotary_drum", 620, 760), *COBALT), x=-380, z=1050, ry=90))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tube_{i}", 140, 780), *GOLD), x=-390, y=-210 + i * 140, z=1050, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("radar_mast", 60, 620), *STEEL), x=420, y=220, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("radar_dish", 420, 60), *GOLD), x=420, y=220, z=1590, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("sensor_box", 260, 220, 220), *GLASS), x=420, y=-220, z=740))
    return s3d.assembly("c12_cgold_sam_site", *parts)
