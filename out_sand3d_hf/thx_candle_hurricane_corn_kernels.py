"""Open glass hurricane with golden dried corn, an ivory pillar, and flame."""
import sand3d as s3d

DIAMETER, HEIGHT = 140, 230
GLASS = ("glass", "#e6f4f8")
CORN = ("plastic", "#eab308")
WAX = ("ceramic", "#faf7f2")
FLAME = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.tube("open_glass_hurricane", 140, 128, 230), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ivory_pillar_candle", 70, 160), *WAX), z=30))
        parts.append(s3d.at(s3d.material(s3d.cone("golden_candle_flame", 20, 40), *FLAME), z=190))
    kernel_positions = [(-50, 0), (50, 0), (0, -50), (0, 50),
                        (-39, -39), (39, -39), (-39, 39), (39, 39)]
    for i, (x, y) in enumerate(kernel_positions):
        kernel = s3d.material(s3d.box(f"dried_corn_kernel_{i}", 30, 30, 18), *CORN)
        parts.append(s3d.at(kernel, x=x, y=y, z=12))
    return s3d.assembly("thx_candle_hurricane_corn_kernels", *parts)
