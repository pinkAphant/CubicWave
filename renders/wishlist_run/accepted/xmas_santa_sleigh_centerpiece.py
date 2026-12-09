"""Wrought-iron wire sleigh filled with cedar boughs, pinecones, and brass ornaments."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
CEDAR = ("plastic", "#215732")
PINE = ("oak", "#6B4226")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    # Openwork steel sleigh runners and side rails (340 x 150 x 190 mm)
    for side, sy in [("left", -62), ("right", 62)]:
        runner = s3d.at(s3d.material(s3d.box(f"sleigh_runner_{side}", 340, 14, 14), *STEEL), x=0, y=sy, z=0)
        parts.append(runner)
        for cx in (-120, 0, 120):
            strut = s3d.at(s3d.material(s3d.box(f"sleigh_strut_{side}_{cx}", 12, 12, 56), *STEEL), x=cx, y=sy, z=14)
            parts.append(strut)
        rail = s3d.at(s3d.material(s3d.box(f"sleigh_rail_{side}", 340, 12, 12), *STEEL), x=0, y=sy, z=70)
        parts.append(rail)

    # Front and rear openwork wire basket walls
    for end, ex in [("rear", -164), ("front", 164)]:
        wall = s3d.at(s3d.material(s3d.box(f"sleigh_end_{end}", 12, 124, 12), *STEEL), x=ex, y=0, z=70)
        parts.append(wall)

    # Cedar boughs, pinecones, and brass ornaments inside basket
    bough = s3d.at(s3d.material(s3d.box("cedar_boughs", 300, 100, 48), *CEDAR), x=0, y=0, z=82)
    parts.append(bough)
    with s3d.facets(8):
        for i, (px, py) in enumerate([(-90, -20), (-30, 20), (30, -20), (90, 20)]):
            cone = s3d.at(s3d.material(s3d.cone(f"pinecone_{i}", 28, 36, d2=12), *PINE), x=px, y=py, z=120)
            parts.append(cone)
        for i, (px, py) in enumerate([(-60, 0), (0, -24), (60, 0)]):
            bauble = s3d.at(s3d.material(s3d.sphere(f"brass_ornament_{i}", 26), *BRASS), x=px, y=py, z=130)
            parts.append(bauble)

    return s3d.assembly("xmas_santa_sleigh_centerpiece", *parts)
