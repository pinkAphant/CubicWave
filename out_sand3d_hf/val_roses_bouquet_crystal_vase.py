import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 240, 240, 420
GLASS = ("glass", "#e6f4f8")
WATER = ("water", "#a8d8e8")
GREEN = ("plastic", "#15803d")
RED = ("velvet", "#b82525")


def build():
    profile = s3d.poly([(0, 0), (65, 0), (82, 35), (64, 135), (120, 230), (107, 230), (54, 135), (69, 38), (54, 12), (0, 12)])
    with s3d.facets(8):
        vase = s3d.material(s3d.revolve("faceted_crystal_vase", profile), *GLASS)
        water = s3d.at(s3d.material(s3d.cone("vase_water", 106, 100, d2=92), *WATER), z=16)
    parts = [vase, water]
    positions = [(-66,-35,345),(-22,-52,370),(25,-48,390),(65,-28,355),(-72,15,385),(-30,12,405),(15,5,375),(62,22,405),(-48,52,360),(0,58,395),(45,55,350),(0,-5,420)]
    for i, (x, y, top) in enumerate(positions):
        length = top - 310
        with s3d.facets(4):
            stem = s3d.wire(f"long_stem_{i+1}", [(round(x*.25), round(y*.25), 12), (x, y, top-18)], 10)
        parts.append(s3d.material(stem, *GREEN))
        with s3d.facets(4):
            bloom = s3d.at(s3d.material(s3d.cone(f"spiral_rose_bloom_{i+1}", 48, 36, d2=20), *RED), x=x, y=y, z=top-36, rz=i*30)
            parts.append(bloom)
    return s3d.assembly("val_roses_bouquet_crystal_vase", *parts)
