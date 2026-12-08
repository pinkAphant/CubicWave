"""Festival gulal powder-cannon mortar tube seated at z=0 (420x480x680 mm).

`painted_metal` (#22252a) tilted tripod frame mounting a 140 mm `brushed_steel`
(#c4ccd2) launch barrel with a flared muzzle ring.
"""
import sand3d as s3d

DARK = ("painted_metal", "#22252A")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"tripod_leg_{sx}", 36, 36, 300), x=sx * 170, y=120, z=0), *DARK))
    parts.append(s3d.material(s3d.at(
        s3d.box("tripod_leg_rear", 36, 36, 300), y=-170, z=0), *DARK))
    parts.append(s3d.material(s3d.at(
        s3d.box("tripod_head", 220, 220, 60), z=280), *DARK))
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(
            s3d.tube("launch_barrel", 140, 110, 420), y=60, z=330, rx=-25), *STEEL))
        parts.append(s3d.material(s3d.at(
            s3d.tube("muzzle_ring", 160, 110, 40), y=250, z=640, rx=-25), *STEEL))
    return s3d.assembly("wf_holi_color_cannon_mortar", *parts)
