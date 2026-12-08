"""Mini galvanized metal sleigh filled with pinecones, sprigs, and ribbon."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA5AC")
OAK = ("oak", "#6B4226")
GREEN = ("plastic", "#215732")
RED = ("velvet", "#C92A2A")


def build():
    parts = []
    with s3d.facets(8):
        for side, sy in (("left", -42), ("right", 42)):
            parts.append(s3d.at(s3d.material(s3d.box(f"sled_runner_{side}", 240, 12, 12), *STEEL), y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"sled_strut_{side}", 12, 12, 32), *STEEL), y=sy, z=12))
        parts.append(s3d.at(s3d.material(s3d.box("sled_floor", 216, 96, 12), *STEEL), z=44))
        for side, sx in (("left", -108), ("right", 108)):
            parts.append(s3d.at(s3d.material(s3d.box(f"sled_side_{side}", 12, 96, 48), *STEEL), x=sx, z=56))
        parts.append(s3d.at(s3d.material(s3d.box("sled_back", 204, 12, 64), *STEEL), y=42, z=56))
        parts.append(s3d.at(s3d.material(s3d.box("sled_front", 204, 12, 32), *STEEL), y=-42, z=56))
        for i, (px, py) in enumerate(((-48, 0), (0, 12), (48, 0))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pinecone_{i}", 34, 48, d2=12), *OAK), x=px, y=py, z=56))
        for i, sx in enumerate((-65, 65)):
            parts.append(s3d.at(s3d.material(s3d.box(f"sprig_{i}", 12, 52, 12), *GREEN), x=sx, y=0, z=68))
        parts.append(s3d.at(s3d.material(s3d.box("ribbon_cross", 240, 16, 10), *RED), z=88))
        parts.append(s3d.at(s3d.material(s3d.box("ribbon_long", 16, 120, 10), *RED), z=88))
    return s3d.assembly("xmas_gift_sled_centerpiece_mini", *parts)
