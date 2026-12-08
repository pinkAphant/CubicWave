"""Northern Fur Trapper Sled 920x1740x880 mm seated at z=0: curved oak ski runners with lashed pine deck loaded with tied fabric pelt bundles and snowshoes (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
PINE = ("pine", "#9A7044")
PELT = ("fabric", "#6E543C")
ROPE = ("bark", "#4A3422")


def build():
    parts = []
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{sx}", 60, 1500, 40), *OAK), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upturn_{sx}", 60, 220, 120), *OAK), x=sx, y=-760, z=40, rx=-25))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 50, 50, 220), *OAK), x=sx, y=560, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_m_{sx}", 50, 50, 220), *OAK), x=sx, y=0, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 50, 50, 220), *OAK), x=sx, y=-560, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("sled_deck", 920, 1740, 40), *PINE), z=260))
    for i, (px, py) in enumerate(((-200, -420), (200, -420), (-200, 0), (200, 0), (-200, 420), (200, 420))):
        parts.append(s3d.at(s3d.material(s3d.box(f"pelt_{i}", 340, 360, 220), *PELT), x=px, y=py, z=300))
    for i, (px, py) in enumerate(((-200, -420), (200, 420))):
        parts.append(s3d.at(s3d.material(s3d.box(f"rope_{i}", 360, 40, 240), *ROPE), x=px, y=py, z=290))
    return s3d.assembly("merchant_fur_trapper_sled", *parts)
