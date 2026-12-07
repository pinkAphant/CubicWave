"""Plump coral-pink velvet octopus plushie seated flat at z=0 (280x280x210 mm)."""
import math
import sand3d as s3d

VELVET = ("velvet", "#E67572")
BLUSH = ("velvet", "#F19A94")
EYE = ("glossy_plastic", "#1E2024")


def build():
    parts = []
    with s3d.facets(12):
        # 8 stubby outward-tapering tentacles resting flat on the bed
        for i in range(8):
            a = math.radians(i * 45)
            stub = s3d.cone(f"tentacle_stub_{i}", 64, 70, d2=34)
            stub = s3d.at(stub, x=math.cos(a) * 68, y=math.sin(a) * 68, z=32,
                           rx=90, rz=90 + i * 45)
            parts.append(s3d.material(stub, *VELVET))
    with s3d.facets(12):
        # oversized bulbous dome head
        head = s3d.at(s3d.sphere("bulbous_dome_head", 196), z=14)
        parts.append(s3d.material(head, *VELVET))
    with s3d.facets(6):
        for sx in (-1, 1):
            eye = s3d.at(s3d.sphere(f"button_eye_{sx}", 34), x=sx * 45, y=80, z=120)
            parts.append(s3d.material(eye, *EYE))
            cheek = s3d.at(s3d.sphere(f"blush_cheek_{sx}", 26), x=sx * 72, y=62, z=92)
            parts.append(s3d.material(cheek, *BLUSH))
    return s3d.assembly("plush_octopus_plump", *parts)
