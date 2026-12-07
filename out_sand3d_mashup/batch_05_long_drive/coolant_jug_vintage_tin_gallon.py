"""Vintage rusted 1-gallon rectangular tin-plate motor oil can with wire handle (175x110x265 mm)."""
import sand3d as s3d

TIN_GREEN = ("painted_metal", "#3D6349")
TIN_RIM = ("steel", "#8C7B68")
BRASS = ("brass", "#B89040")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("tin_body", 175, 110, 225), *TIN_GREEN))
    # Rolled tin seams top & bottom
    parts.append(s3d.at(s3d.material(s3d.box("seam_bot", 181, 116, 8), *TIN_RIM), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seam_top", 181, 116, 8), *TIN_RIM), z=220))
    # Wire carry loop
    parts.append(s3d.at(s3d.material(s3d.box("wire_l", 6, 10, 34), *TIN_RIM), x=-48, z=226))
    parts.append(s3d.at(s3d.material(s3d.box("wire_r", 6, 10, 34), *TIN_RIM), x=10, z=226))
    parts.append(s3d.at(s3d.material(s3d.box("wire_top", 64, 10, 8), *TIN_RIM), x=-19, z=256))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("spout", 34, 24, d2=22), *TIN_RIM), x=58, z=226))
        parts.append(s3d.at(s3d.material(s3d.cylinder("screw_cap", 26, 16), *BRASS), x=58, z=248))
    asm = s3d.assembly("coolant_jug_vintage_tin_gallon", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
