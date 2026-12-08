"""Astral Relay Beacon 1020x1020x2550 mm: brass tripod, levitating star prism, twin gimbal rings."""
import sand3d as s3d

BRASS = ("brass", "#C89E4C")
LIGHT = ("light", "#B868FF")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(3):
            leg = s3d.at(s3d.cylinder(f"tripod_leg_{i}", 64, 1180),
                         x=0, y=420, z=0, rx=-20, rz=i * 120)
            parts.append(s3d.material(leg, *BRASS))
        hub = s3d.at(s3d.cylinder("tripod_hub", 260, 120), z=960)
        parts.append(s3d.material(hub, *BRASS))
        prism = s3d.at(s3d.cone("star_prism", 340, 620, d2=40), z=1240)
        parts.append(s3d.material(prism, *LIGHT))
        for i, (rz, d) in enumerate(((0, 760), (45, 620))):
            ring = s3d.at(s3d.torus(f"gimbal_ring_{i}", d, 36), z=1550, rz=rz)
            parts.append(s3d.material(ring, *BRASS))
        crown = s3d.at(s3d.cone("beacon_crown", 220, 320, d2=20), z=1860)
        parts.append(s3d.material(crown, *LIGHT))
    return s3d.assembly("rpg_obelisk_astral_beacon", *parts)
