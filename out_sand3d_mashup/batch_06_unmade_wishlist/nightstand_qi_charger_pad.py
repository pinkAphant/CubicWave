"""Round anodized aluminum and fabric Qi wireless charging pad with status LED ring (100x100x12 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#C6CCD2")
FABRIC = ("fabric", "#32363E")
LED = ("light", "#38E89E")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("qi_base_alu", 100, 8), *ALU))
        parts.append(s3d.at(s3d.material(s3d.cylinder("qi_top_pad", 92, 4), *FABRIC), z=8))
        parts.append(s3d.at(s3d.material(s3d.torus("qi_led_ring", 98, 3), *LED), z=6))
    parts.append(s3d.at(s3d.material(s3d.box("usb_strain_relief", 14, 18, 6), *RUBBER), y=52, z=2))
    parts.append(s3d.at(s3d.material(s3d.cylinder("usb_cord_stub", 4, 48), *RUBBER), y=61, z=5, rx=-90))
    return s3d.assembly("nightstand_qi_charger_pad", *parts)
