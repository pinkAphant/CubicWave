"""Northern Fur Trapper Sled 920x1740x880 mm seated at z=0: curved oak ski runners with lashed pine deck loaded with tied fabric pelt bundles and snowshoes (s3d.facets(8))."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
PINE = ("pine", "#9A7044")
PELT = ("fabric", "#6E543C")
ROPE = ("bark", "#4A3422")


def build():
    parts = []
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{sx}", 44, 1620, 40), *OAK), x=sx, z=0))
        for sy in (-620, 0, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}_{sy}", 40, 40, 120), *OAK), x=sx, y=sy, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("sled_deck", 880, 1700, 40), *PINE), z=160))
    for sy in (-600, -200, 200, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"pelt_{sy}", 700, 300, 120), *PELT), y=sy, z=200))
    for sx in (-300, 300):
        for sy in (-400, 0, 400):
            parts.append(s3d.at(s3d.material(s3d.box(f"lash_{sx}_{sy}", 20, 20, 160), *ROPE), x=sx, y=sy, z=200))
    with s3d.facets(8):
        for i, sx in enumerate((-220, 0, 220)):
            parts.append(s3d.at(s3d.material(s3d.torus(f"snowshoe_{i}", 300, 30), *OAK), x=sx, y=760, z=330, rx=90))
    return s3d.assembly("merchant_fur_trapper_sled", *parts)
