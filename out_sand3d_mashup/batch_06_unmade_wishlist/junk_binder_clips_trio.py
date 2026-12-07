"""Trio of assorted black and chrome foldback binder clips (95x75x38 mm)."""
import sand3d as s3d

CLIP = ("painted_metal", "#1E2024")
WIRE = ("chrome", "#DCE2E8")


def build():
    parts = []
    for i, (cx, cy, w, h) in enumerate(((-28, -12, 32, 20), (12, -16, 24, 16), (-6, 20, 18, 12))):
        parts.append(s3d.at(s3d.material(s3d.box(f"clip_body_{i}", w, h, h), *CLIP), x=cx, y=cy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_a_{i}", w * 0.5, 4, h * 0.9), *WIRE), x=cx, y=cy - h * 0.3, z=h, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_b_{i}", w * 0.5, 4, h * 0.9), *WIRE), x=cx, y=cy + h * 0.3, z=h, rx=18))
    return s3d.assembly("junk_binder_clips_trio", *parts)
