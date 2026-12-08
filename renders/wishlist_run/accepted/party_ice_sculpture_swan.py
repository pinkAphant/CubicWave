"""Carved crystal-ice party swan centerpiece on tray seated at z=0."""
import sand3d as s3d

TRAY = ("chrome", "#dce2e8")
ICE = ("glass", "#e0f2fe")


def build():
    parts = []
    with s3d.facets(8):
        tray = s3d.at(s3d.cylinder("swan_drip_tray", 240, 24), z=0)
        parts.append(s3d.material(tray, *TRAY))
        body = s3d.at(s3d.sphere("swan_body", 180), z=24)
        parts.append(s3d.material(body, *ICE))
        neck = s3d.at(s3d.cylinder("swan_neck", 48, 220), x=55, z=120, ry=12)
        parts.append(s3d.material(neck, *ICE))
        head = s3d.at(s3d.sphere("swan_head", 72), x=110, z=320)
        parts.append(s3d.material(head, *ICE))
        beak = s3d.at(s3d.cone("swan_beak", 28, 48), x=145, z=345, ry=90)
        parts.append(s3d.material(beak, *("glass", "#f59e0b")))
        for sx in (-1, 1):
            wing = s3d.at(s3d.cone(f"swan_wing_{sx}", 90, 150), x=sx * 60, z=140, ry=sx * 55)
            parts.append(s3d.material(wing, *ICE))
    return s3d.assembly("party_ice_sculpture_swan", *parts)
