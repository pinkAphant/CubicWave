"""Coiled 4-point racing seat harness seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#C82824")
ALU = ("aluminium", "#C4CCD2")


def build():
    parts = []
    # Four heavy webbing straps converging on the cam-lock buckle
    for i, sx in enumerate((-1, 1)):
        strap = s3d.material(s3d.box("webbing_strap_%d" % i, 48, 420, 12), *FABRIC)
        strap = s3d.at(strap, x=sx * 130, y=0, z=0)
        parts.append(strap)
        # Folded coil loops of webbing at the rear
        coil = s3d.material(s3d.box("webbing_coil_%d" % i, 60, 120, 24), *FABRIC)
        coil = s3d.at(coil, x=sx * 130, y=150, z=12)
        parts.append(coil)
    # Central cam-lock rotary buckle
    with s3d.facets(10):
        buckle = s3d.material(s3d.cylinder("cam_lock_buckle", 120, 48), *ALU)
        buckle = s3d.at(buckle, y=-40, z=12)
        parts.append(buckle)
        cam = s3d.material(s3d.cylinder("cam_lock_dial", 72, 60), *ALU)
        cam = s3d.at(cam, y=-40, z=0)
        parts.append(cam)
    return s3d.assembly("cockpit_4point_harness_belt", *parts)
