"""C12 3 m court fence edge with open vertical-bar infill and gate-free ends."""
import sand3d as s3d
from court_kit import STEEL, court_meta, at_box

PIECE_META = court_meta("court_fence_3m", "C12", "c12.edge", lengthMm=3000, heightMm=2400, infill="open vertical bars")


def build():
    parts = []
    for x in (-1450, 1450):
        parts.append(s3d.material(at_box(f"court_fence_post_{x}", 90, 90, 2400, x=x), *STEEL))
    parts.append(s3d.material(at_box("court_fence_top", 3000, 70, 70, z=2330), *STEEL))
    parts.append(s3d.material(at_box("court_fence_bottom", 3000, 60, 60, z=150), *STEEL))
    for i, x in enumerate(range(-1200, 1201, 300)):
        parts.append(s3d.material(at_box(f"court_fence_bar_{i}", 30, 30, 2100, x=x, z=210), *STEEL))
    return s3d.assembly("court_fence_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/court_fence_3m.glb")
