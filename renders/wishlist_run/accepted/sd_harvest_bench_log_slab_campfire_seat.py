"""Split-log harvest bench with bark-trimmed half-round oak slab."""
import sand3d as s3d

OAK = ("oak", "#7A5230")
BARK = ("bark", "#523824")

WIDTH = 1580
DEPTH = 440
HEIGHT = 480


def build():
    parts = []
    with s3d.facets(10):
        for side, cx in [("left", -560), ("right", 560)]:
            cradle = s3d.at(s3d.material(s3d.cylinder(f"bark_cross_log_cradle_{side}", 220, 320), *BARK), x=cx, y=0, z=110, rx=90)
            parts.append(cradle)
        slab = s3d.at(s3d.material(s3d.cylinder("half_round_oak_timber_slab", 440, WIDTH), *OAK), x=-WIDTH // 2, y=0, z=HEIGHT - 220, ry=90)
        slab = s3d.cut(slab, s3d.at(s3d.box("slab_lower_half_tool", WIDTH + 20, DEPTH + 20, 220), x=0, y=0, z=HEIGHT - 440))
        parts.append(slab)
    return s3d.assembly("sd_harvest_bench_log_slab_campfire_seat", *parts)
