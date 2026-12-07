"""Upright 1960s whitewall sedan tire with domed chrome moon hubcap (640x195x640 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#222426")
WHITEWALL = ("rubber", "#D8D3C6")
RED_RIM = ("painted_metal", "#8F2C24")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    r = 320
    with s3d.facets(24):
        parts.append(s3d.at(s3d.material(s3d.tube("tire_body", 640, 380, 195), *TIRE), y=97, z=r, rx=90))
        # Whitewall ring on front face
        parts.append(s3d.at(s3d.material(s3d.tube("whitewall_ring", 475, 395, 10), *WHITEWALL), y=-92, z=r, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("painted_rim", 390, 165), *RED_RIM), y=82, z=r, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("moon_cap", 265, 42, d2=140), *CHROME), y=-75, z=r, rx=90))
    asm = s3d.assembly("spare_wheel_whitewall_vintage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
