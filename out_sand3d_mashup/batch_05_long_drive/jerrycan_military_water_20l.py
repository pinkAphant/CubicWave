"""Military surplus 20L desert-tan water jerrycan with wide screw cap and embossed cross (350x170x465 mm)."""
import sand3d as s3d

TAN = ("plastic", "#B69F72")
CAP_TAN = ("plastic", "#8B754E")
STRAP = ("fabric", "#524C3B")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("water_body", 350, 170, 395), *TAN), 16)
    parts.append(body)
    # Embossed plus/cross on both faces
    for sy in (-86, 86):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_v_{sy}", 34, 10, 175), *CAP_TAN), y=sy, z=110))
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_h_{sy}", 175, 10, 34), *CAP_TAN), y=sy, z=180))
    # Dual carry handles
    parts.append(s3d.at(s3d.material(s3d.box("handle_main", 185, 36, 26), *TAN), x=-55, z=438))
    parts.append(s3d.at(s3d.material(s3d.box("handle_p1", 28, 36, 56), *TAN), x=-134, z=392))
    parts.append(s3d.at(s3d.material(s3d.box("handle_p2", 28, 36, 56), *TAN), x=24, z=392))
    # Wide mouth threaded water cap + smaller pour cap
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wide_cap", 96, 42), *CAP_TAN), x=108, z=392))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pour_cap", 34, 24), *STRAP), x=108, z=430))
    # Canvas retention strap wrap
    parts.append(s3d.at(s3d.material(s3d.box("strap_band", 358, 178, 28), *STRAP), z=215))
    asm = s3d.assembly("jerrycan_military_water_20l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
