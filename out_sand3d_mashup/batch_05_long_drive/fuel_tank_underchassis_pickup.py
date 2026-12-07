"""Stamped steel rectangular pickup-truck under-chassis fuel tank with weld seam and filler neck (1080x480x360 mm)."""
import sand3d as s3d

STEEL = ("steel", "#585C62")
RUST = ("steel", "#704228")
CAP = ("plastic", "#222426")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("tank_body", 1040, 440, 265), *STEEL), 16))
    # Stamped center pinch-weld flange seam
    parts.append(s3d.at(s3d.material(s3d.box("seam_flange", 1080, 480, 16), *RUST), z=125))
    # Twin mounting strap bands
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{sx}", 46, 456, 275), *RUST), x=sx, z=0))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filler_neck", 56, 130), *STEEL), x=-380, y=-140, z=250, rx=-24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sending_unit", 115, 22), *RUST), x=140, z=264))
    asm = s3d.assembly("fuel_tank_underchassis_pickup", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
