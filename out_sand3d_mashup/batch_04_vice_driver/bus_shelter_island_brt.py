"""Double-sided median-island rapid-transit boarding shelter (4000x1900x2640mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#264653")
ACC = ("painted_metal", "#E76F51")
LIGHT = ("light", "#FFE66D")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#262A30")
BENCH = ("aluminium", "#B8C2CC")


def build():
    parts = []
    # Shelter structural columns, wind-screen glazing, bench, ad box, and roof
    parts.append(s3d.at(s3d.material(s3d.box("center_col_1", 140, 180, 2440), *FRAME), x=-1500))
    parts.append(s3d.material(s3d.box("center_col_2", 140, 180, 2440), *FRAME))
    parts.append(s3d.at(s3d.material(s3d.box("center_col_3", 140, 180, 2440), *FRAME), x=1500))
    parts.append(s3d.at(s3d.material(s3d.box("center_glass_4", 3200, 24, 1820), *GLASS), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_5", 3600, 1860, 180), *ACC), z=2440))
    parts.append(s3d.at(s3d.material(s3d.box("light_strip_6", 3300, 220, 40), *LIGHT), z=2410))
    parts.append(s3d.at(s3d.material(s3d.box("bench_7", 2400, 380, 54), *BENCH), y=-360, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("bleg_8", 60, 320, 440), *STEEL), x=-900, y=-360))
    parts.append(s3d.at(s3d.material(s3d.box("bleg_9", 60, 320, 440), *STEEL), x=900, y=-360))
    parts.append(s3d.at(s3d.material(s3d.box("bench_10", 2400, 380, 54), *BENCH), y=360, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("bleg_11", 60, 320, 440), *STEEL), x=-900, y=360))
    parts.append(s3d.at(s3d.material(s3d.box("bleg_12", 60, 320, 440), *STEEL), x=900, y=360))
    return s3d.assembly("bus_shelter_island_brt", *parts)
