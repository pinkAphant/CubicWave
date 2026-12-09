"""Glass cylinder bowl with floating heart candles and rose petals."""
import sand3d as s3d

GLASS = ("glass", "#e6f4f8")
WATER = ("water", "#b8e4f0")
RED = ("velvet", "#dc2626")
FLAME = ("light", "#ffb84d")


def build():
    parts = []
    with s3d.facets(8):
        bowl = s3d.cylinder("glass_bowl", 220, 110)
        bowl = s3d.shell(bowl, 10, open="+Z")
        parts.append(s3d.at(s3d.material(bowl, *GLASS), z=0))
        water = s3d.cylinder("bowl_water", 196, 72)
        parts.append(s3d.at(s3d.material(water, *WATER), z=10))
        for i, (cx, cy) in enumerate(((-48, -24), (48, -24), (0, 48))):
            candle = s3d.cylinder(f"heart_candle_{i}", 42, 24)
            parts.append(s3d.at(s3d.material(candle, *RED), x=cx, y=cy, z=82))
            flame = s3d.cone(f"heart_flame_{i}", 14, 24, d2=0)
            parts.append(s3d.at(s3d.material(flame, *FLAME), x=cx, y=cy, z=106))
        for i, (px, py) in enumerate(((-70, 30), (68, 38), (0, -68))):
            petal = s3d.box(f"rose_petal_{i}", 28, 18, 10)
            parts.append(s3d.at(s3d.material(petal, *RED), x=px, y=py, z=82, rz=i * 37))
    return s3d.assembly("val_candle_trio_floating_hearts", *parts)
