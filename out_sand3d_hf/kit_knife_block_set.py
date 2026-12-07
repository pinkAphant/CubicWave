"""Angled oak knife block with 6 walnut-handled knives 120x230x250 mm."""
import sand3d as s3d

OAK = ("oak", "#A97945")
WALNUT = ("walnut", "#4F311B")
CHROME = ("chrome", "#D5DAE0")


def build():
    parts = []
    # sloped block via loft: full 120x230 footprint at z=0 tapering to a 120x60 back strip at z=200
    bot = s3d.at(s3d.rect(120, 230), z=0)
    top = s3d.at(s3d.rect(120, 60), y=-85, z=200)
    block = s3d.material(s3d.loft("oak_knife_block", bot, top), *OAK)
    block = s3d.chamfer(block, 6)
    parts.append(block)
    # 6 knives seated into the tall back face: 3 large top row + 3 paring below
    for i in range(6):
        row = i // 3
        col = i % 3
        x = -38 + col * 38
        if row == 0:
            z0, hh = 138, 106
        else:
            z0, hh = 104, 78
        rz = (-12 + col * 12) if row == 0 else (-8 + col * 8)
        y0 = -80 if row == 0 else -68
        handle = s3d.material(s3d.box("knife_handle_%d" % i, 24, 20, hh), *WALNUT)
        handle = s3d.at(handle, x=x, y=y0, z=z0, rz=rz)
        handle = s3d.chamfer(handle, 5)
        bolster = s3d.material(s3d.box("chrome_bolster_%d" % i, 26, 22, 12), *CHROME)
        bolster = s3d.at(bolster, x=x, y=y0, z=z0 + hh - 6, rz=rz)
        parts += [handle, bolster]
    return s3d.assembly("kit_knife_block_set", *parts)
