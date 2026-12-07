"""Heavy cut-crystal square cigar ashtray with four corner rest grooves (150x150x42 mm)."""
import sand3d as s3d

GLASS = ("glass", "#E8F5FA")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("crystal_base", 150, 150, 16), *GLASS), 4),
    ]
    for wx, wy, w, d in ((0, -60, 120, 26), (0, 60, 120, 26), (-60, 0, 26, 120), (60, 0, 26, 120)):
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"rim_{wx}_{wy}", w, d, 26), *GLASS), 3), x=wx, y=wy, z=16))
    return s3d.assembly("smoke_ashtray_crystal_square", *parts)
