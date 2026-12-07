"""Back-to-back twin-sided wooden pier boardwalk bench (1860x1120x860mm)."""
import sand3d as s3d

PRI = ("oak", "#9B6B43")
SEC = ("steel", "#495057")
ACC = ("painted_metal", "#B8C2CC")


def build():
    parts = []
    # Back-to-back twin-sided wooden pier bench
    parts.append(s3d.at(s3d.material(s3d.box("frame_base_1", 80, 1020, 420), *SEC), x=-760))
    parts.append(s3d.at(s3d.material(s3d.box("center_post_2", 70, 80, 440), *SEC), x=-760, z=420))
    parts.append(s3d.material(s3d.box("frame_base_3", 80, 1020, 420), *SEC))
    parts.append(s3d.at(s3d.material(s3d.box("center_post_4", 70, 80, 440), *SEC), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("frame_base_5", 80, 1020, 420), *SEC), x=760))
    parts.append(s3d.at(s3d.material(s3d.box("center_post_6", 70, 80, 440), *SEC), x=760, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_7", 1860, 86, 34), *PRI), y=-160, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_8", 1860, 86, 34), *PRI), y=-256, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_9", 1860, 86, 34), *PRI), y=-352, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_10", 1860, 86, 34), *PRI), y=-448, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_11", 1860, 32, 86), *PRI), y=-70, z=510, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_12", 1860, 32, 86), *PRI), y=-70, z=616, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_13", 1860, 32, 86), *PRI), y=-70, z=722, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_14", 1860, 86, 34), *PRI), y=160, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_15", 1860, 86, 34), *PRI), y=256, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_16", 1860, 86, 34), *PRI), y=352, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_17", 1860, 86, 34), *PRI), y=448, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_18", 1860, 32, 86), *PRI), y=70, z=510, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_19", 1860, 32, 86), *PRI), y=70, z=616, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_20", 1860, 32, 86), *PRI), y=70, z=722, rx=10))
    return s3d.assembly("boardwalk_bench_pier_double", *parts)
