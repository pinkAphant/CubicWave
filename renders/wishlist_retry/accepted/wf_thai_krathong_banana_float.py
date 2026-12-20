"""Loy Krathong folded banana-leaf floating lotus candle seated at z=0: 12-folded
`leaf` (#3c8a42) petal ring (`s3d.facets(12)`) cradling a `light` (#ffaa33) candle and incense sticks."""
import sand3d as s3d

LEAF = ("leaf", "#3c8a42")
LEAF_D = ("leaf", "#2c6a32")
WAX = ("snow", "#f5f0e6")
FLAME = ("light", "#ffaa33")
STICK = ("bark", "#6b4a2e")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.cylinder("krathong_base", 280, 14)
        parts.append(s3d.material(s3d.at(base, z=0), *LEAF_D))
        for i in range(12):
            petal = s3d.wedge(f"krathong_petal_{i}", 90, 120, 120, top=20)
            petal = s3d.at(petal, x=0, y=95, z=14, rx=-25, rz=i * 30)
            parts.append(s3d.material(petal, *LEAF))
        candle = s3d.at(s3d.cylinder("candle", 44, 90), z=14)
        parts.append(s3d.material(candle, *WAX))
        flame = s3d.at(s3d.cone("flame", 24, 46, d2=4), z=104)
        parts.append(s3d.material(flame, *FLAME))
    for i, (x, y) in enumerate(((-40, 20), (40, 20), (0, -40))):
        stick = s3d.at(s3d.box(f"incense_{i}", 10, 10, 150), x=x, y=y, z=14)
        parts.append(s3d.material(stick, *STICK))
    return s3d.assembly("wf_thai_krathong_banana_float", *parts)
