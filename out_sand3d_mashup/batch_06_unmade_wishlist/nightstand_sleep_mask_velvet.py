"""Contoured plush velvet sleep mask with elastic head strap (210x95x24 mm)."""
import sand3d as s3d

VELVET = ("velvet", "#2C3E6E")
STRAP = ("fabric", "#1E2024")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("mask_eye_l", 92, 68, 22), *VELVET), 10),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("mask_eye_r", 92, 68, 22), *VELVET), 10), x=88, z=0),
        s3d.at(s3d.material(s3d.box("nose_bridge", 34, 34, 16), *VELVET), x=44, y=10, z=0),
        s3d.at(s3d.material(s3d.box("elastic_band", 190, 14, 8), *STRAP), x=44, y=42, z=6),
    ]
    return s3d.assembly("nightstand_sleep_mask_velvet", *parts)
