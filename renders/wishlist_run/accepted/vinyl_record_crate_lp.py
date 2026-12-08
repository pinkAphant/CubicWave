"""Slatted pine wooden vinyl record crate packed with colorful 12-inch LP sleeves."""
import sand3d as s3d

PINE = ("pine", "#A87E50")
LP_PINK = ("fabric", "#C92A7A")
LP_CYAN = ("fabric", "#1EA8D8")
LP_GOLD = ("fabric", "#E8B84B")
LP_WHITE = ("fabric", "#F2EFE9")


def build():
    parts = []
    # Slatted pine crate base at z=0 (360 x 360 x 340)
    parts.append(s3d.at(s3d.material(s3d.box("crate_floor", 360, 360, 16), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_front", 360, 16, 180), *PINE), y=-172, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_back", 360, 16, 180), *PINE), y=172, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_left", 16, 328, 180), *PINE), x=-172, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("crate_wall_right", 16, 328, 180), *PINE), x=172, z=16))

    # Colorful 12-inch LP sleeves packed inside
    for i in range(10):
        sx = -144 + i * 32
        mat = [LP_PINK, LP_CYAN, LP_GOLD, LP_WHITE][i % 4]
        parts.append(s3d.at(s3d.material(s3d.box(f"lp_sleeve_{i}", 14, 310, 310), *mat), x=sx, z=16))

    return s3d.assembly("vinyl_record_crate_lp", *parts)
