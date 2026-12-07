"""Rust sheet-metal skirt: 3000 run x 900 tall, corrugated sheet in channels.

Twenty ribs 150 wide alternate depth 60/100 — the corrugation reads at any
distance — capped top and bottom by channels. One material, one solid.
"""
import sand3d as s3d

W, H = 3000, 900
METAL = ("steel", "#5d6166")


def build(w=W, h=H):
    part = None
    n, rw = 20, w / 20
    for i in range(n):
        d = 100 if i % 2 == 0 else 60
        rib = s3d.material(s3d.at(s3d.box("rib", rw, d, h),
                                  x=-w / 2 + rw * (i + 0.5)), *METAL)
        part = rib if part is None else s3d.join(part, rib)
    for z in (0, h - 60):
        ch = s3d.material(s3d.box("channel", w, 100, 60), *METAL)
        part = s3d.join(part, s3d.at(ch, z=z))
    return part


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skirt_metal_3000x900.glb")
