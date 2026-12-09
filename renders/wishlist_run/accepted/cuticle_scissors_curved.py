"""Curved-blade stainless cuticle scissors lying flat at z=0 (48x96x14 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.torus(
                f"finger_ring_{sx}", 26, 6), *CHROME),
                x=sx * 17, y=-33, z=7))
            parts.append(s3d.at(s3d.material(s3d.box(
                f"handle_arm_{sx}", 8, 40, 6), *CHROME),
                x=sx * 10, y=-10, z=4, rz=-sx * 10))
            parts.append(s3d.at(s3d.material(s3d.box(
                f"curved_blade_{sx}", 10, 40, 6), *CHROME),
                x=sx * 10, y=28, z=4, rz=sx * 12))
        parts.append(s3d.at(s3d.material(s3d.cylinder(
            "pivot_screw", 12, 14), *CHROME), z=0))
    return s3d.assembly("cuticle_scissors_curved", *parts)
