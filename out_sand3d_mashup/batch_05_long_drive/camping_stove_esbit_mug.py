"""Compact folding steel Esbit solid-fuel pocket stove with battered enamel camp mug on top (135x115x175 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C9298")
MUG_BLU = ("painted_metal", "#2E5A88")
FUEL = ("foam", "#E4E0D4")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("tray_base", 108, 86, 12), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("fuel_tab", 38, 28, 14), *FUEL), z=12))
    for sx, ry in ((-46, -16), (46, 16)):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 10, 86, 68), *STEEL), x=sx, z=10, ry=ry))
    # Enamel tin mug sitting on top of stove wings
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.tube("mug_wall", 92, 82, 98), *MUG_BLU), z=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mug_bot", 90, 10), *MUG_BLU), z=74))
    parts.append(s3d.at(s3d.material(s3d.box("mug_handle", 28, 14, 56), *MUG_BLU), x=54, z=95))
    asm = s3d.assembly("camping_stove_esbit_mug", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
