"""Clear acrylic cat window solarium box with side entry hole."""
import sand3d as s3d

WIDTH = 620
DEPTH = 340
HEIGHT = 420
FRAME_T = 24
GLASS_T = 12

PINE = ("pine", "#c6935a")
GLASS = ("glass", "#e6f4fa")
FABRIC = ("fabric", "#d9d2c5")


def build():
    parts = []
    # Pine mounting frame at z=0..24
    parts.append(s3d.at(s3d.material(s3d.box("solarium_base_frame", WIDTH, DEPTH, FRAME_T), *PINE), z=0))
    # 3-sided clear acrylic bay box (front, left, right)
    front_glass = s3d.at(s3d.material(s3d.box("solarium_front_glass", WIDTH - 2 * FRAME_T, GLASS_T, HEIGHT - FRAME_T), *GLASS), y=-(DEPTH // 2 - FRAME_T // 2), z=FRAME_T)
    left_glass = s3d.at(s3d.material(s3d.box("solarium_left_glass", GLASS_T, DEPTH - 2 * FRAME_T, HEIGHT - FRAME_T), *GLASS), x=-(WIDTH // 2 - FRAME_T // 2), z=FRAME_T)
    right_glass = s3d.at(s3d.material(s3d.box("solarium_right_glass", GLASS_T, DEPTH - 2 * FRAME_T, HEIGHT - FRAME_T), *GLASS), x=WIDTH // 2 - FRAME_T // 2, z=FRAME_T)
    parts.extend([front_glass, left_glass, right_glass])
    # Fabric cushion inside
    parts.append(s3d.at(s3d.material(s3d.box("solarium_cushion", WIDTH - 4 * FRAME_T, DEPTH - 4 * FRAME_T, 48), *FABRIC), z=FRAME_T))
    return s3d.assembly("pet_cat_window_box_solarium", *parts)
