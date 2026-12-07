"""Tubular steel urban transit bench with anti-sleep center armrests (1900x580x800mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#3A4454")
SEC = ("steel", "#8D99AE")
ACC = ("painted_metal", "#22262C")


def build():
    parts = []
    # Slatted boardwalk bench with end frames, seat slats, and angled backrest
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 64, 64, 420), *SEC), x=-760, y=-200))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_2", 64, 64, 420), *SEC), x=-760, y=200))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_3", 60, 480, 56), *SEC), x=-760, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("armrest_4", 64, 420, 44), *SEC), x=-760, y=10, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("arm_post_5", 48, 48, 220), *SEC), x=-760, y=-180, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("back_strut_6", 56, 56, 440), *SEC), x=-760, y=220, z=400, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_7", 64, 64, 420), *SEC), x=760, y=-200))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_8", 64, 64, 420), *SEC), x=760, y=200))
    parts.append(s3d.at(s3d.material(s3d.box("side_rail_9", 60, 480, 56), *SEC), x=760, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("armrest_10", 64, 420, 44), *SEC), x=760, y=10, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("arm_post_11", 48, 48, 220), *SEC), x=760, y=-180, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("back_strut_12", 56, 56, 440), *SEC), x=760, y=220, z=400, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("mid_arm_13", 44, 380, 160), *ACC), x=-260, y=-10, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("mid_arm_14", 44, 380, 160), *ACC), x=260, y=-10, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_15", 1860, 88, 36), *PRI), y=-180, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_16", 1860, 88, 36), *PRI), y=-76, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_17", 1860, 88, 36), *PRI), y=28, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("seat_slat_18", 1860, 88, 36), *PRI), y=132, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_19", 1860, 34, 88), *PRI), y=210, z=520, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_20", 1860, 34, 88), *PRI), y=234, z=626, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat_21", 1860, 34, 88), *PRI), y=258, z=732, rx=-14))
    return s3d.assembly("boardwalk_bench_steel_transit", *parts)
