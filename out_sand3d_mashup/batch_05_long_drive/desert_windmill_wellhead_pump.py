"""Cast-iron wellhead hand pitcher pump paired with a compact 6-blade mini-windmill (980x1150x2450 mm)."""
import sand3d as s3d

CAST_IRON = ("painted_metal", "#384A3E")
GALV = ("brushed_steel", "#969CA2")
CONCRETE = ("concrete", "#9A968C")


def build():
    parts = []
    # Concrete wellhead pad
    parts.append(s3d.material(s3d.box("well_pad", 980, 980, 110), *CONCRETE))
    # Cast-iron pitcher hand pump
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_body", 145, 580), *CAST_IRON), x=-160, z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_spout", 46, 210), *CAST_IRON), x=-230, y=-60, z=540, ry=-108))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_handle", 26, 460), *CAST_IRON), x=-160, y=20, z=650, rx=65))
        # Compact steel mast & 6-blade mini rotor
        parts.append(s3d.at(s3d.material(s3d.cylinder("mini_mast", 78, 1950), *GALV), x=160, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("mini_head", 115, 210, 125), *CAST_IRON), x=160, z=2020))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 86, 12, 340), *GALV), x=160, y=-130, z=2080, ry=i * 60))
    parts.append(s3d.at(s3d.material(s3d.box("tail", 14, 380, 260), *CAST_IRON), x=160, y=460, z=1960))
    asm = s3d.assembly("desert_windmill_wellhead_pump", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
