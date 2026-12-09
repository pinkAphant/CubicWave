"""Stylized low-poly 2-seat hockey penalty box with dasher shields and red lamp."""
import sand3d as s3d

METAL = ("painted_metal", "#282C32")
GLASS = ("glass", "#A8D0E4")
RED = ("light", "#FF3B30")
BENCH = ("painted_metal", "#B82424")


def build():
    parts = []
    # Base floor pad seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("penalty_base_pad", 2200, 980, 60), *METAL), z=0))

    # Back wall + side walls
    parts.append(s3d.at(s3d.material(s3d.box("penalty_back_wall", 2200, 80, 1890), *METAL), y=450, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_left_wall", 80, 900, 1890), *METAL), x=-1060, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_right_wall", 80, 900, 1890), *METAL), x=1060, z=60))

    # Clear glass dasher shields on front and sides
    parts.append(s3d.at(s3d.material(s3d.box("penalty_front_glass", 2040, 20, 1200), *GLASS), y=-450, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_left_glass", 20, 820, 1200), *GLASS), x=-1020, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_right_glass", 20, 820, 1200), *GLASS), x=1020, z=60))

    # 2-seat red bench inside
    parts.append(s3d.at(s3d.material(s3d.box("penalty_bench_seat", 1600, 360, 60), *BENCH), y=220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_bench_back", 1600, 60, 480), *BENCH), y=380, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_bench_leg_l", 60, 300, 420), *METAL), x=-680, y=220, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("penalty_bench_leg_r", 60, 300, 420), *METAL), x=680, y=220, z=60))

    # Red goal lamp on top
    parts.append(s3d.at(s3d.material(s3d.box("penalty_red_lamp", 240, 120, 120), *RED), y=420, z=1830))

    return s3d.assembly("ev_scoreboard_penalty_box_bench", *parts)
