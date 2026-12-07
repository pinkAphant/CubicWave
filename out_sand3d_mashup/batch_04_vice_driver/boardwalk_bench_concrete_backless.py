"""Backless architectural concrete promenade bench (2000x540x460mm)."""
import sand3d as s3d

PRI = ("concrete", "#CFC8BC")
SEC = ("steel", "#9EA4AA")
ACC = ("painted_metal", "#E4DEC8")


def build():
    parts = []
    # Heavy concrete promenade piers and chamfered seat slab
    parts.append(s3d.at(s3d.material(s3d.box("pier_1", 260, 480, 360), *PRI), x=-740))
    parts.append(s3d.at(s3d.material(s3d.box("pier_2", 260, 480, 360), *PRI), x=740))
    parts.append(s3d.at(s3d.material(s3d.box("slab_3", 2000, 540, 100), *PRI), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("inlay_4", 1840, 120, 16), *SEC), z=460))
    return s3d.assembly("boardwalk_bench_concrete_backless", *parts)
