"""Tanabata wish-bamboo tree in cedar tub with 24 colorful tanzaku strips."""
import sand3d as s3d

CEDAR = ("walnut", "#6E4226")
BAMBOO = ("pine", "#8FA658")
PINK = ("fabric", "#E0287A")
BLUE = ("fabric", "#00B4D8")
GOLD = ("fabric", "#F5C518")

WIDTH = 980
DEPTH = 980
HEIGHT = 2150


def build():
    parts = []
    with s3d.facets(12):
        tub = s3d.at(s3d.cylinder("cedar_tub", 420, 260), z=0)
        soil = s3d.at(s3d.cylinder("soil_bed", 360, 30), z=240)
        parts.extend([s3d.material(tub, *CEDAR), s3d.material(soil, "soil", "#3E2B1E")])

    # Central bamboo stalk + 4 branching stalks
    with s3d.facets(8):
        stalk_main = s3d.at(s3d.cylinder("bamboo_main_stalk", 64, 1720), z=260)
        parts.append(s3d.material(stalk_main, *BAMBOO))

    branches = [
        (-260, -140, 1180, 620),
        (260, 140, 1280, 680),
        (-180, 240, 1480, 540),
        (180, -240, 1560, 560),
    ]
    for idx, (bx, by, bz, blen) in enumerate(branches):
        with s3d.facets(6):
            stalk = s3d.at(s3d.cylinder(f"bamboo_branch_{idx}", 44, blen), x=bx, y=by, z=bz)
            parts.append(s3d.material(stalk, *BAMBOO))

    # 24 colorful tanzaku paper strips (8 per branch group + main)
    mats = [PINK, BLUE, GOLD]
    for i in range(24):
        ang = (i % 8) * 45
        tier = i // 8
        r = 220 + tier * 40
        import math
        rad = math.radians(ang)
        tx = int(round(r * math.cos(rad)))
        ty = int(round(r * math.sin(rad)))
        tz = 1120 + tier * 260
        strip = s3d.at(s3d.box(f"tanzaku_{i}", 48, 10, 180), x=tx, y=ty, z=tz, rz=ang)
        parts.append(s3d.material(strip, *mats[i % 3]))

    return s3d.assembly("wf_jp_tanabata_bamboo_tree", *parts)
