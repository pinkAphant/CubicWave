"""Sleek modern black-steel patio torch with perforated wind-guard cage (260x260x1580 mm)."""
import sand3d as s3d

STEEL = ("steel", "#202328")
FLAME = ("light", "#FF9828")


def build():
    with s3d.facets(10):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_base", 260, 48), *STEEL), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("slender_pole", 48, 1320), *STEEL), z=48)
        cup = s3d.at(s3d.material(s3d.cone("torch_cup", 64, 110, d2=150), *STEEL), z=1368)
        flame = s3d.at(s3d.material(s3d.cone("warm_flame", 110, 140, d2=12), *FLAME), z=1440)

    # Perforated wind-guard cage: 6 vertical bars around the flame
    bars = []
    for i in range(6):
        import math
        ang = i * 60
        rad = 95
        bx = int(round(rad * math.cos(math.radians(ang))))
        by = int(round(rad * math.sin(math.radians(ang))))
        bar = s3d.at(s3d.material(s3d.box(f"cage_bar_{i}", 14, 14, 160), *STEEL), x=bx, y=by, z=1420)
        bars.append(bar)

    return s3d.assembly("sd_tiki_torch_black_steel_modern_patio", base, pole, cup, flame, *bars)
