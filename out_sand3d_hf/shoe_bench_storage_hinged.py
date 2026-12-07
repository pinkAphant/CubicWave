"""Entryway storage bench with lift-up cushioned seat lid 1100x420x500mm.

Front at -Y, floor z=0. Painted birch box carcass (#E2DACB) with 50mm
plinth; lower half 3 open shoe cubbies (clear ~330x380x156 at z=62..218);
upper glove/scarf chest hollow (z=240..440); padded linen-top bench lid
hinging up along +Y via joint seat_lid_hinge (revolute X, 0..88 deg).
"""
import sand3d as s3d

BIRCH = ("birch", "#E2DACB")
LINEN = ("fabric", "#7A857C")


def build():
    parts = []
    # 50mm plinth base (full 1100x420 footprint)
    parts.append(s3d.material(
        s3d.at(s3d.box("plinth", 1100, 420, 50), z=0), *BIRCH))
    # carcass side walls 20mm, z=50..460, y +/-204 (inset from plinth faces)
    for i, sx in enumerate((-540, 540)):
        parts.append(s3d.material(
            s3d.at(s3d.box("carcass_side_%d" % i, 20, 408, 410), x=sx, z=50),
            *BIRCH))
    # carcass back panel 20mm, y 179..189, x +/-520, z=54..460
    parts.append(s3d.material(
        s3d.at(s3d.box("carcass_back", 1040, 20, 406), y=184, z=54),
        *BIRCH))
    # cubby floor slab z=50..60
    parts.append(s3d.material(
        s3d.at(s3d.box("cubby_floor", 1060, 408, 10), y=0, z=50), *BIRCH))
    # cubby top / chest floor slab z=218..240
    parts.append(s3d.material(
        s3d.at(s3d.box("chest_floor", 1060, 408, 22), y=0, z=218), *BIRCH))
    # chest front rail z=240..440 (inset from front face)
    parts.append(s3d.material(
        s3d.at(s3d.box("chest_front_rail", 1060, 20, 200), y=-190, z=240),
        *BIRCH))
    # cubby dividers (3 clear ~329 wide cubbies), z=62..218
    for i, dx in enumerate((-176.5, 176.5)):
        parts.append(s3d.material(
            s3d.at(s3d.box("cubby_divider_%d" % i, 17, 408, 156), x=dx, z=62),
            *BIRCH))
    # cubby front top rail z=206..218 (butt under chest floor)
    parts.append(s3d.material(
        s3d.at(s3d.box("cubby_front_rail", 1060, 20, 12), y=-190, z=206),
        *BIRCH))
    # padded linen-top bench lid (inset from walls), z=440..500
    lid_base = s3d.material(
        s3d.at(s3d.box("lid_base", 1080, 400, 40), z=440), *BIRCH)
    lid_pad = s3d.material(
        s3d.at(s3d.box("lid_cushion", 1080, 400, 20), z=480), *LINEN)
    lid = s3d.group("seat_lid", lid_base, lid_pad)
    s3d.joint("seat_lid_hinge", lid, on=s3d.bbox(parts[2], "+Y-Z"),
              kind="revolute", axis="X", range=(0, 88))
    parts.append(lid)
    return s3d.assembly("shoe_bench_storage_hinged", *parts)
