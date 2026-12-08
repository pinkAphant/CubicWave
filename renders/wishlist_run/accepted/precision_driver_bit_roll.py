"""Open precision electronics screwdriver kit tray with 16 micro-bits."""
import sand3d as s3d

TRAY = ("plastic", "#2C3038")
HANDLE = ("aluminium", "#9AA2AC")
STEEL = ("steel", "#6E7680")


def build():
    parts = []
    # Open tray base at z=0 (158 x 98 x 14)
    tray_base = s3d.at(s3d.material(s3d.box("tray_base", 158, 98, 14), *TRAY), z=0)
    # Tray walls (top at z=34)
    wall_f = s3d.at(s3d.material(s3d.box("tray_wall_front", 158, 10, 20), *TRAY), y=-44, z=14)
    wall_b = s3d.at(s3d.material(s3d.box("tray_wall_back", 158, 10, 20), *TRAY), y=44, z=14)
    wall_l = s3d.at(s3d.material(s3d.box("tray_wall_left", 10, 78, 20), *TRAY), x=-74, z=14)
    wall_r = s3d.at(s3d.material(s3d.box("tray_wall_right", 10, 78, 20), *TRAY), x=74, z=14)
    parts.extend([tray_base, wall_f, wall_b, wall_l, wall_r])

    # Knurled aluminium handle lying on left side of tray
    with s3d.facets(8):
        h_grip = s3d.at(s3d.material(s3d.cylinder("driver_handle_grip", 22, 68), *HANDLE), x=-52, y=-28, z=22, ry=90)
        h_collar = s3d.at(s3d.material(s3d.cylinder("driver_handle_collar", 16, 12), *STEEL), x=16, y=-28, z=22, ry=90)
        parts.extend([h_grip, h_collar])

    # 16 vertical steel micro-bits in 2 rows of 8
    for i in range(16):
        col = i % 8
        row = i // 8
        bx = -42 + col * 14
        by = 4 + row * 22
        bit = s3d.at(s3d.material(s3d.box(f"micro_bit_{i}", 8, 8, 24), *STEEL), x=bx, y=by, z=14)
        parts.append(bit)

    return s3d.assembly("precision_driver_bit_roll", *parts)
